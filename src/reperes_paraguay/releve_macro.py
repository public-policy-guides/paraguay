"""Relevé des séries macro du volume « cadre » dans ``data/series/macro.csv``.

Lit les classeurs du MEF tels que publiés (aucun calcul : valeurs des cellules, arrondies à trois
décimales) et recopie la saisie de la DNIT et du BESS faite sur PDF (valeurs ci-dessous, lues le
2026-12-18). Le corpus est ``$PY_CORPUS`` (défaut : ``~/data/policy-guides-sources/paraguay/corpus``).

    uv run --with openpyxl python -m reperes_paraguay.releve_macro
"""

from __future__ import annotations

import os
from pathlib import Path

CORPUS = Path(os.environ.get("PY_CORPUS", Path.home() / "data/policy-guides-sources/paraguay/corpus"))
SORTIE = Path("data/series/macro.csv")

# Lignes du classeur MEFP 2001 (colonne A) → série ; onglet « Serie » (miles de millones) et « % PIB ».
LIGNES_MEFP = {
    "Ingresos tributarios": "mefp.ingresos_tributarios",
    "Impuestos sobre el valor agregado": "mefp.iva",
    "Contribuciones sociales": "mefp.contribuciones_sociales",
    "INGRESO TOTAL": "mefp.ingreso_total",
    "GASTO TOTAL OBLIGADO": "mefp.gasto_total",
}

# DNIT, « Presión tributaria » 2009-2020 (corpus/dnit/presion-tributaria-2009-2020.pdf, p. 1), % publié.
DNIT_PRESION = {2009: 8.2, 2010: 8.8, 2011: 9.3, 2012: 9.4, 2013: 8.9, 2014: 9.7, 2015: 9.6,
                2016: 9.5, 2017: 9.9, 2018: 10.0, 2019: 10.0, 2020: 9.5}

# MTESS, BESS 2025, cuadros 67 et 68 (pdf p. 125 ; page imprimée 122), ligne « Total » (sept caisses).
BESS_TOTAL = {
    "bess.cotizantes_7cajas": {2020: 798606, 2021: 852986, 2022: 944802, 2023: 977666, 2024: 1050347},
    "bess.pasivos_7cajas": {2020: 138886, 2021: 141979, 2022: 148159, 2023: 161123, 2024: 180211},
}

ENTETE = """\
# Séries macro du volume « cadre » (valeurs LUES, jamais calculées). Engendré par
# reperes_paraguay.releve_macro ; ne pas éditer à la main.
# mef-situfin-2025-12 : corpus/mef/situfin-2025-12.xlsx, onglet Aux, colonne « PIB nominal »
#   (miles de millones de PYG courants, base 2014 du BCP relayée par le MEF).
# mef-mefp2001-administracion-central-2003-2025 : corpus/mef/mefp2001-ac-2003-2025-anual.xlsx,
#   onglets « Serie » (miles de millones) et « % PIB » ; cellules arrondies à 3 décimales.
# dnit-presion-tributaria-2009-2020 : corpus/dnit/presion-tributaria-2009-2020.pdf (PIB 2020 préliminaire).
# mtess_bess_2025 : BESS 2025, cuadros 67-68, ligne Total (2022 sans la CAJUBI, case vide).
serie,annee,valeur,unite,source,localisation
"""


def _ligne(serie, annee, valeur, unite, source, loc):
    v = f"{valeur:.3f}".rstrip("0").rstrip(".") if isinstance(valeur, float) else str(valeur)
    return f'{serie},{annee},{v},{unite},{source},"{loc}"\n'


def releve() -> str:
    import openpyxl

    out = [ENTETE]
    wb = openpyxl.load_workbook(CORPUS / "mef/situfin-2025-12.xlsx", data_only=True, read_only=True)
    for row in wb["Aux"].iter_rows(min_row=3, max_col=5, values_only=True):
        if isinstance(row[3], int) and isinstance(row[4], (int, float)):
            out.append(_ligne("pib.nominal", row[3], float(row[4]), "miles de millones PYG",
                              "mef-situfin-2025-12", "Aux, PIB nominal"))
    wb = openpyxl.load_workbook(CORPUS / "mef/mefp2001-ac-2003-2025-anual.xlsx", data_only=True,
                                read_only=True)
    for onglet, suffixe, unite in (("Serie", "", "miles de millones PYG"), ("% PIB", "_pib", "% PIB")):
        lignes = list(wb[onglet].iter_rows(values_only=True))
        annees = next(r for r in lignes if 2003 in r and 2025 in r)
        for r in lignes:
            libelle = next((c.strip() for c in r if isinstance(c, str)), None)
            if libelle in LIGNES_MEFP:
                for a, v in zip(annees, r):
                    if isinstance(a, int) and isinstance(v, (int, float)):
                        out.append(_ligne(LIGNES_MEFP[libelle] + suffixe, a, float(v), unite,
                                          "mef-mefp2001-administracion-central-2003-2025",
                                          f"{onglet}, {libelle}"))
    for a, v in DNIT_PRESION.items():
        out.append(_ligne("dnit.presion", a, v, "% PIB", "dnit-presion-tributaria-2009-2020", "p. 1"))
    for serie, valeurs in BESS_TOTAL.items():
        cuadro = 67 if "cotizantes" in serie else 68
        for a, v in valeurs.items():
            out.append(_ligne(serie, a, v, "personas", "mtess_bess_2025", f"cuadro {cuadro}, p. 122"))
    return "".join(out)


def main() -> int:
    SORTIE.write_text(releve(), encoding="utf-8")
    print(f"releve_macro : {SORTIE} écrit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
