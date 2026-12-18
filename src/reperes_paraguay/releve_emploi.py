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


def releve() -> str:
    out = [ENTETE]
    _taux(out)
    _formalite(out)
    _informalite(out)
    return "".join(out)


def main() -> int:
    SORTIE.write_text(releve(), encoding="utf-8")
    print(f"releve_emploi : {SORTIE} écrit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
