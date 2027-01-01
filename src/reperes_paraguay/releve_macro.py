"""Relevé des séries macro du volume « cadre » dans ``data/series/macro.csv``.

Lit les classeurs du BCP et du MEF tels que publiés (aucun calcul : valeurs des cellules, arrondies à trois
décimales) et recopie la saisie de la DNIT et du BESS faite sur PDF (valeurs ci-dessous, lues le
2026-12-18). Le corpus est ``$PY_CORPUS`` (défaut : ``~/data/policy-guides-sources/paraguay/corpus``).

    uv run --with openpyxl python -m reperes_paraguay.releve_macro
"""

from __future__ import annotations

import os
from pathlib import Path

CORPUS = Path(os.environ.get("PY_CORPUS", Path.home() / "data/policy-guides-sources/paraguay/corpus"))
SORTIE = Path("data/series/macro.csv")
SORTIE_TRANCHES = Path("data/series/sml-bcp.csv")
MOIS = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
        "noviembre", "diciembre")
ENTETE_TRANCHES = """\
# Salaire minimum légal mensuel, guaraníes courants, par période de vigueur, d.après le relevé statistique du
# BCP (valeurs LUES, jamais calculées). Engendré par reperes_paraguay.releve_macro ; ne pas éditer à la main.
# bcp-anexo-estadistico-2026-12-16 : Cuadro 11 « Evolución del salario mínimo legal », lignes de période
#   (« Enero/Junio », « Julio/Diciembre »…) sous chaque année, 1980-2026 (2026 : jusqu'à novembre).
# debut, fin = premier et dernier mois (AAAA-MM) de la période dans l'année ; une période qui continue l'année
#   suivante y figure de nouveau. Relais statistique : ce n'est pas le texte qui fixe le montant.
debut,fin,valeur,source,localisation
"""
ANEXO_BCP = "bcp/anexo-estadistico-informe-economico-2026-12-16.xlsx"

# Lignes du classeur MEFP 2001 (colonne A) → série ; onglet « Serie » (miles de millones) et « % PIB ».
LIGNES_MEFP = {
    "Ingresos tributarios": "mefp.ingresos_tributarios",
    "Impuestos sobre el valor agregado": "mefp.iva",
    "Contribuciones sociales": "mefp.contribuciones_sociales",
    "INGRESO TOTAL": "mefp.ingreso_total",
    "GASTO TOTAL OBLIGADO": "mefp.gasto_total",
}

# DNIT, « Presión tributaria » 2009-2020 (corpus/dnit/presion-tributaria-2009-2020.pdf, p. 1), % publié ;
# recettes et PIB (millions de PYG) lus dans la couche texte (`_dnit_montants`), % contrôlés contre ce relevé.
DNIT_PDF = "dnit/presion-tributaria-2009-2020.pdf"
DNIT_PRESION = {2009: 8.2, 2010: 8.8, 2011: 9.3, 2012: 9.4, 2013: 8.9, 2014: 9.7, 2015: 9.6,
                2016: 9.5, 2017: 9.9, 2018: 10.0, 2019: 10.0, 2020: 9.5}

# MEF, Informe de las Finanzas Públicas, Tabla 2 (classification de la DNIT), ligne « Impuesto al valor
# agregado » : Mm de PYG et % du PIB, tels que publiés (lus le 2026-12-19).
IFP_IVA = {2022: (15178, 5.2, "mef_ifp_2024", "Tabla 2, p. 22"), 2023: (17077, 5.4, "mef_ifp_2024", "Tabla 2, p. 22"),
           2024: (19598, 5.8, "mef_ifp_2025", "Tabla 2, p. 26"), 2025: (21587, 5.8, "mef_ifp_2025", "Tabla 2, p. 26")}
# même Tabla 2 : « Total de impuestos recaudados » et « Impuesto a la renta personal » (Mm de PYG).
IFP_TABLA2 = {"ifp.impuestos_total": {2022: 29976, 2023: 31723, 2024: 38273, 2025: 41483},
              "ifp.irp": {2022: 433, 2023: 455, 2024: 504, 2025: 555},
              # lignes « Impuesto selectivo al consumo », « ISC a los combustibles », « ISC otros » (lues le 2027-01-01) ;
              # 2022 : 2.015 + 786 = 2.801 pour 2.800 publié (arrondi de la source).
              "ifp.isc": {2022: 2800, 2023: 3078, 2024: 3746, 2025: 3728},
              "ifp.isc_combustibles": {2022: 2015, 2023: 2080, 2024: 2683, 2025: 2461},
              "ifp.isc_otros": {2022: 786, 2023: 998, 2024: 1063, 2025: 1267}}

# Recettes de l'administration centrale (base caisse), IFP : Cuadro N° 1.2.1 « Ingresos fiscales » des éditions des
# PGN 2020-2023, puis Tabla 1 de l'IFP 2024 ; lignes « Ingresos Tributarios » et « Impuesto sobre el valor
# agregado » (Mm de PYG). Chaque année vient de l'édition la plus récente qui la publie (pages des PDF).
IFP_AC = {2017: (11180, 21730, "mef_ifp_pgn2020", "Cuadro 1.2.1, p. 11"),
          2018: (11812, 23137, "mef_ifp_pgn2021", "Cuadro 1.2.1, p. 13"),
          2019: (11690, 23577, "mef_ifp_pgn2022", "Cuadro 1.2.1, p. 13"),
          2020: (11686, 22739, "mef_ifp_pgn2023", "Cuadro 1.2.1, p. 12"),
          2021: (13631, 26409, "mef_ifp_pgn2023", "Cuadro 1.2.1, p. 12"),
          2022: (15151, 29962, "mef_ifp_2024", "Tabla 1, p. 20"),
          2023: (16963, 31750, "mef_ifp_2024", "Tabla 1, p. 20")}
# mêmes tableaux et mêmes éditions, ligne « Impuestos selectivos » (Mm de PYG, lue le 2027-01-01). Le montant 2018 est
# révisé de 3.179 (édition PGN 2020, p. 11) à 3.194 (édition PGN 2021, p. 13).
IFP_AC_ISC = {2017: 2924, 2018: 3194, 2019: 3026, 2020: 2775, 2021: 2985, 2022: 2736, 2023: 3139}

# MTESS, BESS 2025, cuadro 69 (pdf p. 126 ; page imprimée 123) : cotisants actifs par pensionné, publié.
BESS_RATIO = {
    "bess.ratio_ips": {2020: 9.00, 2021: 9.47, 2022: 10.04, 2023: 9.55, 2024: 8.86},
    "bess.ratio_fiscal": {2020: 3.20, 2021: 3.21, 2022: 3.10, 2023: 3.00, 2024: 2.82},
}

# MTESS, BESS 2025, cuadros 67 et 68 (pdf p. 125 ; page imprimée 122), ligne « Total » (sept caisses).
BESS_TOTAL = {
    "bess.cotizantes_7cajas": {2020: 798606, 2021: 852986, 2022: 944802, 2023: 977666, 2024: 1050347},
    "bess.pasivos_7cajas": {2020: 138886, 2021: 141979, 2022: 148159, 2023: 161123, 2024: 180211},
}

ENTETE = """\
# Séries macro du volume « cadre » (valeurs LUES, jamais calculées). Engendré par
# reperes_paraguay.releve_macro ; ne pas éditer à la main.
# bcp-anexo-estadistico-2026-12-16 : corpus/bcp/anexo-estadistico-informe-economico-2026-12-16.xlsx,
#   Cuadro 2 (millions de PYG courants, base 2014, divisés par 1000) ; 2023-2025 préliminaires (CNT) ;
#   PIB 2025 révisé par la CNA 2025 (370 980,924) non encore repris dans cet Anexo.
#   Cuadro 11 « Evolución del salario mínimo legal » (base 1980 = 100) : IPC moyen annuel, SML nominal moyen
#   annuel (guaraníes), SML réel (guaraníes de 1980) et indice réel, 1980-2025 (2026, janvier-novembre, écarté).
#   Cuadro 15 (IPC, Área Metropolitana de Asunción, base déc. 2017 = 100) : indice général et inflation
#   interannuelle de décembre, 2017-2025 ; inflation interannuelle de juin, 2016-2026 (art. 255 du Code du travail).
#   Cuadro 14 b (même indice, par agrégat) : inflation interannuelle de juin des biens alimentaires et de l'IPC
#   hors aliments, 2016-2026 (rapprochées des lignes de pauvreté de l'INE, valeurs de juin).
# mef-mefp2001-administracion-central-2003-2025 : corpus/mef/mefp2001-ac-2003-2025-anual.xlsx,
#   onglets « Serie » (miles de millones) et « % PIB » ; cellules arrondies à 3 décimales.
# dnit-presion-tributaria-2009-2020 : corpus/dnit/presion-tributaria-2009-2020.pdf (PIB 2020 préliminaire).
#   Recettes (SET et DNA) et PIB en millions de PYG, lus dans la couche texte de la p. 1.
# mef_ifp_2024, mef_ifp_2025 : Tabla 2 (classification DNIT), IVA en Mm de PYG et % du PIB, total et IRP, 2022-2025.
# mef_ifp_pgn2020 à pgn2023, mef_ifp_2024 : recettes de l'administration centrale (Cuadro 1.2.1, Tabla 1), IVA et
#   ingresos tributarios, 2017-2023 (ifp_ac.*).
# mtess_bess_2025 : BESS 2025, cuadros 67-68, ligne Total (2022 sans la CAJUBI, case vide) ; cuadro 69,
#   cotisants actifs par pensionné, IPS et Caja Fiscal (p. 123).
serie,annee,valeur,unite,source,localisation
"""


def _ligne(serie, annee, valeur, unite, source, loc):
    v = f"{valeur:.3f}".rstrip("0").rstrip(".") if isinstance(valeur, float) else str(valeur)
    return f'{serie},{annee},{v},{unite},{source},"{loc}"\n'


# Cuadro 11 : colonnes de la ligne annuelle (après l'année) → série.
C11 = (("bcp.ipc_1980", "índice 1980 = 100", "IPC"),
       ("bcp.sml_moyen", "guaraníes", "Salario mínimo legal, nominal"),
       ("bcp.sml_reel_1980", "guaraníes de 1980", "Salario mínimo legal, real"),
       ("bcp.sml_indice_nominal", "índice 1980 = 100", "Índice de salario mínimo, nominal"),
       ("bcp.sml_indice_reel", "índice 1980 = 100", "Índice de salario mínimo, real"))


def _cuadro11(lignes) -> list[str]:
    """Lignes annuelles du Cuadro 11 ; contrôle les montants par tranche contre salaire-minimum.csv."""
    import csv

    out, tranches, annee = [], {}, None
    for r in lignes:
        if r and isinstance(r[0], int) and len(r) >= 6:
            annee = r[0]
            if annee <= 2025:  # 2026 : moyenne de janvier à novembre, écartée
                for (serie, unite, col), v in zip(C11, r[1:6]):
                    out.append(_ligne(serie, annee, float(v), unite, "bcp-anexo-estadistico-2026-12-16",
                                      f"Cuadro 11, {col}, {annee}"))
        elif annee and len(r) == 2 and isinstance(r[0], str) and isinstance(r[1], (int, float)):
            tranches[(annee, r[0].strip())] = r[1]
    # contrôle : le montant décrété en juillet de l'année t (salaire-minimum.csv) = tranche « Julio/… » du BCP
    with open("data/series/salaire-minimum.csv", encoding="utf-8") as f:
        for l in csv.DictReader(r for r in f if not r.startswith("#")):
            if l["serie"] == "sml.mensual" and l["date_effet"].endswith("-07-01"):
                a = int(l["annee"])
                bcp = next(v for (t, lib), v in tranches.items() if t == a and lib.startswith("Julio"))
                assert bcp == int(l["valeur"]), (a, bcp, l["valeur"])
    return out


def _tranches(lignes) -> str:
    """Périodes de vigueur du Cuadro 11 (mois de début et de fin, montant mensuel), 1980-2026."""
    out, annee = [ENTETE_TRANCHES], None
    for r in lignes:
        if r and isinstance(r[0], int) and len(r) >= 6:
            annee = r[0]
        elif annee and len(r) == 2 and isinstance(r[0], str) and isinstance(r[1], (int, float)):
            lib = r[0].strip()
            m = [MOIS.index(x.strip().lower()) + 1 for x in lib.split("/")]
            assert float(r[1]).is_integer() or annee == 1996, (annee, lib, r[1])  # 480 067,5 (1996)
            v = f"{r[1]:.1f}".rstrip("0").rstrip(".")
            out.append(f'{annee}-{m[0]:02d},{annee}-{m[-1]:02d},{v},bcp-anexo-estadistico-2026-12-16,'
                       f'"Cuadro 11, {annee}, {lib}"\n')
    # périodes contiguës d'une année à l'autre, de janvier 1980 à novembre 2026
    prec = None
    for ligne in out[1:]:
        debut, fin = ligne.split(",")[:2]
        if prec:
            a, m = map(int, prec.split("-"))
            assert debut == (f"{a + 1}-01" if m == 12 else f"{a}-{m + 1:02d}"), (prec, debut)
        prec = fin
    assert out[1].startswith("1980-01") and prec == "2026-11"
    return "".join(out)


def _cuadro15(lignes) -> list[str]:
    """IPC général de décembre (base déc. 2017 = 100) et inflation interannuelle de décembre, 2017-2025, et de juin,
    2016-2026."""
    import datetime

    entete = next(r for r in lignes if "Índice general" in r)
    c_ind, c_inf = entete.index("Índice general"), entete.index("Inflación total") + 2  # Mensual, Acum., Interanual
    assert next(r for r in lignes if "Interanual" in r)[c_inf] == "Interanual"
    out = []
    for r in lignes:
        d = r[0]
        if isinstance(d, datetime.datetime) and d.month == 12 and 2017 <= d.year <= 2025:
            out.append(_ligne("bcp.ipc_dic", d.year, float(r[c_ind]), "índice dic. 2017 = 100",
                              "bcp-anexo-estadistico-2026-12-16", f"Cuadro 15, Índice general, diciembre {d.year}"))
            out.append(_ligne("bcp.inflacion_dic", d.year, float(r[c_inf]), "%",
                              "bcp-anexo-estadistico-2026-12-16",
                              f"Cuadro 15, Inflación total, interanual, diciembre {d.year}"))
        if isinstance(d, datetime.datetime) and d.month == 6 and 2016 <= d.year <= 2026:
            out.append(_ligne("bcp.inflacion_jun", d.year, float(r[c_inf]), "%",
                              "bcp-anexo-estadistico-2026-12-16",
                              f"Cuadro 15, Inflación total, interanual, junio {d.year}"))
    return out


# Cuadro 14 b : indice → série de l'inflation interannuelle de juin (colonne « Inter. » qui suit l'indice).
C14B = (("Índice de bienes alimenticios", "bcp.inflacion_alim_jun"),
        ("IPC sin alimentos", "bcp.inflacion_sin_alim_jun"))


def _cuadro14b(lignes) -> list[str]:
    """Inflation interannuelle de juin des biens alimentaires et de l'IPC hors aliments, 2016-2026."""
    import datetime

    entete = next(r for r in lignes if "Índice de bienes alimenticios" in r)
    sous = next(r for r in lignes if "Inter." in r)
    out = []
    for libelle, serie in C14B:
        c = entete.index(libelle) + 3  # Mens., Acum., Inter.
        assert sous[c] == "Inter.", (libelle, sous[c])
        for r in lignes:
            d = r[0]
            if isinstance(d, datetime.datetime) and d.month == 6 and 2016 <= d.year <= 2026:
                out.append(_ligne(serie, d.year, float(r[c]), "%", "bcp-anexo-estadistico-2026-12-16",
                                  f"Cuadro 14 b, {libelle}, variación interanual, junio {d.year}"))
    return out


def releve() -> str:
    import openpyxl

    out = [ENTETE]
    # PIB nominal : BCP, Anexo Estadístico, Cuadro 2 (millions de PYG → miles de millones) ; années
    # « 2023* » (préliminaires) gardées, projection « 2026** » écartée ; 2003+ (comme SITUFIN, identique).
    wb = openpyxl.load_workbook(CORPUS / ANEXO_BCP, data_only=True, read_only=True)
    lignes = list(wb["CUADRO 2"].iter_rows(values_only=True))
    annees = next(r for r in lignes if "Sector económico" in r)
    pib = next(r for r in lignes if any(isinstance(c, str) and c.startswith("PIB a precios") for c in r))
    for a, v in zip(annees, pib):
        a = str(a or "")
        if a[:4].isdigit() and "**" not in a and int(a[:4]) >= 2003 and isinstance(v, (int, float)):
            out.append(_ligne("pib.nominal", int(a[:4]), v / 1000, "miles de millones PYG",
                              "bcp-anexo-estadistico-2026-12-16",
                              "Cuadro 2, PIB a precios de comprador" + (" (cifras preliminares)" if "*" in a else "")))
    lignes_c11 = [[c for c in r if c is not None] for r in wb["CUADRO 11"].iter_rows(values_only=True)]
    out += _cuadro11(lignes_c11)
    SORTIE_TRANCHES.write_text(_tranches(lignes_c11), encoding="utf-8")
    out += _cuadro15([list(r) for r in wb["CUADRO 15"].iter_rows(values_only=True)])
    out += _cuadro14b([list(r) for r in wb["CUADRO 14 b"].iter_rows(values_only=True)])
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
    montants = _dnit_montants()
    assert sorted(montants) == sorted(DNIT_PRESION), "DNIT : années de la couche texte"
    for a, v in DNIT_PRESION.items():
        recaudacion, pib, presion = montants[a]
        assert presion == v, ("DNIT : % de la couche texte", a)
        out.append(_ligne("dnit.recaudacion", a, recaudacion, "millones PYG", "dnit-presion-tributaria-2009-2020", "p. 1"))
        out.append(_ligne("dnit.pib", a, pib, "millones PYG", "dnit-presion-tributaria-2009-2020", "p. 1"))
        out.append(_ligne("dnit.presion", a, v, "% PIB", "dnit-presion-tributaria-2009-2020", "p. 1"))
    for a, (mm, pct, cle, loc) in IFP_IVA.items():
        out.append(_ligne("ifp.iva", a, mm, "miles de millones PYG", cle, loc))
        out.append(_ligne("ifp.iva_pib", a, pct, "% PIB", cle, loc))
    for serie, valeurs in IFP_TABLA2.items():
        for a, v in valeurs.items():
            cle, loc = IFP_IVA[a][2:]
            out.append(_ligne(serie, a, v, "miles de millones PYG", cle, loc))
    for a, (iva, trib, cle, loc) in IFP_AC.items():
        out.append(_ligne("ifp_ac.iva", a, iva, "miles de millones PYG", cle, loc))
        out.append(_ligne("ifp_ac.ingresos_tributarios", a, trib, "miles de millones PYG", cle, loc))
        out.append(_ligne("ifp_ac.isc", a, IFP_AC_ISC[a], "miles de millones PYG", cle, loc))
    for serie, valeurs in BESS_TOTAL.items():
        cuadro = 67 if "cotizantes" in serie else 68
        for a, v in valeurs.items():
            out.append(_ligne(serie, a, v, "personas", "mtess_bess_2025", f"cuadro {cuadro}, p. 122"))
    for serie, valeurs in BESS_RATIO.items():
        for a, v in valeurs.items():
            out.append(_ligne(serie, a, v, "cotizantes por jubilado/pensionado", "mtess_bess_2025", "cuadro 69, p. 123"))
    return "".join(out)


def _dnit_montants() -> dict[int, tuple[int, int, float]]:
    """p. 1 du PDF de la DNIT : « 2009   9.139.382   111.030.934   8,2% » → {2009: (9139382, 111030934, 8.2)}."""
    import re
    import subprocess

    texte = subprocess.run(["pdftotext", "-layout", "-f", "1", "-l", "1", str(CORPUS / DNIT_PDF), "-"],
                           capture_output=True, text=True, check=True).stdout
    return {int(a): (int(r.replace(".", "")), int(p.replace(".", "")), float(t.replace(",", ".")))
            for a, r, p, t in re.findall(r"^\s*(20\d\d)(?: \(\d\))?\s+([\d.]+)\s+([\d.]+)\s+([\d,]+)%", texte, re.M)}


def main() -> int:
    SORTIE.write_text(releve(), encoding="utf-8")
    print(f"releve_macro : {SORTIE} et {SORTIE_TRANCHES} écrits")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
