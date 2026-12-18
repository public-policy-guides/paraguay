"""Relevé des séries d'emploi du volume « marché du travail » dans ``data/series/emploi.csv``.

Lit les tableaux de l'INE tels que publiés (aucun calcul : valeurs des cellules, arrondies à trois
décimales). Corpus : ``$PY_CORPUS`` (défaut : ``~/data/policy-guides-sources/paraguay/corpus``),
dossier ``ine/empleo`` (provenance dans son PROVENANCE.md).

    uv run --with openpyxl --with xlrd python -m reperes_paraguay.releve_emploi

Périodes : trimestre « AAAA-Tn » (EPHC trimestrielle), année « AAAA » (EPHC annuelle).
"""

from __future__ import annotations

import os
import re
from pathlib import Path

CORPUS = Path(os.environ.get("PY_CORPUS", Path.home() / "data/policy-guides-sources/paraguay/corpus"))
SORTIE = Path("data/series/emploi.csv")

# Cuadro N° 1 (tasas.xlsx), bloc « Total país » : libellé de la ligne d'indicateur → série.
TAUX = {
    "Tasa de la Fuerza de Trabajo": "ephc.tasa_fuerza_trabajo",
    "Tasa de Ocupados": "ephc.tasa_ocupacion",
    "Tasa de Desocupados": "ephc.tasa_desocupacion",
}
SEXES = {"Hombres": "_hombres", "Mujeres": "_mujeres"}

ENTETE = """\
# Séries d'emploi du volume « marché du travail » (valeurs LUES, jamais calculées). Engendré par
# reperes_paraguay.releve_emploi ; ne pas éditer à la main.
# ine-ephc-tasas-2017-2026 : corpus/ine/empleo/tasas.xlsx, Cuadro N° 1, bloc « Total país »
#   (hors Boquerón, Alto Paraguay, communautés indigènes, logements collectifs ; pondération révisée
#   en 2025) ; trimestres 2017-T1 à 2026-T2.
# ine-ocupacion-informal-2022-2025-cuadros : corpus/ine/empleo/informal-area-sexo.xls, Cuadro N° 1,
#   ligne « Total » et sexes, colonne « % » des ocupados informales no agropecuarios (annuel).
serie,annee,valeur,unite,source,localisation
"""


def _ligne(serie, periode, valeur, unite, source, loc):
    v = f"{valeur:.3f}".rstrip("0").rstrip(".")
    return f'{serie},{periode},{v},{unite},{source},"{loc}"\n'


def _taux(out: list[str]) -> None:
    import openpyxl

    ws = openpyxl.load_workbook(CORPUS / "ine/empleo/tasas.xlsx", data_only=True)["Tasas"]
    lignes = list(ws.iter_rows(values_only=True))
    annees = lignes[2]
    periodes, annee = [], None
    for a, t in zip(annees, lignes[3]):
        if isinstance(a, str) and a.startswith("Año"):
            annee = int(a.split()[1])
        m = re.match(r"\s*(\d)", t) if isinstance(t, str) else None
        periodes.append(f"{annee}-T{m.group(1)}" if m and annee else None)
    courant = None
    for r in lignes[4:]:
        lib = (r[1] or "").strip() if isinstance(r[1], str) else ""
        if lib == "Urbana":
            break  # seul le bloc « Total país » est relevé
        if lib in TAUX:
            courant, serie = TAUX[lib], TAUX[lib]
        elif lib in SEXES and courant:
            serie = courant + SEXES[lib]
        else:
            courant = None if lib else courant
            continue
        for p, v in zip(periodes, r):
            if p and isinstance(v, (int, float)):
                out.append(_ligne(serie, p, float(v), "%", "ine-ephc-tasas-2017-2026",
                                  f"Cuadro 1, Total país, {lib}"))


def _informalite(out: list[str]) -> None:
    import xlrd

    s = xlrd.open_workbook(str(CORPUS / "ine/empleo/informal-area-sexo.xls")).sheet_by_index(0)
    lignes = [s.row_values(i) for i in range(s.nrows)]
    annees = next(r for r in lignes if 2022.0 in r and 2025.0 in r)
    cols = [(int(a), j + 2) for j, a in enumerate(annees) if isinstance(a, float)]  # % : 2 col. après
    vus = set()
    for r in lignes:
        lib = str(r[1]).strip()
        suffixe = {"Total 1/": "", "Hombres": "_hombres", "Mujeres": "_mujeres"}.get(lib)
        if suffixe is None or suffixe in vus:
            continue  # seul le premier bloc (total du pays) est relevé
        vus.add(suffixe)
        for annee, j in cols:
            if isinstance(r[j], float):
                out.append(_ligne("ephc.informalidad_no_agro" + suffixe, annee, r[j], "%",
                                  "ine-ocupacion-informal-2022-2025-cuadros", f"Cuadro 1, {lib}, %"))


def releve() -> str:
    out = [ENTETE]
    _taux(out)
    _informalite(out)
    return "".join(out)


def main() -> int:
    SORTIE.write_text(releve(), encoding="utf-8")
    print(f"releve_emploi : {SORTIE} écrit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
