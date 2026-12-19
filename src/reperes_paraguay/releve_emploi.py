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
# Sous-emploi (subocupación por insuficiencia de tiempo de trabajo, « subocupación visible ») :
# le Cuadro porte DEUX définitions incompatibles, marquées par les notes 2/ et 3/ du tableau, jamais
# raccordées ici :
#   note 2/ « Las cifras fueron recalculadas en función a la ocupación principal, dados los ajustes en
#     el cuestionario y no se investigaron horas en otras ocupaciones. » — valeurs 2019-T1 à 2026-T2
#     seulement (note complémentaire du Cuadro : « A partir del año 2019 se calculó la subocupación
#     por Insuficiencia de tiempo de trabajo con una sola ocupación. »).
#   note 3/ « Las cifras son comparables con los demás trimestres menos con el 2do trim 2020. » —
#     valeurs 2017-T1 à 2026-T2 (2020-T2 absent du Cuadro pour cette ligne).
TAUX = {
    "Tasa de la Fuerza de Trabajo": "ephc.tasa_fuerza_trabajo",
    "Tasa de Ocupados": "ephc.tasa_ocupacion",
    "Tasa de Desocupados": "ephc.tasa_desocupacion",
    "Tasa de Subocupación por Insuficiencia de tiempo de trabajo (Subocupación visible )2/":
        "ephc.tasa_subocupacion_nota2",
    "Tasa de Subocupación por Insuficiencia de tiempo de trabajo (Subocupación visible )3/":
        "ephc.tasa_subocupacion_nota3",
}
SEXES = {"Hombres": "_hombres", "Mujeres": "_mujeres"}

ENTETE = """\
# Séries d'emploi du volume « marché du travail » (valeurs LUES, jamais calculées). Engendré par
# reperes_paraguay.releve_emploi ; ne pas éditer à la main.
# ine-ephc-tasas-2017-2026 : corpus/ine/empleo/tasas.xlsx, Cuadro N° 1, bloc « Total país »
#   (hors Boquerón, Alto Paraguay, communautés indigènes, logements collectifs ; pondération révisée
#   en 2025) ; trimestres 2017-T1 à 2026-T2.
#   ephc.tasa_subocupacion_nota2/nota3 : sous-emploi (subocupación por insuficiencia de tiempo de
#   trabajo, « subocupación visible »), deux définitions du Cuadro jamais raccordées (notes 2/ et 3/,
#   voir TAUX ci-dessous pour le texte exact) ; nota2 = 2019-T1–2026-T2, nota3 = 2017-T1–2026-T2
#   (hors 2020-T2).
# ine-ephc-ocupados-formales-2017-2026 : corpus/ine/empleo/ocupados-formales.xlsx, Cuadro N° 14,
#   feuille FORMALIDAD, colonne « % » des « Ocupados formales » (occupés non agropecuaires, occupation
#   principale ; formels = salariés cotisant à un régime de retraite et indépendants inscrits au RUC) ;
#   ligne « Total » et catégories professionnelles ; trimestres 2017-T1 à 2026-T2. L'INE ne publie pas
#   le % d'informels de ce tableau : il n'est pas calculé ici.
# ine-ocupacion-informal-2022-2025-cuadros : corpus/ine/empleo/informal-area-sexo.xls, Cuadro N° 1,
#   ligne « Total », sexes, aires (urbana/rural), colonne « % » des ocupados informales no agropecuarios (annuel).
# ine-ocupacion-informal-2022-2025-cuadros-2-6 : corpus/ine/empleo/informal-{edad,ingreso,categoria}.xls,
#   Cuadros N° 2 (âge), 4 (tranches de revenu mensuel en SM de l'année, SALARIÉS seulement : série
#   ephc.informalidad_asalariados_*) et 6 (catégorie professionnelle), colonne « % » (annuel 2022-2025).
# ine-ocupacion-informal-2022-2025-cuadros-3-8 : informal-{estudio,tamano,rama}.xls, Cuadros N° 3 (années
#   d'études), 7 (taille de l'entreprise) et 8 (branche ; « Electricidad, gas y agua » écartée : moins de 30 cas).
# ine-ephc-anexo-2017-2026-t3 : corpus/ine/empleo/anexo-ephc-2017-2026-t3.jina.md, CONVERSION TEXTE (r.jina.ai)
#   de l'Anexo EPHC 2017-2026 (INE, T3 2026), Cuadros 1 et 14 ; seulement les trimestres absents des xlsx
#   (2026-T3), à 1 décimale ; trimestres communs contrôlés à 0,05 près.
# ine-ocupacion-informal-2012-2022 : corpus/ine/empleo/informal-area-sexo-2012-2022.xls (édition archivée en 2023),
#   ligne « Total país » et sexes, colonne « % » : ephc.informalidad_no_agro_t4_2012* = 4e trimestre 2012-2022,
#   « Serie comparable », pondération ANTÉRIEURE à 2025, jamais raccordée à ephc.informalidad_no_agro (annuel révisé).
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


# ine-ephc-tasas-2017-2023-ed2023 : édition du Cuadro N° 1 archivée le 25-10-2023 (Wayback), avant la
# révision 2025 des pondérations ; un bloc par année, 2017-T1 à 2023-T2. Sert seulement à mesurer l'effet
# de la révision (texte de sec-emploi-definitions) ; le sous-emploi n'est pas comparé (deux définitions
# dans l'édition actuelle, notes 2/ et 3/).
EDITION_2023 = "ine/empleo/tasas-2023-10.xlsx"
TAUX_2023 = {"Tasa de la Fuerza de Trabajo": "ephc.tasa_fuerza_trabajo",
             "Tasa de Ocupados": "ephc.tasa_ocupacion",
             "Tasa de Desocupados": "ephc.tasa_desocupacion"}


def edition_2023() -> dict[str, dict[str, float]]:
    """Taux nationaux de l'édition 2023 du Cuadro 1 : {série: {« AAAA-Tn »: valeur}} (bloc « Total país »)."""
    import openpyxl

    ws = openpyxl.load_workbook(CORPUS / EDITION_2023, read_only=True, data_only=True).worksheets[0]
    out: dict[str, dict[str, float]] = {s: {} for s in TAUX_2023.values()}
    annee, total = None, False
    for r in ws.iter_rows(values_only=True):
        c = [x for x in r if x is not None]
        if not c:
            continue
        lib = str(c[0]).strip()
        if lib.startswith("Área de Residencia"):
            annee = int(re.search(r"\d{4}", str(c[1])).group())
        elif lib.startswith("Total país"):
            total = True
        elif lib in ("Urbana", "Rural"):
            total = False
        elif total:
            serie = next((s for k, s in TAUX_2023.items() if lib.startswith(k)), None)
            if serie:
                vals = [v for v in c[1:] if isinstance(v, (int, float))]
                for q, v in enumerate(vals, 1):
                    out[serie][f"{annee}-T{q}"] = float(v)
    return out


# Cuadros annuels « Ocupación informal 2022-2025 » : fichier, n° de Cuadro, source, libellé → série.
# Seule la colonne « % » des Ocupados informales est relevée ; pour un libellé répété (Hombres, Mujeres
# sous Urbana/Rural), seule la première occurrence (total du pays) l'est.
_INF = "ephc.informalidad_no_agro"
CUADROS_INFORMEL = [
    ("informal-area-sexo.xls", 1, "ine-ocupacion-informal-2022-2025-cuadros", {
        "Total 1/": _INF, "Hombres": _INF + "_hombres", "Mujeres": _INF + "_mujeres",
        "Urbana": _INF + "_urbana", "Rural": _INF + "_rural"}),
    ("informal-edad.xls", 2, "ine-ocupacion-informal-2022-2025-cuadros-2-6", {
        "15-19": _INF + "_edad_15_19", "20-24": _INF + "_edad_20_24", "25-29": _INF + "_edad_25_29",
        "30-34": _INF + "_edad_30_34", "35-39": _INF + "_edad_35_39", "40-44": _INF + "_edad_40_44",
        "45-49": _INF + "_edad_45_49", "50-54": _INF + "_edad_50_54", "55-59": _INF + "_edad_55_59",
        "60-64": _INF + "_edad_60_64", "65 y +": _INF + "_edad_65_mas"}),
    ("informal-ingreso.xls", 4, "ine-ocupacion-informal-2022-2025-cuadros-2-6", {  # SALARIÉS seulement
        "Total 1/": "ephc.informalidad_asalariados_no_agro",
        "Menos de 1 SM": "ephc.informalidad_asalariados_no_agro_sm_0_1",
        "1 SM a menos de 1,5 SM": "ephc.informalidad_asalariados_no_agro_sm_1_15",
        "1,5 SM a menos de 2 SM": "ephc.informalidad_asalariados_no_agro_sm_15_2",
        "2 SM a menos de 2,5 SM": "ephc.informalidad_asalariados_no_agro_sm_2_25",
        "2,5 SM a menos de 3 SM": "ephc.informalidad_asalariados_no_agro_sm_25_3",
        "3 SM y más": "ephc.informalidad_asalariados_no_agro_sm_3_mas"}),
    ("informal-categoria.xls", 6, "ine-ocupacion-informal-2022-2025-cuadros-2-6", {
        "Empleado /obrero público": _INF + "_cat_publico", "Empleado /obrero privado": _INF + "_cat_privado",
        "Empleador o patrón": _INF + "_cat_empleador", "Trabajador por cuenta propia": _INF + "_cat_cuenta_propia",
        "Trabajador familiar no remunerado": _INF + "_cat_familiar",
        "Trabajador/a doméstico/a": _INF + "_cat_domestico"}),
    ("informal-estudio.xls", 3, "ine-ocupacion-informal-2022-2025-cuadros-3-8", {
        "Sin instrucción": _INF + "_estudio_0", "1 a 6 años": _INF + "_estudio_1_6",
        "7 a 12 años": _INF + "_estudio_7_12", "13 a 18 años": _INF + "_estudio_13_18"}),
    ("informal-tamano.xls", 7, "ine-ocupacion-informal-2022-2025-cuadros-3-8", {
        "Microempresas": _INF + "_empresa_1_10", "Pequeña Empresa": _INF + "_empresa_11_30",
        "Medianas Empresas": _INF + "_empresa_31_50", "51 y más personas": _INF + "_empresa_51_mas"}),
    # Cuadro 8 : « Electricidad, gas y agua » non relevé (valeurs entre parenthèses = moins de 30 cas).
    ("informal-rama.xls", 8, "ine-ocupacion-informal-2022-2025-cuadros-3-8", {
        "Industrias manufactureras": _INF + "_rama_industria", "Construcción": _INF + "_rama_construccion",
        "Comercio, restaurant y hoteles": _INF + "_rama_comercio",
        "Transporte, almacenamiento y comunicaciones": _INF + "_rama_transporte",
        "Finanzas, seguros, inmuebles": _INF + "_rama_finanzas",
        "Servicios sociales, comunales y personales": _INF + "_rama_servicios"}),
]


def _informalite(out: list[str]) -> None:
    import xlrd

    for fichier, num, source, libelles in CUADROS_INFORMEL:
        s = xlrd.open_workbook(str(CORPUS / "ine/empleo" / fichier)).sheet_by_index(0)
        lignes = [s.row_values(i) for i in range(s.nrows)]
        annees = next(r for r in lignes if 2022.0 in r and 2025.0 in r)
        cols = [(int(a), j + 2) for j, a in enumerate(annees) if isinstance(a, float)]  # % : 2 col. après
        vus = set()
        for r in lignes:
            lib = str(r[1]).strip()
            serie = libelles.get(lib)
            if serie is None or serie in vus:
                continue
            vus.add(serie)
            for annee, j in cols:
                if isinstance(r[j], float):
                    out.append(_ligne(serie, annee, r[j], "%", source, f"Cuadro {num}, {lib}, %"))
        manquants = set(libelles.values()) - vus
        if manquants:
            raise ValueError(f"{fichier} : libellés non trouvés {sorted(manquants)}")


# Cuadro N° 14 (ocupados-formales.xlsx) : libellé de catégorie → suffixe de série.
CATEGORIES = {
    "Total2/": "", "Empleado /obrero público": "_publico", "Empleado /obrero privado": "_privado",
    "Empleador o patrón": "_empleador", "Trabajador por cuenta propia": "_cuenta_propia",
    "Trabajador/a doméstico/a": "_domestico",
}


def _formalite(out: list[str]) -> None:
    import openpyxl

    ws = openpyxl.load_workbook(CORPUS / "ine/empleo/ocupados-formales.xlsx", data_only=True)["FORMALIDAD"]
    lignes = list(ws.iter_rows(values_only=True))
    periodes, annee, trim = [], None, None
    for a, t, u in zip(lignes[2], lignes[3], lignes[5]):  # lignes 3 (année), 4 (trimestre), 6 (unité)
        if isinstance(a, str) and a.startswith("Año"):
            annee = int(a.split()[1])
        m = re.match(r"\s*(\d)", t) if isinstance(t, str) else None
        if m:
            trim = int(m.group(1))
        periodes.append(f"{annee}-T{trim}" if u == "%" and annee and trim else None)
    for r in lignes[6:14]:
        lib = (r[1] or "").strip()
        if lib not in CATEGORIES:
            continue
        for p, v in zip(periodes, r):
            if p and isinstance(v, (int, float)):
                out.append(_ligne("ephc.formalidad_no_agro" + CATEGORIES[lib], p, float(v), "%",
                                  "ine-ephc-ocupados-formales-2017-2026", f"Cuadro 14, {lib}, Ocupados formales, %"))


# Anexo EPHC 2017-2026 (publication INE codec=344, T3 2026) : le fichier xlsx n'a pu être obtenu que sous la
# forme d'une CONVERSION TEXTE (r.jina.ai, voir PROVENANCE.md) ; valeurs à 1 décimale telles qu'affichées,
# cellules en gras collées par « **** ». On n'en prend que les trimestres ABSENTS des xlsx ci-dessus, après avoir
# contrôlé que tous les trimestres communs concordent à l'arrondi de la publication (0,05).
ANEXO_JINA = "ine/empleo/anexo-ephc-2017-2026-t3.jina.md"
SOURCE_ANEXO = "ine-ephc-anexo-2017-2026-t3"
TAUX_ANEXO = {
    "Tasa de la Fuerza de Trabajo": "ephc.tasa_fuerza_trabajo",
    "Tasa de Ocupados": "ephc.tasa_ocupacion",
    "Tasa de Desocupados": "ephc.tasa_desocupacion",
    "Tasa de Subocupación por Insuficiencia de tiempo de trabajo2/": "ephc.tasa_subocupacion_nota2",
    "Tasa de Subocupación por Insuficiencia de tiempo de trabajo3/": "ephc.tasa_subocupacion_nota3",
}
PERIODES_ANEXO = [f"{a}-T{t}" for a in range(2017, 2027) for t in range(1, 5)][:39]  # 2017-T1 … 2026-T3


def _anexo_jina() -> dict[str, list[tuple[str, float, str]]]:
    """Série → [(période, valeur, localisation)] lus dans la conversion texte de l'Anexo (Cuadros 1 et 14)."""
    lignes = (CORPUS / ANEXO_JINA).read_text(encoding="utf-8").split("\n")
    res: dict[str, list[tuple[str, float, str]]] = {}

    def poser(serie, vals, loc, pas=1, rang=0):
        vals = vals[rang::pas]
        if len(vals) != len(PERIODES_ANEXO):
            raise ValueError(f"{ANEXO_JINA} : {serie} a {len(vals)} valeurs, {len(PERIODES_ANEXO)} attendues")
        res[serie] = [(p, float(v.replace(",", "")), loc) for p, v in zip(PERIODES_ANEXO, vals) if v != "-"]

    # Cuadro 1, bloc « Total país » (jusqu'à « Urbana »).
    i = next(k for k, l in enumerate(lignes) if l.startswith("**Total país"))
    courant = None
    for l in lignes[i + 1:]:
        if l.startswith("**Urbana"):
            break
        if l.startswith("**"):
            toks = [t for t in re.split(r"\*+", l) if t]
            courant = TAUX_ANEXO.get(toks[0]) if toks else None
            if courant:
                poser(courant, toks[1:], f"Anexo, Cuadro 1, Total país, {toks[0]}")
            continue
        m = re.match(r"(Hombres|Mujeres)(.*)", l)
        if m and courant:
            poser(courant + SEXES[m.group(1)], re.findall(r"\d+\.\d+|-", m.group(2)),
                  f"Anexo, Cuadro 1, Total país, {m.group(1)}")
    # Cuadro 14 (feuille FORMALIDAD) : triplets (total occupés, formels, %) par trimestre.
    i = next(k for k, l in enumerate(lignes) if "Sheet 14" in l)
    for l in lignes[i:]:
        if l.startswith("Fuente"):
            break
        lib = next((c for c in CATEGORIES if l.startswith(c) or l.startswith(f"**{c}")), None)
        if lib is None:
            continue
        reste = l[l.index(lib) + len(lib):]
        poser("ephc.formalidad_no_agro" + CATEGORIES[lib], re.findall(r"[\d,]+\.\d+|[\d,]+|-", reste),
              f"Anexo, Cuadro 14, {lib}, Ocupados formales, %", pas=3, rang=2)
    return res


def _complement_anexo(out: list[str]) -> None:
    """Ajoute les trimestres absents des xlsx, après contrôle de concordance des trimestres communs."""
    deja = {}
    for l in out[1:]:
        s, p, v = l.split(",")[:3]
        deja[(s, p)] = float(v)
    for serie, vals in _anexo_jina().items():
        for p, v, loc in vals:
            if (serie, p) in deja:
                if abs(deja[(serie, p)] - v) > 0.0501:
                    raise ValueError(f"Anexo ≠ xlsx : {serie} {p} {v} vs {deja[(serie, p)]}")
            else:
                out.append(_ligne(serie, p, v, "%", SOURCE_ANEXO, loc))


# Cuadros N° 5, 10 et 11 « Ocupación informal 2022 y 2025 » (dossier 318), lus en texte par r.jina.ai
# (corpus/ine/empleo/informal-*.jina.md, PROVENANCE.md) : libellé → suffixe de série.
SOURCE_5_11 = "ine-ocupacion-informal-2022-2025-cuadros-5-11"
DEPARTEMENTS = {
    "Asunción": "asuncion", "Concepción": "concepcion", "San Pedro": "san_pedro", "Cordillera": "cordillera",
    "Guairá": "guaira", "Caaguazú": "caaguazu", "Caazapá": "caazapa", "Itapúa": "itapua", "Misiones": "misiones",
    "Paraguarí": "paraguari", "Alto Paraná": "alto_parana", "Central": "central", "Ñeembucú": "neembucu",
    "Amambay": "amambay", "Canindeyú": "canindeyu", "Pdte. Hayes": "presidente_hayes"}
ANCIENNETE = {
    "Menos de 2 meses": "0_2m", "Dos meses a menos de 1 año": "2m_1a",
    "Mayor o igual a 1 año pero menor a dos años": "1_2a",
    "Mayor o igual a 2 años pero menor a tres años": "2_3a", "Tres años y más": "3a_mas"}


def _lignes_jina(fichier: str) -> dict[str, list[float]]:
    """Lignes « libellé n1 n2 … » d'un tableau converti en texte (milliers à virgule, décimales à point)."""
    import re

    res = {}
    for l in (CORPUS / "ine/empleo" / fichier).read_text(encoding="utf-8").splitlines():
        l = l.replace("**", " ").strip()
        m = re.match(r"^(.+?)\s+((?:[\d,]+(?:\.\d+)?\s*)+)$", l)
        if m:
            res[m.group(1).strip()] = [float(x.replace(",", "")) for x in m.group(2).split()]
    return res


def _informalite_5_11(out: list[str]) -> None:
    # total publié par le Cuadro 1 (déjà relevé), par année, à 0,1 point
    c1 = {int(l.split(",")[1]): round(float(l.split(",")[2]), 1) for l in out if l.startswith(_INF + ",")}
    for fichier, num, libelles, prefixe in (("informal-departamento.jina.md", 11, DEPARTEMENTS, "_dpto_"),
                                            ("informal-antiguedad.jina.md", 5, ANCIENNETE, "_antig_")):
        lignes = _lignes_jina(fichier)
        tot = next(v for k, v in lignes.items() if k.startswith("Total"))
        assert [round(tot[3 * k + 2], 1) for k in range(4)] == [c1[a] for a in (2022, 2023, 2024, 2025)], fichier
        for lib, suffixe in libelles.items():
            v = lignes[lib]
            assert len(v) == 12, (fichier, lib)
            for k, annee in enumerate((2022, 2023, 2024, 2025)):
                out.append(_ligne(_INF + prefixe + suffixe, annee, v[3 * k + 2], "%", SOURCE_5_11,
                                  f"Cuadro {num}, {lib}, %"))
    lignes = _lignes_jina("informal-pobreza.jina.md")
    for lib, suffixe in (("Pobre", "_pobre"), ("No pobre", "_no_pobre")):
        out.append(_ligne(_INF + suffixe, 2025, lignes[lib][2], "%", SOURCE_5_11,
                          f"Cuadro 10, {lib}, % (fila)"))
        out.append(_ligne(_INF + suffixe + "_part_informels", 2025, lignes[lib][3], "%", SOURCE_5_11,
                          f"Cuadro 10, {lib}, % (columna)"))


# ine-ocupacion-informal-2012-2022 : édition archivée (Wayback 20231027) du Cuadro « ocupación informal según área
# y sexo, EPH 2012-2022 » : 4e trimestre, « Serie comparable » (EPH 2012-2016, EPHC 2017-2022), pondération
# ANTÉRIEURE à la révision 2025 ; jamais raccordée à la série annuelle révisée 2022-2025 (2022 : 63,0 contre 62,5).
# Note 2/ appelée sur les colonnes 2017-2018 mais absente du fichier.
INFORMEL_ANCIEN = "ine/empleo/informal-area-sexo-2012-2022.xls"
LIBELLES_ANCIEN = {"Total país 1/": "ephc.informalidad_no_agro_t4_2012"}


def _informalite_2012_2022(out: list[str]) -> None:
    import xlrd

    s = xlrd.open_workbook(str(CORPUS / INFORMEL_ANCIEN)).sheet_by_index(0)
    annees, sous = s.row_values(2), s.row_values(4)
    cols, a = [], None
    for j, (x, u) in enumerate(zip(annees, sous)):
        a = int(x) if isinstance(x, float) else a
        if str(u).strip() == "%":
            cols.append((a, j))
    if [c[0] for c in cols] != list(range(2012, 2023)):
        raise ValueError(f"{INFORMEL_ANCIEN} : années inattendues {cols}")
    bloc = None
    for i in range(s.nrows):
        r = s.row_values(i)
        lib = str(r[1]).strip()
        if lib in LIBELLES_ANCIEN:
            bloc = LIBELLES_ANCIEN[lib]
            series = {bloc: lib}
        elif bloc and lib in ("Hombres", "Mujeres"):
            series = {bloc + ("_hombres" if lib == "Hombres" else "_mujeres"): lib}
        else:
            bloc = None if lib else bloc
            continue
        for serie, l in series.items():
            for annee, j in cols:
                out.append(_ligne(serie, annee, r[j], "%", "ine-ocupacion-informal-2012-2022",
                                  f"Total país, {l}, %"))
        if lib == "Mujeres":
            bloc = None


# Même édition archivée (Wayback 20231025, dossier documento/50) : autres Cuadros de la « serie comparable »
# 2012-2022 (4e trimestre, pondération antérieure). Libellé → suffixe ; mêmes suffixes que CUADROS_INFORMEL quand
# les classes sont les mêmes (les tailles d'entreprise ne le sont pas). Contrôle : ligne « Total 1/ » = Cuadro
# área y sexo. Non relevés : « No disponible », « No sabe », « Electricidad, gas y agua » (moins de 30 cas).
_ANC = "ephc.informalidad_no_agro_t4_2012"
CUADROS_ANCIENS = [
    ("informal-categoria-2012-2022.xls", {
        "Empleado /obrero público": "_cat_publico", "Empleado /obrero privado": "_cat_privado",
        "Empleador o patrón": "_cat_empleador", "Trabajador por cuenta propia": "_cat_cuenta_propia",
        "Trabajador familiar no remunerado": "_cat_familiar", "Trabajador doméstico": "_cat_domestico"}),
    ("informal-edad-2012-2022.xls", {
        "15-19": "_edad_15_19", "20-24": "_edad_20_24", "25-29": "_edad_25_29", "30-34": "_edad_30_34",
        "35-39": "_edad_35_39", "40-44": "_edad_40_44", "45-49": "_edad_45_49", "50-54": "_edad_50_54",
        "55-59": "_edad_55_59", "60-64": "_edad_60_64", "65 y más": "_edad_65_mas"}),
    ("informal-estudio-2012-2022.xls", {
        "Sin instrucción": "_estudio_0", "1 a 6 años": "_estudio_1_6", "7 a 12 años": "_estudio_7_12",
        "13 a 18 años": "_estudio_13_18"}),
    ("informal-tamano-2012-2022.xls", {
        "Solo": "_empresa_1", "2 a 5 personas": "_empresa_2_5", "6 a 10 personas": "_empresa_6_10",
        "11 a 20 personas": "_empresa_11_20", "21 a 50 personas": "_empresa_21_50",
        "51 a 100 personas": "_empresa_51_100", "101 a 500 personas": "_empresa_101_500",
        "Más de 500 personas": "_empresa_500_mas"}),
    ("informal-rama-2012-2022.xls", {
        "Industrias manufactureras": "_rama_industria", "Construcción": "_rama_construccion",
        "Comercio, restaurant y hoteles": "_rama_comercio",
        "Transporte, almacenamiento y comunicaciones": "_rama_transporte",
        "Finanzas, seguros, inmuebles": "_rama_finanzas",
        "Servicios sociales, comunales y personales": "_rama_servicios"}),
]
SOURCE_ANCIENS = "ine-ocupacion-informal-2012-2022-cuadros"


def _informalite_2012_2022_groupes(out: list[str]) -> None:
    import xlrd

    total = {int(l.split(",")[1]): float(l.split(",")[2]) for l in out if l.startswith(_ANC + ",")}
    for fichier, libelles in CUADROS_ANCIENS:
        s = xlrd.open_workbook(str(CORPUS / "ine/empleo" / fichier)).sheet_by_index(0)
        cols, a = [], None
        for j, (x, u) in enumerate(zip(s.row_values(2), s.row_values(4))):
            a = int(x) if isinstance(x, float) else a
            if str(u).strip() == "%":
                cols.append((a, j))
        if [c[0] for c in cols] != list(range(2012, 2023)):
            raise ValueError(f"{fichier} : années inattendues {cols}")
        vus = set()
        for i in range(s.nrows):
            r = s.row_values(i)
            lib = str(r[1]).strip()
            if lib == "Total 1/":
                if any(abs(r[j] - total[a]) > 0.0501 for a, j in cols):  # colonne 2022 arrondie à 1 déc. (sauf âge)
                    raise ValueError(f"{fichier} : total ≠ Cuadro área y sexo")
                continue
            if lib not in libelles:
                continue
            vus.add(lib)
            for annee, j in cols:
                if isinstance(r[j], float):
                    out.append(_ligne(_ANC + libelles[lib], annee, r[j], "%", SOURCE_ANCIENS, f"{lib}, %"))
        if set(libelles) - vus:
            raise ValueError(f"{fichier} : libellés non trouvés {sorted(set(libelles) - vus)}")


# Pauvreté : Cuadro « según condición de pobreza » 2017-2022 (même édition, 4e trimestre, hors domestiques sin
# retiro, donc total ≠ Cuadro área y sexo) et 2023-2024 (édition « Anual », documento/26, Wayback 20250902, encore
# à l'ancienne pondération). % (Fila) = part des informels dans le groupe ; % (Columna) = part du groupe parmi les
# informels.
PAUVRETE_ANCIENNE = [
    ("informal-pobreza-2017-2022.xls", _ANC, "ine-ocupacion-informal-pobreza-2017-2022", range(2017, 2023)),
    ("informal-pobreza-2023-2024.xls", "ephc.informalidad_no_agro_anual_ant",
     "ine-ocupacion-informal-pobreza-2023-2024", range(2023, 2025)),
]


def _informalite_pauvrete_ancienne(out: list[str]) -> None:
    import xlrd

    for fichier, prefixe, source, annees in PAUVRETE_ANCIENNE:
        s = xlrd.open_workbook(str(CORPUS / "ine/empleo" / fichier)).sheet_by_index(0)
        ans = [int(x) for x in s.row_values(2) if isinstance(x, float)]
        unites = s.row_values(5)
        fila = [j for j, u in enumerate(unites) if str(u).strip() == "%(Fila)"]
        if ans != list(annees) or len(fila) != len(ans):
            raise ValueError(f"{fichier} : en-têtes inattendus {ans}")
        for i in range(s.nrows):
            r = s.row_values(i)
            lib = str(r[1]).strip()
            suffixe = {"Total": "_hors_sin_retiro", "Pobre": "_pobre", "No pobre": "_no_pobre"}.get(lib)
            if suffixe is None:
                continue
            for annee, j in zip(ans, fila):
                out.append(_ligne(prefixe + suffixe, annee, r[j], "%", source, f"{lib}, % (fila)"))
                if lib != "Total":
                    out.append(_ligne(prefixe + suffixe + "_part_informels", annee, r[j + 1], "%", source,
                                      f"{lib}, % (columna)"))


def releve() -> str:
    out = [ENTETE]
    _taux(out)
    _formalite(out)
    _complement_anexo(out)
    _informalite(out)
    _informalite_5_11(out)
    _informalite_2012_2022(out)
    _informalite_2012_2022_groupes(out)
    _informalite_pauvrete_ancienne(out)
    return "".join(out)


def main() -> int:
    SORTIE.write_text(releve(), encoding="utf-8")
    print(f"releve_emploi : {SORTIE} écrit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
