"""Relevé des classeurs de pauvreté de l'INE (lignes 2022-2025 ; incidence par aire 2024-2025 ; série 2008-2021
recalculée sur les pondérations révisées en 2025).

Lit les cellules telles que publiées (aucun calcul : valeurs arrondies à trois décimales) et écrit
``data/series/pauvrete-ine.csv``. Le corpus est ``$PY_CORPUS`` (défaut :
``~/data/policy-guides-sources/paraguay/corpus``) ; classeurs dans ``ine/pobreza/``.

    PYTHONPATH=src uv run --with openpyxl --with xlrd python -m reperes_paraguay.releve_pauvrete_ine
"""

from __future__ import annotations

import os
from pathlib import Path

CORPUS = Path(os.environ.get("PY_CORPUS", Path.home() / "data/policy-guides-sources/paraguay/corpus"))
LIGNES = ("ine/pobreza/Pobreza_valores mensuales (guaraníes) de la línea de pobreza extrema y total por "
          "área_py_EPHC_2022_2025.xlsx")
AIRE = "ine/pobreza/Pobreza_incidencia absoluta y relativa, según área_py_EPHC 2024_2025.xlsx"
RETRO = {"relativa": "ine/pobreza/pobreza-revision2025-relativa-2008-2021.xlsx",
         "absoluta": "ine/pobreza/pobreza-revision2025-absoluta-2008-2021.xlsx"}
SOURCE_RETRO = "ine-pobreza-revision2025-2008-2021"
ANCIENNE = "ine/pobreza/pobreza-ponderacion-anterior-1997-2021.xls"
SOURCE_ANCIENNE = "ine-pobreza-1997-2021-ponderacion-anterior"
SORTIE = Path("data/series/pauvrete-ine.csv")
SOURCE = "ine_pobreza_monetaria_2025"
ENTETE = """\
# Pauvreté monétaire, classeurs de l'INE (valeurs LUES, jamais calculées ; cellules arrondies à 3 décimales).
# Engendré par reperes_paraguay.releve_pauvrete_ine ; ne pas éditer à la main. Corpus : ine/pobreza/.
# Lignes : « Valores mensuales (guaraníes) de la línea de pobreza extrema y pobreza total por área de residencia.
#   Años 2022 - 2025 » (« Cálculos en base al IPC del BCP y líneas de pobreza INE ») ; 2024-2025 aussi dans le
#   rapport 2025, Cuadro 1, p. 6 (clé ine_pobreza_monetaria_2025, le classeur n'a pas de clé propre).
# Aires : « Incidencia absoluta y relativa, según año de la encuesta y área de residencia. Años 2024-2025 »
#   (pondération révision 2025 ; hors Boquerón, Alto Paraguay, communautés indigènes, logements collectifs).
# Série 2008-2021 (préfixe ine2008.) : « Incidencia [relativa | absoluta] de pobreza extrema, pobreza no extrema,
#   pobre y no pobre, según área de residencia. Periodo 2008 - 2021 », EPH 2008-2016 et EPHC 2017-2021, « Factores
#   de ponderación ajustados a las nuevas estimaciones y proyecciones (revisión 2025) » ; même champ géographique.
# Série 1997/98-2021 (préfixe ine1997.) : « Principales indicadores de pobreza de la población por año de la encuesta,
#   según área de residencia. Periodo 1997/98 - 2021 » (EPH 1997/98-2016, EPHC 2017-2021, « Cuarto trimestre. Serie
#   comparable »), pondération ANTÉRIEURE à la révision 2025 ; 1997/98 noté 1997, 2000/01 noté 2000.
serie,annee,valeur,unite,source,localisation
"""
COLONNES_LIGNES = ("ine.lpe_urbana", "ine.lpt_urbana", "ine.lpe_rural", "ine.lpt_rural")
AIRES = {"Total País": "total", "Área Urbana": "urbana", "Área Rural": "rural"}
COLONNES_AIRE = (("ine.poblacion", "personas"), ("ine.pobres", "personas"), ("ine.pobres_pct", "%"),
                 ("ine.extremos", "personas"), ("ine.extremos_pct", "%"))


COLONNES_RETRO = ("extremos", "no_extremos", "pobres", "no_pobres", "poblacion")


def _ligne(serie, annee, valeur, unite, loc, source=SOURCE):
    v = f"{valeur:.3f}".rstrip("0").rstrip(".") if isinstance(valeur, float) else str(valeur)
    return f'{serie},{annee},{v},{unite},{source},"{loc}"\n'


def releve() -> str:
    import openpyxl

    out = [ENTETE]
    ws = openpyxl.load_workbook(CORPUS / LIGNES, data_only=True).active
    for r in ws.iter_rows(values_only=True):
        r = [c for c in r if c is not None]
        if r and isinstance(r[0], int) and len(r) == 5:
            for serie, v in zip(COLONNES_LIGNES, r[1:]):
                out.append(_ligne(serie, r[0], float(v), "guaraníes por persona y mes",
                                  "xlsx « Valores mensuales … línea de pobreza … 2022 - 2025 »"))
    ws = openpyxl.load_workbook(CORPUS / AIRE, data_only=True).active
    annee = None
    for r in ws.iter_rows(values_only=True):
        r = [c for c in r if c is not None]
        if len(r) == 1 and isinstance(r[0], int):
            annee = r[0]
        elif annee and r and isinstance(r[0], str) and len(r) == 6:
            aire = next((v for k, v in AIRES.items() if r[0].startswith(k)), None)
            if aire:
                for (serie, unite), v in zip(COLONNES_AIRE, r[1:]):
                    out.append(_ligne(f"{serie}_{aire}", annee, v if isinstance(v, int) else float(v), unite,
                                      f"xlsx « Incidencia absoluta y relativa … área … 2024-2025 », {r[0].strip()}"))
    out += _retro(openpyxl)
    out += _ancienne()
    return "".join(out)


def _retro(openpyxl) -> list[str]:
    """Premier bloc de chaque classeur (aire → années 2008-2021) ; les blocs suivants le répètent."""
    out = []
    for nature, fichier in RETRO.items():
        ws = openpyxl.load_workbook(CORPUS / fichier, data_only=True).active
        aire, vues = None, set()
        for r in ws.iter_rows(values_only=True):
            r = [c for c in r if c is not None]
            if len(r) == 1 and isinstance(r[0], str):
                aire = next((v for k, v in AIRES.items() if r[0].strip().startswith(k)), None)
            elif aire and len(r) == 6 and isinstance(r[0], int) and (aire, r[0]) not in vues:
                vues.add((aire, r[0]))
                for col, v in zip(COLONNES_RETRO, r[1:]):
                    if nature == "relativa" and col == "poblacion":
                        continue  # 100
                    serie = f"ine2008.{col}{'_pct' if nature == 'relativa' else ''}_{aire}"
                    out.append(_ligne(serie, r[0], v if isinstance(v, int) else float(v),
                                      "%" if nature == "relativa" else "personas",
                                      f"xlsx « Factor Revisión 2025_Incidencia {nature} … EPH 2008-2021 »",
                                      SOURCE_RETRO))
    return out


def _ancienne() -> list[str]:
    """Classeur xls de 2022 : lignes « indicateur » sous chaque aire, deux blocs (% puis valeur absolue)."""
    import xlrd

    ws = xlrd.open_workbook(str(CORPUS / ANCIENNE)).sheet_by_index(0)
    out, annees, aire, absolu = [], None, None, False
    noms = {"Total país": "total", "Urbana": "urbana", "Rural": "rural"}
    for i in range(ws.nrows):
        r = [c for c in ws.row_values(i) if c != ""]
        if r and r[0] == "1997/98":
            annees = [int(str(a)[:4]) if isinstance(a, str) else int(a) for a in r]
        elif len(r) == 1 and isinstance(r[0], str):
            aire = next((v for k, v in noms.items() if r[0].startswith(k)), aire)
            absolu = absolu or r[0].startswith("Valor absoluto")
        elif annees and aire and len(r) == len(annees) + 1:
            cle = "pobres" if "total" in r[0] else "extremos" if "extrema" in r[0] else None
            for a, v in zip(annees, r[1:]):
                out.append(_ligne(f"ine1997.{cle}{'' if absolu else '_pct'}_{aire}", a,
                                  int(v) if absolu else float(v), "personas" if absolu else "%",
                                  f"xls « Principales indicadores de pobreza … 1997/98 - 2021 », {r[0].strip()}",
                                  SOURCE_ANCIENNE))
    return out


def main() -> int:
    SORTIE.write_text(releve(), encoding="utf-8")
    print(f"releve_pauvrete_ine : {SORTIE} écrit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
