"""Relevé des deux classeurs de pauvreté de l'INE (lignes de pauvreté 2022-2025 ; incidence par aire 2024-2025).

Lit les cellules telles que publiées (aucun calcul : valeurs arrondies à trois décimales) et écrit
``data/series/pauvrete-ine.csv``. Le corpus est ``$PY_CORPUS`` (défaut :
``~/data/policy-guides-sources/paraguay/corpus``) ; classeurs dans ``ine/pobreza/``.

    PYTHONPATH=src uv run --with openpyxl python -m reperes_paraguay.releve_pauvrete_ine
"""

from __future__ import annotations

import os
from pathlib import Path

CORPUS = Path(os.environ.get("PY_CORPUS", Path.home() / "data/policy-guides-sources/paraguay/corpus"))
LIGNES = ("ine/pobreza/Pobreza_valores mensuales (guaraníes) de la línea de pobreza extrema y total por "
          "área_py_EPHC_2022_2025.xlsx")
AIRE = "ine/pobreza/Pobreza_incidencia absoluta y relativa, según área_py_EPHC 2024_2025.xlsx"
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
serie,annee,valeur,unite,source,localisation
"""
COLONNES_LIGNES = ("ine.lpe_urbana", "ine.lpt_urbana", "ine.lpe_rural", "ine.lpt_rural")
AIRES = {"Total País": "total", "Área Urbana": "urbana", "Área Rural": "rural"}
COLONNES_AIRE = (("ine.poblacion", "personas"), ("ine.pobres", "personas"), ("ine.pobres_pct", "%"),
                 ("ine.extremos", "personas"), ("ine.extremos_pct", "%"))


def _ligne(serie, annee, valeur, unite, loc):
    v = f"{valeur:.3f}".rstrip("0").rstrip(".") if isinstance(valeur, float) else str(valeur)
    return f'{serie},{annee},{v},{unite},{SOURCE},"{loc}"\n'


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
    return "".join(out)


def main() -> int:
    SORTIE.write_text(releve(), encoding="utf-8")
    print(f"releve_pauvrete_ine : {SORTIE} écrit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
