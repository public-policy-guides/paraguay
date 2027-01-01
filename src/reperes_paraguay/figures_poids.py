"""Figures « Ce que pèse … » des présentations de volume, en blocs Markdown statiques.

Les valeurs sont lues dans ``data/series/securite-sociale.csv`` (relevées sur pièce, jamais calculées
ici) ; pour chaque figure et chaque langue, la commande écrit :

- ``site/<l>/<volume>/_gen/poids-<slug>.png`` : le graphique (dans `_gen/`, versionné, pas `_fig/` ignoré) ;
- ``site/<l>/<volume>/_gen/poids-<slug>.md`` : le bloc à onglets (graphique, données), la ligne
  Source et la note de lecture, que le ``index.qmd`` inclut par ``{{< include _gen/poids-<slug>.md >}}``.

Aucun noyau Jupyter au rendu (comme ``ppg-generate``) ; un fichier n'est réécrit que s'il change.

Usage : ``uv run python -m reperes_paraguay.figures_poids [--racine .]``
"""

from __future__ import annotations

import argparse
import csv
import io
from dataclasses import dataclass, field, replace
from pathlib import Path

LANGUES = ("en", "es")
CSV = Path("data/series/securite-sociale.csv")
CSV_PAUVRETE = Path("data/series/pauvrete.csv")
CSV_SML = Path("data/series/salaire-minimum.csv")
CSV_MACRO = Path("data/series/macro.csv")  # engendré par reperes_paraguay.releve_macro
CSV_EMPLOI = Path("data/series/emploi.csv")  # engendré par reperes_paraguay.releve_emploi
CSV_INEGALITES = Path("data/series/inegalites.csv")  # engendré par reperes_paraguay.releve_inegalites
CSV_COUVERTURE = Path("data/series/couverture.csv")  # engendré par reperes_paraguay.releve_couverture
CSV_PAUVRETE_INE = Path("data/series/pauvrete-ine.csv")  # engendré par reperes_paraguay.releve_pauvrete_ine

ONGLETS = {"en": ("Chart", "Data"), "es": ("Gráfico", "Datos")}
SOURCE = {"en": "Source", "es": "Fuente"}
NOTE = {"en": "Note", "es": "Nota"}
ANNEE = {"en": "Year", "es": "Año"}
TRIMESTRE = {"en": "Quarter", "es": "Trimestre"}


def _periode(p: str):
    """« 2025 » → 2025 ; « 2025-T4 » → (2025, 4) (trimestre)."""
    if "-T" in p:
        a, q = p.split("-T")
        return (int(a), int(q))
    return int(p)


def _etiquette(p, langue: str) -> str:
    if isinstance(p, tuple):
        return f"{p[0]} {'Q' if langue == 'en' else 'T'}{p[1]}"
    return str(p)


def lire_series(chemin: Path) -> dict[str, dict]:
    lignes = [ligne for ligne in chemin.read_text(encoding="utf-8").splitlines()
              if ligne and not ligne.startswith("#")]
    series: dict[str, dict[int, float]] = {}
    for r in csv.DictReader(lignes):
        series.setdefault(r["serie"], {})[_periode(r["annee"])] = float(r["valeur"])
    return series


def series_figure(fig: "Figure", racine: Path) -> dict[str, dict]:
    """Séries de la figure ; si `prix_de`, montants × IPC(prix_de) / IPC(année) — valeurs calculées."""
    series = lire_series(racine / fig.csv)
    for autre in fig.autres_csv:
        series.update(lire_series(racine / autre))
    for nom, fonction in fig.derivees:
        series[nom] = fonction(series)
    if fig.prix_de is None:
        return series
    ipc = lire_series(racine / CSV_MACRO)["bcp.ipc_1980"]
    for c in fig.colonnes:
        series[c.serie] = {a: v * ipc[fig.prix_de] / ipc[a] for a, v in series[c.serie].items()}
    return series


def part(num: str, den: str):
    """Série calculée : num / den × 100, années communes."""
    return lambda s: {a: v / s[den][a] * 100 for a, v in s[num].items() if a in s[den]}


def aux_prix(serie: str, annee: int):
    """Série calculée : montant × IPC(annee) / IPC(année) (IPC annuel BCP, cuadro 11 ; dans macro.csv)."""
    return lambda s: {a: v * s["bcp.ipc_1980"][annee] / s["bcp.ipc_1980"][a] for a, v in s[serie].items()}


def nombre(x: float, langue: str, decimales: int = 0) -> str:
    """799664 → « 799,664 » (en) / « 799.664 » (es) ; 8.86 → « 8.86 » / « 8,86 »."""
    s = f"{x:,.{decimales}f}"
    if langue == "es":
        s = s.replace(",", " ").replace(".", ",").replace(" ", ".")
    return s.replace("-", "−")


@dataclass
class Colonne:
    serie: str
    titre: dict[str, str]
    decimales: int = 0
    facteur: float = 1  # changement d'unité à l'affichage (ex. millions → milliards : 1e-3)


@dataclass
class Figure:
    slug: str
    volume: str
    titre: dict[str, str]
    colonnes: list[Colonne]
    source: dict[str, str]
    note: dict[str, str]
    trace: str  # « barres », « panneaux », « soldes », « lignes », « paliers », « secteurs »
    etiquettes: dict[str, dict[str, str]] = field(default_factory=dict)
    csv: Path = CSV
    prefixe: str = "poids"  # nom des fichiers : _gen/<prefixe>-<slug>.{md,png}
    lacunes: tuple[int, ...] = ()  # « paliers » : années où le niveau n'est pas connu (pas de trait)
    prix_de: int | None = None  # montants convertis aux prix de cette année (IPC annuel BCP, cuadro 11)
    panneaux: tuple = ()  # « grille » : ({langue: titre}, (série, …)) par panneau ; légende = etiquettes
    donnees: list[Colonne] = field(default_factory=list)  # colonnes de l'onglet Données seulement (non tracées)
    derivees: tuple = ()  # (nom, fonction(séries) → {année: valeur}) : séries CALCULÉES ici (parts, prix constants)
    autres_csv: tuple[Path, ...] = ()  # CSV lus en plus de `csv` (séries de deux relevés dans une même figure)
    ymax: float | None = None  # « grille » : même échelle 0-ymax dans tous les panneaux (parts comparables)

    @property
    def nom(self) -> str:
        return f"{self.prefixe}-{self.slug}" if self.prefixe else self.slug


FIGURES = [
    Figure(
        slug="ips-cotizantes", volume="cotisations_sociales",
        titre={"en": "Active contributors to the IPS, 2020-2024 (persons, December)",
               "es": "Cotizantes activos del IPS, 2020-2024 (personas, diciembre)"},
        colonnes=[Colonne("ips.cotizantes", {"en": "Active contributors (persons)",
                                             "es": "Cotizantes activos (personas)"})],
        source={"en": "Ministry of Labour, Employment and Social Security (MTESS), *Boletín Estadístico "
                      "de Seguridad Social 2025*, cuadro 67 [@mtess_bess_2025, p. 122].",
                "es": "Ministerio de Trabajo, Empleo y Seguridad Social (MTESS), *Boletín Estadístico "
                      "de Seguridad Social 2025*, cuadro 67 [@mtess_bess_2025, p. 122]."},
        note={"en": "persons with at least one contribution, stock in December of each year, from the "
                    "administrative records of the IPS as harmonised by the MTESS; the figures may differ "
                    "from those published by the IPS. The revenue those contributions yield is "
                    "given in the chapter on IPS contributions, from the yearbook of the IPS.",
              "es": "personas con al menos un aporte, stock de diciembre de cada año, a partir de los "
                    "registros administrativos del IPS armonizados por el MTESS; las cifras pueden "
                    "diferir de las que publica el IPS. Lo que recaudan esos aportes figura en el "
                    "capítulo sobre los aportes al IPS, según el anuario del IPS."},
        trace="barres",
    ),
    Figure(
        slug="ipsa-cotizantes", volume="cotisations_sociales",
        titre={"en": "Contributors to the IPS according to the institute, 2016-2025 (thousands, December)",
               "es": "Cotizantes del IPS según el instituto, 2016-2025 (miles, diciembre)"},
        colonnes=[
            Colonne("ips_anuario.titulares", {"en": "All contributors (thousands)",
                                              "es": "Total de cotizantes (miles)"}, 1, facteur=1e-3),
            Colonne("ips_anuario.regimen_general", {"en": "General scheme (thousands)",
                                                    "es": "Régimen general (miles)"}, 1, facteur=1e-3),
        ],
        source={"en": "Instituto de Previsión Social (IPS), *Anuario Estadístico Institucional 2025* "
                      "[@ips-anuario-estadistico-2025, pp. 21-22].",
                "es": "Instituto de Previsión Social (IPS), *Anuario Estadístico Institucional 2025* "
                      "[@ips-anuario-estadistico-2025, pp. 21-22]."},
        note={"en": "stocks in December of each year, from the contribution records of the IPS. "
                    "“All contributors” (*titulares*) adds to the general scheme the special scheme — "
                    "which includes teachers, voluntary affiliates and pensioners who contribute for "
                    "health — and a small non-contributory scheme; dependants (*beneficiarios*) are not "
                    "counted. These counts differ from the active contributors published by the "
                    "Ministry of Labour, shown in the introduction to this volume, and are not joined to them.",
              "es": "stocks de diciembre de cada año, según los registros de aportes del IPS. El "
                    "« total de cotizantes » (titulares) suma al régimen general el régimen especial "
                    "— que incluye a docentes, afiliados voluntarios y jubilados que aportan para la "
                    "salud — y un pequeño régimen no contributivo; no se cuentan los beneficiarios "
                    "(familiares). Estos recuentos difieren de los cotizantes activos que publica el "
                    "Ministerio de Trabajo, presentados en la introducción de este volumen, y no se empalman con ellos."},
        trace="lignes",
        etiquettes={"en": {"ips_anuario.titulares": "All contributors",
                           "ips_anuario.regimen_general": "General scheme", "y": "Thousands"},
                    "es": {"ips_anuario.titulares": "Total de cotizantes",
                           "ips_anuario.regimen_general": "Régimen general", "y": "Miles"}},
    ),
    Figure(
        slug="ipsa-recettes", volume="cotisations_sociales",
        titre={"en": "Contribution revenue and pension expenditure of the IPS, 2014-2025 (PYG billion)",
               "es": "Ingresos por aportes y gasto en jubilaciones del IPS, 2014-2025 "
                     "(miles de millones de PYG)"},
        colonnes=[
            Colonne("ips_anuario.cont_ss", {"en": "Contributions, income statement (PYG billion)",
                                            "es": "Aportes, estado de resultados (miles de millones de PYG)"},
                    facteur=1e-9),
            Colonne("ips_anuario.gasto_jubilados", {"en": "Pensions, budget obligations (PYG billion)",
                                                    "es": "Jubilaciones, monto obligado (miles de millones de PYG)"},
                    facteur=1e-9),
        ],
        source={"en": "IPS, *Anuario Estadístico Institucional* 2014, 2015, 2017, 2020 and 2025 "
                      "[@ips-anuario-estadistico-2014; @ips-anuario-estadistico-2015; "
                      "@ips-anuario-estadistico-2017, p. 125; @ips-anuario-estadistico-2020, p. 124; "
                      "@ips-anuario-estadistico-2025, pp. 138, 140].",
                "es": "IPS, *Anuario Estadístico Institucional* 2014, 2015, 2017, 2020 y 2025 "
                      "[@ips-anuario-estadistico-2014; @ips-anuario-estadistico-2015; "
                      "@ips-anuario-estadistico-2017, p. 125; @ips-anuario-estadistico-2020, p. 124; "
                      "@ips-anuario-estadistico-2025, pp. 138, 140]."},
        note={"en": "published in current guaraníes, shown here in billions (no price adjustment). "
                    "The two lines come from two different accounts and are not a balance. "
                    "Contributions: item 5.1.2 “Cont. a la Seguridad Social” of the income statement, "
                    "all funds together (pensions, health, administration); 2016 not read. Pensions: "
                    "amount committed (*obligado*) under the budget activity “Gestión para jubilados "
                    "y pensionados”, from 2016.",
              "es": "publicado en guaraníes corrientes, presentado aquí en miles de millones (sin "
                    "ajuste por precios). Las dos líneas provienen de dos cuentas distintas y no "
                    "forman un saldo. Aportes: rubro 5.1.2 « Cont. a la Seguridad Social » del estado "
                    "de resultados, todos los fondos juntos (jubilaciones, salud, administración); "
                    "2016 no relevado. Jubilaciones: monto obligado de la actividad presupuestaria "
                    "« Gestión para jubilados y pensionados », desde 2016."},
        trace="lignes",
        etiquettes={"en": {"ips_anuario.cont_ss": "Contributions (income statement)",
                           "ips_anuario.gasto_jubilados": "Pensions (obligations)",
                           "y": "PYG billion"},
                    "es": {"ips_anuario.cont_ss": "Aportes (estado de resultados)",
                           "ips_anuario.gasto_jubilados": "Jubilaciones (obligado)",
                           "y": "Miles de millones de PYG"}},
    ),
    Figure(
        slug="retraites-effectifs", volume="retraites",
        titre={"en": "Contributors and pensioners of the IPS and of the Caja Fiscal, 2020-2024 "
                     "(persons, December)",
               "es": "Cotizantes y jubilados/pensionados del IPS y de la Caja Fiscal, 2020-2024 "
                     "(personas, diciembre)"},
        colonnes=[
            Colonne("ips.cotizantes", {"en": "IPS contributors", "es": "Cotizantes IPS"}),
            Colonne("ips.pasivos", {"en": "IPS pensioners", "es": "Jubilados/pensionados IPS"}),
            Colonne("ips.ratio_activos_pasivos", {"en": "IPS ratio", "es": "Relación IPS"}, 2),
            Colonne("cajafiscal.cotizantes", {"en": "Caja Fiscal contributors",
                                              "es": "Cotizantes Caja Fiscal"}),
            Colonne("cajafiscal.pasivos", {"en": "Caja Fiscal pensioners",
                                           "es": "Jubilados/pensionados Caja Fiscal"}),
            Colonne("cajafiscal.ratio_activos_pasivos", {"en": "Caja Fiscal ratio",
                                                         "es": "Relación Caja Fiscal"}, 2),
        ],
        source={"en": "MTESS, *Boletín Estadístico de Seguridad Social 2025*, cuadros 67-69 "
                      "[@mtess_bess_2025, p. 122].",
                "es": "MTESS, *Boletín Estadístico de Seguridad Social 2025*, cuadros 67-69 "
                      "[@mtess_bess_2025, p. 122]."},
        note={"en": "stocks in December of each year, from the administrative records of the funds as "
                    "harmonised by the MTESS. Pensioners include survivors. The ratio is the number of "
                    "active contributors per pensioner, as published by the MTESS (cuadro 69). The "
                    "counts of the Ministry of Economy and Finance for the Caja Fiscal follow other "
                    "definitions and are not added to this series.",
              "es": "stocks de diciembre de cada año, a partir de los registros administrativos de las "
                    "cajas armonizados por el MTESS. Los jubilados/pensionados incluyen a los "
                    "sobrevivientes. La relación es el número de cotizantes activos por "
                    "jubilado/pensionado, tal como la publica el MTESS (cuadro 69). Los recuentos del "
                    "Ministerio de Economía y Finanzas para la Caja Fiscal siguen otras definiciones y "
                    "no se añaden a esta serie."},
        trace="panneaux",
        etiquettes={"en": {"cot": "Active contributors (thousands)", "pas": "Pensioners (thousands)"},
                    "es": {"cot": "Cotizantes activos (miles)", "pas": "Jubilados/pensionados (miles)"}},
    ),
    Figure(
        slug="caja-fiscal-saldo", volume="retraites",
        titre={"en": "Balance of the Caja Fiscal by programme, 2021-2025 (USD million)",
               "es": "Saldo de la Caja Fiscal por programa, 2021-2025 (millones de USD)"},
        colonnes=[
            Colonne("cajafiscal.saldo_civil", {"en": "Civil programme (USD million)",
                                               "es": "Programa civil (millones de USD)"}),
            Colonne("cajafiscal.saldo_no_civil", {"en": "Non-civil programme (USD million)",
                                                  "es": "Programa no civil (millones de USD)"}),
            Colonne("cajafiscal.saldo", {"en": "Total (USD million)", "es": "Total (millones de USD)"}),
            Colonne("cajafiscal.saldo_pib", {"en": "Total (% of GDP)", "es": "Total (% del PIB)"}, 1),
        ],
        source={"en": "Ministry of Economy and Finance (MEF), *Informe de las Finanzas Públicas 2025*, "
                      "tabla 33, from the DGJP [@mef_ifp_2025, tabla 33].",
                "es": "Ministerio de Economía y Finanzas (MEF), *Informe de las Finanzas Públicas 2025*, "
                      "tabla 33, con datos de la DGJP [@mef_ifp_2025, tabla 33]."},
        note={"en": "balance of each programme in millions of current US dollars, as published by "
                    "the MEF from the accounts of the DGJP; a negative value is a deficit. The civil "
                    "programme covers the public administration, teachers, university staff and "
                    "judges; the non-civil programme, the armed forces and the police. According to "
                    "the MEF, the deficit of the non-civil programme is financed by the Treasury, and "
                    "the civil surpluses of 2022 and 2023 came from non-recurring revenue.",
              "es": "saldo de cada programa en millones de dólares corrientes, tal como lo publica el "
                    "MEF a partir de la contabilidad de la DGJP; un valor negativo es un déficit. El "
                    "programa civil comprende la administración pública, el magisterio, los docentes "
                    "universitarios y los magistrados; el programa no civil, las Fuerzas Armadas y la "
                    "Policía. Según el MEF, el déficit del programa no civil se financia con recursos "
                    "del Tesoro, y los superávits civiles de 2022 y 2023 provinieron de ingresos "
                    "extraordinarios de carácter no permanente."},
        trace="soldes",
        etiquettes={"en": {"civil": "Civil programme", "nc": "Non-civil programme", "tot": "Total",
                           "y": "USD million"},
                    "es": {"civil": "Programa civil", "nc": "Programa no civil", "tot": "Total",
                           "y": "Millones de USD"}},
    ),
    Figure(
        slug="caja-fiscal-flux", volume="retraites",
        titre={"en": "Revenue and expenditure of the Caja Fiscal, 2003-2025 (PYG billion)",
               "es": "Ingresos y gastos de la Caja Fiscal, 2003-2025 (miles de millones de PYG)"},
        colonnes=[
            Colonne("cajafiscal.ingreso", {"en": "Revenue (PYG billion)",
                                           "es": "Ingresos (miles de millones de PYG)"}, facteur=1e-3),
            Colonne("cajafiscal.gasto", {"en": "Expenditure (PYG billion)",
                                         "es": "Gastos (miles de millones de PYG)"}, facteur=1e-3),
        ],
        source={"en": "Ministry of Economy and Finance (MEF), “Situación de la Caja Fiscal”, tables "
                      "“Evolución del Ingreso” and “Evolución del Gasto”, line TOTAL "
                      "[@mef-situacion-caja-fiscal].",
                "es": "Ministerio de Economía y Finanzas (MEF), «Situación de la Caja Fiscal», tablas "
                      "«Evolución del Ingreso» y «Evolución del Gasto», línea TOTAL "
                      "[@mef-situacion-caja-fiscal]."},
        note={"en": "published in millions of current guaraníes, shown here in billions (no price "
                    "adjustment); all six programmes. The page does not state its scope. Its "
                    "expenditure for 2010-2019 equals the pensions of the 2021 public-finance report, "
                    "which leave out the thirteenth monthly payment paid by the Treasury in December, "
                    "and so does its revenue for 2013-2019; its revenue for 2010-2012 is higher, a "
                    "revision [@mef_ifp_pgn2021, pp. 38-39]. Revenue in 2022 and 2023 includes "
                    "non-recurring transfers for vacant posts [@mef_ifp_2024, p. 19, note 1; "
                    "@mef_ifp_2025, p. 67].",
              "es": "publicado en millones de guaraníes corrientes, presentado aquí en miles de "
                    "millones (sin ajuste por precios); los seis programas. La página no precisa su "
                    "alcance. Sus gastos de 2010-2019 coinciden con las jubilaciones del informe de "
                    "finanzas públicas de 2021, que no incluyen el 13.º haber que el Tesoro paga en "
                    "diciembre, al igual que sus ingresos de 2013-2019; sus ingresos de 2010-2012 son "
                    "más altos, una revisión [@mef_ifp_pgn2021, pp. 38-39]. Los ingresos de 2022 y "
                    "2023 incluyen transferencias no permanentes por cargos vacantes "
                    "[@mef_ifp_2024, p. 19, nota 1; @mef_ifp_2025, p. 67]."},
        trace="lignes",
        etiquettes={"en": {"cajafiscal.ingreso": "Revenue",
                           "cajafiscal.gasto": "Expenditure", "y": "PYG billion"},
                    "es": {"cajafiscal.ingreso": "Ingresos",
                           "cajafiscal.gasto": "Gastos", "y": "Miles de millones de PYG"}},
    ),
    Figure(
        slug="caja-fiscal-secteurs", volume="retraites",
        titre={"en": "Financial result of the Caja Fiscal by sector, 2003-2025 (PYG billion)",
               "es": "Resultado financiero de la Caja Fiscal por sector, 2003-2025 (miles de millones de PYG)"},
        colonnes=[
            Colonne(f"cajafiscal.resultado_{cle}", titres, facteur=1e-3)
            for cle, titres in (
                ("admin", {"en": "Civil administration", "es": "Administración Pública"}),
                ("magistrados", {"en": "Judges", "es": "Magistrados Judiciales"}),
                ("magisterio", {"en": "Teachers", "es": "Magisterio Nacional"}),
                ("docentes_univ", {"en": "University teaching staff", "es": "Docentes Universitarios"}),
                ("ffaa", {"en": "Armed forces", "es": "Fuerzas Armadas"}),
                ("policia", {"en": "Police", "es": "Fuerzas Policiales"}),
            )
        ],
        source={"en": "Ministry of Economy and Finance (MEF), “Situación de la Caja Fiscal”, table "
                      "“Superávit/Déficit”, one line per sector [@mef-situacion-caja-fiscal].",
                "es": "Ministerio de Economía y Finanzas (MEF), «Situación de la Caja Fiscal», tabla "
                      "«Superávit/Déficit», una línea por sector [@mef-situacion-caja-fiscal]."},
        note={"en": "revenue less expenditure of each sector, published in millions of current "
                    "guaraníes, shown here in billions (no price adjustment); a negative value is a "
                    "deficit. The six lines add up to the total of the page. Same scope as the totals "
                    "shown in the presentation of this volume: the thirteenth monthly payment paid by "
                    "the Treasury is left out at least for 2010-2019, and revenue in 2022 and 2023 "
                    "includes non-recurring transfers for vacant posts [@mef_ifp_pgn2021, pp. 38-39; "
                    "@mef_ifp_2024, p. 19, note 1].",
              "es": "ingresos menos gastos de cada sector, publicados en millones de guaraníes "
                    "corrientes, presentados aquí en miles de millones (sin ajuste por precios); un "
                    "valor negativo es un déficit. Las seis líneas suman el total de la página. Mismo "
                    "alcance que los totales presentados al inicio de este volumen: el 13.º haber que "
                    "paga el Tesoro queda fuera al menos en 2010-2019, y los ingresos de 2022 y 2023 "
                    "incluyen transferencias no permanentes por cargos vacantes "
                    "[@mef_ifp_pgn2021, pp. 38-39; @mef_ifp_2024, p. 19, nota 1]."},
        trace="secteurs",
        etiquettes={"en": {"y": "PYG billion"}, "es": {"y": "Miles de millones de PYG"}},
    ),
    Figure(
        slug="pauvrete-total", volume="cadre", csv=CSV_PAUVRETE, prefixe="",
        titre={"en": "Total monetary poverty, Paraguay, 2022-2025 (% of population, by area)",
               "es": "Pobreza monetaria total, Paraguay, 2022-2025 (% de la población, por área)"},
        colonnes=[
            Colonne("pobreza.total", {"en": "Country (%)", "es": "Total país (%)"}, 1),
            Colonne("pobreza.total_urbana", {"en": "Urban (%)", "es": "Urbana (%)"}, 1),
            Colonne("pobreza.total_rural", {"en": "Rural (%)", "es": "Rural (%)"}, 1),
        ],
        source={"en": 'Instituto Nacional de Estadística (INE), *Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025*, Anexo 1, cuadro 1 [@ine_pobreza_monetaria_2025, pp. 23-24].',
                "es": 'Instituto Nacional de Estadística (INE), *Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025*, Anexo 1, cuadro 1 [@ine_pobreza_monetaria_2025, pp. 23-24].'},
        note={"en": 'household-survey family (INE, EPHC, annual); share of the population living in households whose income per person is below the total (which includes the extremely poor) line, on the weights revised in 2025. Excluding Boquerón and Alto Paraguay, indigenous communities and collective dwellings. Estimates rounded to one decimal, as published; the rates for years before 2022, on the earlier weighting or recalculated for 2008-2021 (@fig-pauvrete-longue), are not joined to this series.',
              "es": 'familia de las encuestas de hogares (INE, EPHC, anual); proporción de la población que vive en hogares cuyo ingreso per cápita es inferior a la línea de pobreza total (que incluye a los pobres extremos), con los factores de expansión revisados en 2025. Excluidos Boquerón y Alto Paraguay, las comunidades indígenas y las viviendas colectivas. Estimaciones redondeadas a un decimal, como se publican; las tasas de los años anteriores a 2022, con la ponderación anterior o recalculadas para 2008-2021 (@fig-pauvrete-longue), no se empalman con esta serie.'},
        trace="lignes",
        etiquettes={"en": {"pobreza.total": "Country", "pobreza.total_urbana": "Urban",
                           "pobreza.total_rural": "Rural", "y": "% of population"},
                    "es": {"pobreza.total": "Total país", "pobreza.total_urbana": "Urbana",
                           "pobreza.total_rural": "Rural", "y": "% de la población"}},
    ),
    Figure(
        slug="pauvrete-extreme", volume="cadre", csv=CSV_PAUVRETE, prefixe="",
        titre={"en": "Extreme monetary poverty, Paraguay, 2022-2025 (% of population, by area)",
               "es": "Pobreza monetaria extrema, Paraguay, 2022-2025 (% de la población, por área)"},
        colonnes=[
            Colonne("pobreza.extrema", {"en": "Country (%)", "es": "Total país (%)"}, 1),
            Colonne("pobreza.extrema_urbana", {"en": "Urban (%)", "es": "Urbana (%)"}, 1),
            Colonne("pobreza.extrema_rural", {"en": "Rural (%)", "es": "Rural (%)"}, 1),
        ],
        source={"en": 'Instituto Nacional de Estadística (INE), *Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025*, Anexo 1, cuadro 1 [@ine_pobreza_monetaria_2025, pp. 23-24].',
                "es": 'Instituto Nacional de Estadística (INE), *Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025*, Anexo 1, cuadro 1 [@ine_pobreza_monetaria_2025, pp. 23-24].'},
        note={"en": 'household-survey family (INE, EPHC, annual); share of the population living in households whose income per person is below the extreme line, on the weights revised in 2025. Excluding Boquerón and Alto Paraguay, indigenous communities and collective dwellings. Estimates rounded to one decimal, as published; the rates for years before 2022, on the earlier weighting or recalculated for 2008-2021 (@fig-pauvrete-longue), are not joined to this series.',
              "es": 'familia de las encuestas de hogares (INE, EPHC, anual); proporción de la población que vive en hogares cuyo ingreso per cápita es inferior a la línea de pobreza extrema, con los factores de expansión revisados en 2025. Excluidos Boquerón y Alto Paraguay, las comunidades indígenas y las viviendas colectivas. Estimaciones redondeadas a un decimal, como se publican; las tasas de los años anteriores a 2022, con la ponderación anterior o recalculadas para 2008-2021 (@fig-pauvrete-longue), no se empalman con esta serie.'},
        trace="lignes",
        etiquettes={"en": {"pobreza.extrema": "Country", "pobreza.extrema_urbana": "Urban",
                           "pobreza.extrema_rural": "Rural", "y": "% of population"},
                    "es": {"pobreza.extrema": "Total país", "pobreza.extrema_urbana": "Urbana",
                           "pobreza.extrema_rural": "Rural", "y": "% de la población"}},
    ),
    Figure(
        slug="pauvrete-longue", volume="cadre", csv=CSV_PAUVRETE_INE, prefixe="", autres_csv=(CSV_PAUVRETE,),
        titre={"en": "Total monetary poverty, Paraguay, 1997-2025: three INE series, not joined (% of population)",
               "es": "Pobreza monetaria total, Paraguay, 1997-2025: tres series del INE, no empalmadas (% de la población)"},
        colonnes=[
            Colonne("ine1997.pobres_pct_total", {"en": "Earlier weighting, 1997/98-2021 (%)", "es": "Ponderación anterior, 1997/98-2021 (%)"}, 1),
            Colonne("ine2008.pobres_pct_total", {"en": "2025 weighting, recalculation 2008-2021 (%)", "es": "Ponderación 2025, recálculo 2008-2021 (%)"}, 1),
            Colonne("pobreza.total", {"en": "2025 weighting, annual series 2022-2025 (%)", "es": "Ponderación 2025, serie anual 2022-2025 (%)"}, 1),
        ],
        donnees=[
            Colonne("ine1997.extremos_pct_total", {"en": "Extreme poverty, earlier weighting (%)", "es": "Pobreza extrema, ponderación anterior (%)"}, 1),
            Colonne("ine2008.extremos_pct_total", {"en": "Extreme poverty, recalculation 2008-2021 (%)", "es": "Pobreza extrema, recálculo 2008-2021 (%)"}, 1),
            Colonne("pobreza.extrema", {"en": "Extreme poverty, 2022-2025 (%)", "es": "Pobreza extrema, 2022-2025 (%)"}, 1),
            Colonne("ine2008.pobres_pct_urbana", {"en": "Total poverty, urban, recalculation (%)", "es": "Pobreza total, urbana, recálculo (%)"}, 1),
            Colonne("ine2008.pobres_pct_rural", {"en": "Total poverty, rural, recalculation (%)", "es": "Pobreza total, rural, recálculo (%)"}, 1),
            Colonne("ine1997.pobres_total", {"en": "Poor persons, earlier weighting", "es": "Personas pobres, ponderación anterior"}),
            Colonne("ine2008.pobres_total", {"en": "Poor persons, recalculation", "es": "Personas pobres, recálculo"}),
        ],
        source={"en": "Instituto Nacional de Estadística (INE), file “Principales indicadores de pobreza de la población por año de la encuesta, según área de residencia. Periodo 1997/98 - 2021” (2022) [@ine-pobreza-1997-2021-ponderacion-anterior]; files “Factor Revisión 2025_Incidencia relativa [and absoluta] de pobreza extrema, pobreza no extrema, pobre y no pobre_py_EPH 2008-2021” [@ine-pobreza-revision2025-2008-2021]; *Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025*, Anexo 1, cuadro 1 [@ine_pobreza_monetaria_2025, pp. 23-24].",
                "es": "Instituto Nacional de Estadística (INE), archivo «Principales indicadores de pobreza de la población por año de la encuesta, según área de residencia. Periodo 1997/98 - 2021» (2022) [@ine-pobreza-1997-2021-ponderacion-anterior]; archivos «Factor Revisión 2025_Incidencia relativa [y absoluta] de pobreza extrema, pobreza no extrema, pobre y no pobre_py_EPH 2008-2021» [@ine-pobreza-revision2025-2008-2021]; *Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025*, Anexo 1, cuadro 1 [@ine_pobreza_monetaria_2025, pp. 23-24]."},
        note={"en": "household-survey family (INE); same 2011/2012 lines throughout. Grey: the series published in 2022 on the earlier weighting (“Cuarto trimestre. Serie comparable”; EPH 1997/98-2016, EPHC 2017-2021); the 1997/98 and 2000/01 surveys are placed at 1997 and 2000. Blue: the 2008-2021 series recalculated by the INE on the weights adjusted to the 2025 revision; the file does not say whether the school lunch is valued by the 2025 method. Orange: the annual 2022-2025 series of the 2025 report. The lines are not joined. Income in 2020-2021 was collected without the specific income modules. Excluding Boquerón and Alto Paraguay, indigenous communities and collective dwellings. Values of the files rounded here to one decimal; extreme poverty, urban and rural rates and numbers of persons in the Data tab.",
              "es": "familia de las encuestas de hogares (INE); las mismas líneas de 2011/2012 en todo el periodo. Gris: la serie publicada en 2022 con la ponderación anterior («Cuarto trimestre. Serie comparable»; EPH 1997/98-2016, EPHC 2017-2021); las encuestas 1997/98 y 2000/01 se sitúan en 1997 y 2000. Azul: la serie 2008-2021 recalculada por el INE con los factores de ponderación ajustados a la revisión 2025; el archivo no indica si el almuerzo escolar se valora con el método de 2025. Naranja: la serie anual 2022-2025 del informe 2025. Las líneas no se empalman. En 2020-2021 los ingresos se relevaron sin los módulos específicos de ingresos. Excluidos Boquerón y Alto Paraguay, las comunidades indígenas y las viviendas colectivas. Valores de los archivos redondeados aquí a un decimal; pobreza extrema, tasas urbana y rural y número de personas en la pestaña de datos."},
        trace="lignes",
        etiquettes={"en": {"ine1997.pobres_pct_total": "Earlier weighting (published 2022)", "ine2008.pobres_pct_total": "2025 weighting, recalculated 2008-2021",
                           "pobreza.total": "2025 weighting, 2022-2025", "y": "% of population"},
                    "es": {"ine1997.pobres_pct_total": "Ponderación anterior (publicada en 2022)", "ine2008.pobres_pct_total": "Ponderación 2025, recálculo 2008-2021",
                           "pobreza.total": "Ponderación 2025, 2022-2025", "y": "% de la población"}},
    ),
    Figure(
        slug="pauvrete-lignes", volume="cadre", csv=CSV_PAUVRETE_INE, prefixe="",
        titre={"en": "Monthly poverty lines per person, urban and rural, Paraguay, 2022-2025 (guaraníes per person per month, current prices; INE, EPHC)",
               "es": "Líneas de pobreza mensuales por persona, urbanas y rurales, Paraguay, 2022-2025 (guaraníes por persona por mes, precios corrientes; INE, EPHC)"},
        colonnes=[
            Colonne("ine.lpe_urbana", {"en": "Urban, extreme (PYG per person per month)", "es": "Urbana, extrema (PYG por persona por mes)"}),
            Colonne("ine.lpt_urbana", {"en": "Urban, total (PYG per person per month)", "es": "Urbana, total (PYG por persona por mes)"}),
            Colonne("ine.lpe_rural", {"en": "Rural, extreme (PYG per person per month)", "es": "Rural, extrema (PYG por persona por mes)"}),
            Colonne("ine.lpt_rural", {"en": "Rural, total (PYG per person per month)", "es": "Rural, total (PYG por persona por mes)"}),
        ],
        source={"en": "Instituto Nacional de Estadística (INE), file “Pobreza_valores mensuales … EPHC_2022_2025” (“Cálculos en base al IPC del BCP y líneas de pobreza INE”); 2024 and 2025 also in Cuadro 1 of the 2025 report [@ine_pobreza_monetaria_2025, p. 6].",
                "es": "Instituto Nacional de Estadística (INE), archivo «Pobreza_valores mensuales … EPHC_2022_2025» («Cálculos en base al IPC del BCP y líneas de pobreza INE»); 2024 y 2025 también en el Cuadro 1 del informe 2025 [@ine_pobreza_monetaria_2025, p. 6]."},
        note={"en": "household-survey family (INE). Values of the INE file rounded to the guaraní; current guaraníes, updated each year by the consumer price index of the Banco Central del Paraguay, so that their rise reflects prices and not a change of basket. These are national lines in guaraníes; they are not comparable with the international lines expressed in US dollars at purchasing power parity, which are not used in this chapter.",
              "es": "familia de las encuestas de hogares (INE). Valores del archivo del INE redondeados al guaraní; guaraníes corrientes, actualizados cada año por el Índice de precios al consumidor del Banco Central del Paraguay, de modo que su aumento refleja los precios y no un cambio de canasta. Son líneas nacionales en guaraníes; no son comparables con las líneas internacionales expresadas en dólares estadounidenses a paridad de poder adquisitivo, que no se emplean en este capítulo."},
        trace="lignes",
        etiquettes={"en": {"ine.lpe_urbana": "Urban, extreme", "ine.lpt_urbana": "Urban, total",
                           "ine.lpe_rural": "Rural, extreme", "ine.lpt_rural": "Rural, total",
                           "y": "Guaraníes per person per month"},
                    "es": {"ine.lpe_urbana": "Urbana, extrema", "ine.lpt_urbana": "Urbana, total",
                           "ine.lpe_rural": "Rural, extrema", "ine.lpt_rural": "Rural, total",
                           "y": "Guaraníes por persona por mes"}},
    ),
    Figure(
        slug="pauvrete-aire", volume="cadre", csv=CSV_PAUVRETE_INE, prefixe="",
        titre={"en": "Poor persons by area, Paraguay, 2024-2025 (persons; INE, EPHC, weights revised in 2025)",
               "es": "Personas pobres por área, Paraguay, 2024-2025 (personas; INE, EPHC, factores de expansión revisados en 2025)"},
        colonnes=[
            Colonne("ine.pobres_urbana", {"en": "Poor, urban (persons)", "es": "Pobres, urbana (personas)"}),
            Colonne("ine.pobres_rural", {"en": "Poor, rural (persons)", "es": "Pobres, rural (personas)"}),
        ],
        donnees=[
            Colonne("ine.pobres_total", {"en": "Poor, country (persons)", "es": "Pobres, total país (personas)"}),
            Colonne("ine.extremos_urbana", {"en": "Extremely poor, urban (persons)", "es": "Pobres extremos, urbana (personas)"}),
            Colonne("ine.extremos_rural", {"en": "Extremely poor, rural (persons)", "es": "Pobres extremos, rural (personas)"}),
            Colonne("ine.extremos_total", {"en": "Extremely poor, country (persons)", "es": "Pobres extremos, total país (personas)"}),
            Colonne("ine.poblacion_urbana", {"en": "Population, urban (persons)", "es": "Población, urbana (personas)"}),
            Colonne("ine.poblacion_rural", {"en": "Population, rural (persons)", "es": "Población, rural (personas)"}),
            Colonne("ine.poblacion_total", {"en": "Population, country (persons)", "es": "Población, total país (personas)"}),
        ],
        source={"en": "Instituto Nacional de Estadística (INE), file “Pobreza_incidencia absoluta y relativa, según área_py_EPHC 2024_2025”; rates also in the 2025 report [@ine_pobreza_monetaria_2025].",
                "es": "Instituto Nacional de Estadística (INE), archivo «Pobreza_incidencia absoluta y relativa, según área_py_EPHC 2024_2025»; tasas también en el informe 2025 [@ine_pobreza_monetaria_2025]."},
        note={"en": "household-survey family (INE); estimated numbers of persons, as in the INE file. The poor include the extremely poor and the non-extremely poor. The country excludes the departments of Boquerón and Alto Paraguay, indigenous communities and collective dwellings. The rates for the same years are in @fig-pauvrete-total and @fig-pauvrete-extreme. Only the urban and rural poor are drawn; the other columns are in the Data tab.",
              "es": "familia de las encuestas de hogares (INE); número estimado de personas, como en el archivo del INE. Los pobres comprenden a los pobres extremos y a los pobres no extremos. El total del país excluye los departamentos de Boquerón y Alto Paraguay, las comunidades indígenas y las viviendas colectivas. Las tasas de los mismos años están en @fig-pauvrete-total y @fig-pauvrete-extreme. Solo se trazan los pobres urbanos y rurales; las demás columnas están en la pestaña de datos."},
        trace="barres-groupees",
        etiquettes={"en": {"ine.pobres_urbana": "Urban", "ine.pobres_rural": "Rural", "y": "Poor persons"},
                    "es": {"ine.pobres_urbana": "Urbana", "ine.pobres_rural": "Rural", "y": "Personas pobres"}},
    ),
    Figure(
        slug='iva-recaudacion-ifp', volume="fiscalite", csv=CSV_MACRO, prefixe="",
        titre={"en": 'IVA collected and its share of the taxes collected by the tax administration, Paraguay, 2022-2025 (PYG billion, current and 2025 prices, and %)',
               "es": 'Recaudación del IVA y su participación en los impuestos recaudados por la administración tributaria, Paraguay, 2022-2025 (PYG mil millones, corrientes y a precios de 2025, y %)'},
        colonnes=[Colonne('ifp.iva_part', {"en": 'Share of the IVA (%)', "es": 'Participación del IVA (%)'}, 1)],
        donnees=[Colonne('ifp.iva', {"en": 'IVA (PYG billion, current)', "es": 'IVA (PYG mil millones, corrientes)'}, 0),
                 Colonne('ifp.iva@2025', {"en": 'IVA (PYG billion, 2025 prices)', "es": 'IVA (PYG mil millones, precios de 2025)'}, 0),
                 Colonne('ifp.impuestos_total', {"en": 'Total taxes collected (PYG billion, current)', "es": 'Total de impuestos recaudados (PYG mil millones, corrientes)'}, 0)],
        derivees=(('ifp.iva_part', part('ifp.iva', 'ifp.impuestos_total')), ('ifp.iva@2025', aux_prix('ifp.iva', 2025))),
        source={"en": 'Ministerio de Economía y Finanzas, *Informe de las Finanzas Públicas*, table “Ingresos tributarios directos e indirectos conforme a clasificación de la DNIT” (Tabla 2): 2022-2023 [@mef_ifp_2024, p. 22]; 2024-2025 [@mef_ifp_2025, p. 26].',
                "es": 'Ministerio de Economía y Finanzas, *Informe de las Finanzas Públicas*, cuadro «Ingresos tributarios directos e indirectos conforme a clasificación de la DNIT» (Tabla 2): 2022-2023 [@mef_ifp_2024, p. 22]; 2024-2025 [@mef_ifp_2025, p. 26].'},
        note={"en": "budgetary family. Scope: taxes collected by the tax administration (DNIT) for the central administration, as recorded from taxpayers' sworn returns; the total includes taxes on foreign trade, the selective consumption tax (ISC), fines and surcharges. The share is the ratio of the two published amounts. PYG billion: thousand million guaraníes. Amounts in current guaraníes, and in guaraníes of 2025 deflated by the annual consumer price index of the central bank [@bcp-anexo-estadistico-2026-12-16, cuadro 11]; the amounts at 2025 prices are computed here, not observed. The cash-basis figures of the same report (*Administración Central*, Tabla 1) differ slightly and are not combined with these. No change of definition occurs over the period. The two editions join without revision: the growth rates for 2024 published in the 2025 report (total +20.6 %, IVA +14.8 %) match the 2023 amounts of the 2024 report [@mef_ifp_2025, p. 26].",
              "es": 'familia presupuestaria. Ámbito: impuestos recaudados por la administración tributaria (DNIT) para la administración central, según se registran a partir de las declaraciones juradas de los contribuyentes; el total incluye los impuestos al comercio exterior, el impuesto selectivo al consumo (ISC), las multas y los recargos. La participación es la razón entre los dos montos publicados. PYG mil millones: mil millones de guaraníes. Montos en guaraníes corrientes, y en guaraníes de 2025 deflactados por el índice de precios al consumidor anual del banco central [@bcp-anexo-estadistico-2026-12-16, cuadro 11]; los montos a precios de 2025 se calculan aquí, no se observan. Las cifras en base caja del mismo informe (*Administración Central*, Tabla 1) difieren ligeramente y no se combinan con estas. No se produce ningún cambio de definición durante el período. Las dos ediciones empalman sin revisión: las tasas de crecimiento de 2024 publicadas en el informe de 2025 (total +20,6 %, IVA +14,8 %) coinciden con los montos de 2023 del informe de 2024 [@mef_ifp_2025, p. 26].'},
        trace="lignes",
        etiquettes={"en": {'ifp.iva_part': 'Share of the IVA (%)', "y": '% of taxes collected'},
                    "es": {'ifp.iva_part': 'Participación del IVA (%)', "y": '% de los impuestos recaudados'}},
    ),
    Figure(
        slug='iva-recaudacion-ac', volume="fiscalite", csv=CSV_MACRO, prefixe="",
        titre={"en": 'IVA in the tax revenue of the central administration, Paraguay, 2017-2023 (PYG billion, current and 2025 prices, and %)',
               "es": 'El IVA en los ingresos tributarios de la administración central, Paraguay, 2017-2023 (PYG mil millones, corrientes y a precios de 2025, y %)'},
        colonnes=[Colonne('ifp_ac.iva_part', {"en": 'Share of the IVA (%)', "es": 'Participación del IVA (%)'}, 1)],
        donnees=[Colonne('ifp_ac.iva', {"en": 'IVA (PYG billion, current)', "es": 'IVA (PYG mil millones, corrientes)'}, 0),
                 Colonne('ifp_ac.iva@2025', {"en": 'IVA (PYG billion, 2025 prices)', "es": 'IVA (PYG mil millones, precios de 2025)'}, 0),
                 Colonne('ifp_ac.ingresos_tributarios', {"en": 'Tax revenue of the central administration (PYG billion, current)', "es": 'Ingresos tributarios de la administración central (PYG mil millones, corrientes)'}, 0)],
        derivees=(('ifp_ac.iva_part', part('ifp_ac.iva', 'ifp_ac.ingresos_tributarios')), ('ifp_ac.iva@2025', aux_prix('ifp_ac.iva', 2025))),
        source={"en": 'Ministerio de Hacienda (editions accompanying the 2020 to 2023 draft budgets) and Ministerio de Economía y Finanzas (2024 report), *Informe de las Finanzas Públicas*, table “Ingresos fiscales” (Cuadro N° 1.2.1), lines “Ingresos Tributarios” and “Impuesto sobre el valor agregado”: 2017 [@mef_ifp_pgn2020, p. 11]; 2018 [@mef_ifp_pgn2021, p. 13]; 2019 [@mef_ifp_pgn2022, p. 13]; 2020-2021 [@mef_ifp_pgn2023, p. 12]; 2022-2023, table “Ingresos totales de la Administración Central” (Tabla 1) [@mef_ifp_2024, p. 20].',
                "es": 'Ministerio de Hacienda (ediciones que acompañan los proyectos de presupuesto 2020 a 2023) y Ministerio de Economía y Finanzas (informe 2024), *Informe de las Finanzas Públicas*, cuadro «Ingresos fiscales» (Cuadro N° 1.2.1), líneas «Ingresos Tributarios» e «Impuesto sobre el valor agregado»: 2017 [@mef_ifp_pgn2020, p. 11]; 2018 [@mef_ifp_pgn2021, p. 13]; 2019 [@mef_ifp_pgn2022, p. 13]; 2020-2021 [@mef_ifp_pgn2023, p. 12]; 2022-2023, cuadro «Ingresos totales de la Administración Central» (Tabla 1) [@mef_ifp_2024, p. 20].'},
        note={"en": "budgetary family; cash basis, central administration. Each year is taken from the most recent edition that publishes it; pages are those of the PDF files. The 2018 amount was revised from 11,827 (draft budget 2020 edition) to 11,812 (draft budget 2021 edition) [@mef_ifp_pgn2020, p. 11; @mef_ifp_pgn2021, p. 13]. The share is the ratio of the two published amounts. Amounts in current guaraníes, and in guaraníes of 2025 deflated by the annual consumer price index of the central bank [@bcp-anexo-estadistico-2026-12-16, cuadro 11]; the amounts at 2025 prices are computed here, not observed. This series and that of @fig-iva-recaudacion-ifp do not join: for 2022 and 2023, the same reports give PYG 15,151 and 16,963 billion here, against 15,178 and 17,077 billion in the tax administration's classification [@mef_ifp_2024, pp. 20, 22]. The edition from which each year is taken is given in the source line.",
              "es": 'familia presupuestaria; base caja, administración central. Cada año se toma de la edición más reciente que lo publica; las páginas son las de los archivos PDF. El monto de 2018 fue revisado de 11.827 (edición del proyecto de presupuesto 2020) a 11.812 (edición del proyecto de presupuesto 2021) [@mef_ifp_pgn2020, p. 11; @mef_ifp_pgn2021, p. 13]. La participación es la razón entre los dos montos publicados. Montos en guaraníes corrientes, y en guaraníes de 2025 deflactados por el índice de precios al consumidor anual del banco central [@bcp-anexo-estadistico-2026-12-16, cuadro 11]; los montos a precios de 2025 se calculan aquí, no se observan. Esta serie y la del @fig-iva-recaudacion-ifp no empalman: para 2022 y 2023, los mismos informes dan aquí PYG 15.151 y 16.963 mil millones, frente a 15.178 y 17.077 mil millones en la clasificación de la administración tributaria [@mef_ifp_2024, pp. 20, 22]. La edición de la que procede cada año se indica en la línea de la fuente.'},
        trace="lignes",
        etiquettes={"en": {'ifp_ac.iva_part': 'Share of the IVA (%)', "y": '% of tax revenue'},
                    "es": {'ifp_ac.iva_part': 'Participación del IVA (%)', "y": '% de los ingresos tributarios'}},
    ),
    Figure(
        slug='irp-recaudacion-ifp', volume="fiscalite", csv=CSV_MACRO, prefixe="",
        titre={"en": 'IRP collected and its share of the taxes collected by the tax administration, Paraguay, 2022-2025 (PYG billion, current and 2025 prices, and %)',
               "es": 'Recaudación del IRP y su participación en los impuestos recaudados por la administración tributaria, Paraguay, 2022-2025 (PYG mil millones, corrientes y a precios de 2025, y %)'},
        colonnes=[Colonne('ifp.irp_part', {"en": 'Share of the IRP (%)', "es": 'Participación del IRP (%)'}, 1)],
        donnees=[Colonne('ifp.irp', {"en": 'IRP (PYG billion, current)', "es": 'IRP (PYG mil millones, corrientes)'}, 0),
                 Colonne('ifp.irp@2025', {"en": 'IRP (PYG billion, 2025 prices)', "es": 'IRP (PYG mil millones, precios de 2025)'}, 0),
                 Colonne('ifp.impuestos_total', {"en": 'Total taxes collected (PYG billion, current)', "es": 'Total de impuestos recaudados (PYG mil millones, corrientes)'}, 0)],
        derivees=(('ifp.irp_part', part('ifp.irp', 'ifp.impuestos_total')), ('ifp.irp@2025', aux_prix('ifp.irp', 2025))),
        source={"en": 'Ministerio de Economía y Finanzas, *Informe de las Finanzas Públicas*, table “Ingresos tributarios directos e indirectos conforme a clasificación de la DNIT” (Tabla 2), line “Impuesto a la renta personal”: 2022-2023 [@mef_ifp_2024, p. 22]; 2024-2025 [@mef_ifp_2025, p. 26].',
                "es": 'Ministerio de Economía y Finanzas, *Informe de las Finanzas Públicas*, cuadro «Ingresos tributarios directos e indirectos conforme a clasificación de la DNIT» (Tabla 2), línea «Impuesto a la renta personal»: 2022-2023 [@mef_ifp_2024, p. 22]; 2024-2025 [@mef_ifp_2025, p. 26].'},
        note={"en": 'budgetary family. Scope: as for the IVA (@fig-iva-recaudacion-ifp). The table gives a single line for the IRP and does not separate income from personal services from income and gains from capital; dividends taxed under the IDU are on a separate line. The share is the ratio of the two published amounts. Amounts in current guaraníes, and in guaraníes of 2025 deflated by the annual consumer price index of the central bank [@bcp-anexo-estadistico-2026-12-16, cuadro 11]; the amounts at 2025 prices are computed here, not observed.',
              "es": 'familia presupuestaria. Ámbito: el mismo que para el IVA (@fig-iva-recaudacion-ifp). El cuadro da una sola línea para el IRP y no separa las rentas de servicios personales de las rentas y ganancias del capital; los dividendos gravados por el IDU figuran en una línea aparte. La participación es la razón entre los dos montos publicados. Montos en guaraníes corrientes, y en guaraníes de 2025 deflactados por el índice de precios al consumidor anual del banco central [@bcp-anexo-estadistico-2026-12-16, cuadro 11]; los montos a precios de 2025 se calculan aquí, no se observan.'},
        trace="lignes",
        etiquettes={"en": {'ifp.irp_part': 'Share of the IRP (%)', "y": '% of taxes collected'},
                    "es": {'ifp.irp_part': 'Participación del IRP (%)', "y": '% de los impuestos recaudados'}},
    ),
    Figure(
        slug='isc-recaudacion-ifp', volume="fiscalite", csv=CSV_MACRO, prefixe="",
        titre={"en": 'ISC collected, on fuels and on other goods, and its share of the taxes collected by the tax administration, Paraguay, 2022-2025 (PYG billion, current and 2025 prices, and %)',
               "es": 'Recaudación del ISC, sobre combustibles y sobre otros bienes, y su participación en los impuestos recaudados por la administración tributaria, Paraguay, 2022-2025 (PYG mil millones, corrientes y a precios de 2025, y %)'},
        colonnes=[Colonne('ifp.isc_part', {"en": 'Share of the ISC (%)', "es": 'Participación del ISC (%)'}, 1)],
        donnees=[Colonne('ifp.isc', {"en": 'ISC (PYG billion, current)', "es": 'ISC (PYG mil millones, corrientes)'}, 0),
                 Colonne('ifp.isc_combustibles', {"en": 'of which fuels (PYG billion, current)', "es": 'del cual combustibles (PYG mil millones, corrientes)'}, 0),
                 Colonne('ifp.isc_otros', {"en": 'of which other goods (PYG billion, current)', "es": 'del cual otros bienes (PYG mil millones, corrientes)'}, 0),
                 Colonne('ifp.isc@2025', {"en": 'ISC (PYG billion, 2025 prices)', "es": 'ISC (PYG mil millones, precios de 2025)'}, 0),
                 Colonne('ifp.impuestos_total', {"en": 'Total taxes collected (PYG billion, current)', "es": 'Total de impuestos recaudados (PYG mil millones, corrientes)'}, 0)],
        derivees=(('ifp.isc_part', part('ifp.isc', 'ifp.impuestos_total')), ('ifp.isc@2025', aux_prix('ifp.isc', 2025))),
        source={"en": 'Ministerio de Economía y Finanzas, *Informe de las Finanzas Públicas*, table “Ingresos tributarios directos e indirectos conforme a clasificación de la DNIT” (Tabla 2), lines “Impuesto selectivo al consumo”, “ISC a los combustibles” and “ISC otros”: 2022-2023 [@mef_ifp_2024, p. 22]; 2024-2025 [@mef_ifp_2025, p. 26].',
                "es": 'Ministerio de Economía y Finanzas, *Informe de las Finanzas Públicas*, cuadro «Ingresos tributarios directos e indirectos conforme a clasificación de la DNIT» (Tabla 2), líneas «Impuesto selectivo al consumo», «ISC a los combustibles» e «ISC otros»: 2022-2023 [@mef_ifp_2024, p. 22]; 2024-2025 [@mef_ifp_2025, p. 26].'},
        note={"en": 'budgetary family. Scope: as for the IVA (@fig-iva-recaudacion-ifp). The table splits the ISC into fuels and all other goods (tobacco, beverages and the rest) and does not give the other goods one by one; for 2022 the two parts add up to 2,801 against 2,800 published (rounding in the source). The share is the ratio of the two published amounts. Amounts in current guaraníes, and in guaraníes of 2025 deflated by the annual consumer price index of the central bank [@bcp-anexo-estadistico-2026-12-16, cuadro 11]; the amounts at 2025 prices are computed here, not observed.',
              "es": 'familia presupuestaria. Ámbito: el mismo que para el IVA (@fig-iva-recaudacion-ifp). El cuadro divide el ISC entre combustibles y todos los demás bienes (tabaco, bebidas y el resto) y no da los demás bienes uno por uno; para 2022 las dos partes suman 2.801 frente a 2.800 publicados (redondeo de la fuente). La participación es la razón entre los dos montos publicados. Montos en guaraníes corrientes, y en guaraníes de 2025 deflactados por el índice de precios al consumidor anual del banco central [@bcp-anexo-estadistico-2026-12-16, cuadro 11]; los montos a precios de 2025 se calculan aquí, no se observan.'},
        trace="lignes",
        etiquettes={"en": {'ifp.isc_part': 'Share of the ISC (%)', "y": '% of taxes collected'},
                    "es": {'ifp.isc_part': 'Participación del ISC (%)', "y": '% de los impuestos recaudados'}},
    ),
    Figure(
        slug='isc-recaudacion-ac', volume="fiscalite", csv=CSV_MACRO, prefixe="",
        titre={"en": 'Selective taxes in the tax revenue of the central administration, Paraguay, 2017-2023 (PYG billion, current and 2025 prices, and %)',
               "es": 'Los impuestos selectivos en los ingresos tributarios de la administración central, Paraguay, 2017-2023 (PYG mil millones, corrientes y a precios de 2025, y %)'},
        colonnes=[Colonne('ifp_ac.isc_part', {"en": 'Share of selective taxes (%)', "es": 'Participación de los impuestos selectivos (%)'}, 1)],
        donnees=[Colonne('ifp_ac.isc', {"en": 'Selective taxes (PYG billion, current)', "es": 'Impuestos selectivos (PYG mil millones, corrientes)'}, 0),
                 Colonne('ifp_ac.isc@2025', {"en": 'Selective taxes (PYG billion, 2025 prices)', "es": 'Impuestos selectivos (PYG mil millones, precios de 2025)'}, 0),
                 Colonne('ifp_ac.ingresos_tributarios', {"en": 'Tax revenue of the central administration (PYG billion, current)', "es": 'Ingresos tributarios de la administración central (PYG mil millones, corrientes)'}, 0)],
        derivees=(('ifp_ac.isc_part', part('ifp_ac.isc', 'ifp_ac.ingresos_tributarios')), ('ifp_ac.isc@2025', aux_prix('ifp_ac.isc', 2025))),
        source={"en": 'Ministerio de Hacienda (editions accompanying the 2020 to 2023 draft budgets) and Ministerio de Economía y Finanzas (2024 report), *Informe de las Finanzas Públicas*, table “Ingresos fiscales” (Cuadro N° 1.2.1), lines “Ingresos Tributarios” and “Impuestos selectivos”: 2017 [@mef_ifp_pgn2020, p. 11]; 2018 [@mef_ifp_pgn2021, p. 13]; 2019 [@mef_ifp_pgn2022, p. 13]; 2020-2021 [@mef_ifp_pgn2023, p. 12]; 2022-2023, table “Ingresos totales de la Administración Central” (Tabla 1) [@mef_ifp_2024, p. 20].',
                "es": 'Ministerio de Hacienda (ediciones que acompañan los proyectos de presupuesto 2020 a 2023) y Ministerio de Economía y Finanzas (informe 2024), *Informe de las Finanzas Públicas*, cuadro «Ingresos fiscales» (Cuadro N° 1.2.1), líneas «Ingresos Tributarios» e «Impuestos selectivos»: 2017 [@mef_ifp_pgn2020, p. 11]; 2018 [@mef_ifp_pgn2021, p. 13]; 2019 [@mef_ifp_pgn2022, p. 13]; 2020-2021 [@mef_ifp_pgn2023, p. 12]; 2022-2023, cuadro «Ingresos totales de la Administración Central» (Tabla 1) [@mef_ifp_2024, p. 20].'},
        note={"en": "budgetary family; cash basis, central administration. Each year is taken from the most recent edition that publishes it; pages are those of the PDF files. The 2018 amount was revised from 3,179 (draft budget 2020 edition) to 3,194 (draft budget 2021 edition) [@mef_ifp_pgn2020, p. 11; @mef_ifp_pgn2021, p. 13]. The share is the ratio of the two published amounts. Amounts in current guaraníes, and in guaraníes of 2025 deflated by the annual consumer price index of the central bank [@bcp-anexo-estadistico-2026-12-16, cuadro 11]; the amounts at 2025 prices are computed here, not observed. This series and that of @fig-isc-recaudacion-ifp do not join: for 2022 and 2023, the same reports give PYG 2,736 and 3,139 billion here, against 2,800 and 3,078 billion in the tax administration's classification [@mef_ifp_2024, pp. 20, 22].",
              "es": 'familia presupuestaria; base caja, administración central. Cada año se toma de la edición más reciente que lo publica; las páginas son las de los archivos PDF. El monto de 2018 fue revisado de 3.179 (edición del proyecto de presupuesto 2020) a 3.194 (edición del proyecto de presupuesto 2021) [@mef_ifp_pgn2020, p. 11; @mef_ifp_pgn2021, p. 13]. La participación es la razón entre los dos montos publicados. Montos en guaraníes corrientes, y en guaraníes de 2025 deflactados por el índice de precios al consumidor anual del banco central [@bcp-anexo-estadistico-2026-12-16, cuadro 11]; los montos a precios de 2025 se calculan aquí, no se observan. Esta serie y la del @fig-isc-recaudacion-ifp no empalman: para 2022 y 2023, los mismos informes dan aquí PYG 2.736 y 3.139 mil millones, frente a 2.800 y 3.078 mil millones en la clasificación de la administración tributaria [@mef_ifp_2024, pp. 20, 22].'},
        trace="lignes",
        etiquettes={"en": {'ifp_ac.isc_part': 'Share of selective taxes (%)', "y": '% of tax revenue'},
                    "es": {'ifp_ac.isc_part': 'Participación de los impuestos selectivos (%)', "y": '% de los ingresos tributarios'}},
    ),
    Figure(
        slug="sml-nominal", volume="marche_travail", csv=CSV_SML, prefixe="",
        titre={"en": 'Legal minimum wage for "actividades diversas no especificadas", monthly, '
                     'December 2016 - July 2026 (guaraníes, current prices)',
               "es": 'Salario mínimo legal para «actividades diversas no especificadas», mensual, '
                     'diciembre de 2016 - julio de 2026 (guaraníes, precios corrientes)'},
        colonnes=[
            Colonne("sml.mensual", {"en": "Monthly (guaraníes)", "es": "Mensual (guaraníes)"}),
            Colonne("sml.jornal", {"en": "Daily, jornal (guaraníes)", "es": "Diario, jornal (guaraníes)"}),
        ],
        source={"en": "decree of 2016 [@decreto6414_2016, art. 1]; MTESS record of the minimum wage for 2017-2022 "
                      "[@mtess_sml_historial_oficio]; decrees for 2023, 2025 and 2026 [@decreto9584_2023, art. 2; @decreto4122_2025, art. 2; "
                      "@decreto6225_2026, art. 2]; for 2024, resolution of the MTESS regulating the decree "
                      "[@mtess-res-507-2024, art. 1].",
                "es": "decreto de 2016 [@decreto6414_2016, art. 1]; registro del MTESS del salario mínimo para 2017-2022 "
                      "[@mtess_sml_historial_oficio]; decretos para 2023, 2025 y 2026 [@decreto9584_2023, art. 2; @decreto4122_2025, art. 2; "
                      "@decreto6225_2026, art. 2]; para 2024, resolución del MTESS que reglamenta el decreto "
                      "[@mtess-res-507-2024, art. 1]."},
        note={"en": "family of texts and administrative records; amounts in current guaraníes, by year of "
                    "the date of effect (1 December in 2016, 1 July from 2017). Each amount applies until the "
                    "next adjustment; there was none in 2020. The amount of July 2024 is read in the "
                    "resolution of the MTESS that regulates the decree, the decree itself not being "
                    "identified in the Official Gazette. Amounts before 2016 are not shown.",
              "es": "familia de los textos y registros administrativos; montos en guaraníes corrientes, por "
                    "año de la fecha de vigencia (1 de diciembre en 2016, 1 de julio desde 2017). Cada monto rige "
                    "hasta el reajuste siguiente; no lo hubo en 2020. El monto de julio de 2024 se lee en la "
                    "resolución del MTESS que reglamenta el decreto, ya que el decreto mismo no está "
                    "identificado en la Gaceta Oficial. No se muestran los montos anteriores "
                    "a 2016."},
        trace="paliers",
        etiquettes={"en": {"y": "Guaraníes per month"}, "es": {"y": "Guaraníes por mes"}},
    ),
    Figure(
        slug="sml-reel", volume="marche_travail", csv=CSV_MACRO, prefixe="",
        titre={"en": "Real legal minimum wage, annual average, 1980-2025 (index, 1980 = 100, BCP)",
               "es": "Salario mínimo legal real, promedio anual, 1980-2025 (índice, 1980 = 100, BCP)"},
        colonnes=[Colonne("bcp.sml_indice_reel", {"en": "Real minimum wage (1980 = 100)",
                                                  "es": "Salario mínimo real (1980 = 100)"}, 1)],
        source={"en": "Banco Central del Paraguay, *Anexo Estadístico del Informe Económico*, 16 December 2026, table (cuadro) 11, «Evolución del salario mínimo legal» [@bcp-anexo-estadistico-2026-12-16].",
                "es": "Banco Central del Paraguay, *Anexo Estadístico del Informe Económico*, 16 de diciembre de 2026, cuadro 11, «Evolución del salario mínimo legal» [@bcp-anexo-estadistico-2026-12-16]."},
        note={"en": "index computed and published by the BCP, not by this guide: annual average of the monthly minimum wage in force, month by month, divided by the consumer price index of the year given in the same table (base 1980 = 100). An adjustment in July weighs for half of its year. The year 2026 (January to November in the source) is not shown.",
              "es": "índice calculado y publicado por el BCP, no por esta guía: promedio anual del salario mínimo mensual vigente, mes a mes, dividido por el índice de precios al consumidor del año que da el mismo cuadro (base 1980 = 100). Un reajuste de julio pesa la mitad de su año. No se muestra el año 2026 (enero a noviembre en la fuente)."},
        trace="lignes",
        etiquettes={"en": {"bcp.sml_indice_reel": "Real minimum wage", "y": "Index, 1980 = 100"},
                    "es": {"bcp.sml_indice_reel": "Salario mínimo real", "y": "Índice, 1980 = 100"}},
    ),
    Figure(
        slug="macro-pib", volume="cadre", csv=CSV_MACRO, prefixe="",
        titre={"en": "Nominal GDP, Paraguay, 2003-2025 (PYG billion, current prices, BCP base year 2014)",
               "es": "PIB nominal, Paraguay, 2003-2025 (miles de millones de PYG, precios corrientes, año base 2014 del BCP)"},
        colonnes=[Colonne("pib.nominal", {"en": "Nominal GDP (PYG billion)", "es": "PIB nominal (miles de millones de PYG)"})],
        source={"en": "Banco Central del Paraguay, *Anexo Estadístico del Informe Económico*, 16 December 2026, table (cuadro) 2 [@bcp-anexo-estadistico-2026-12-16].",
                "es": "Banco Central del Paraguay, *Anexo Estadístico del Informe Económico*, 16 de diciembre de 2026, cuadro 2 [@bcp-anexo-estadistico-2026-12-16]."},
        note={"en": "national-accounts family (BCP); current prices, base year 2014, values as published by the source without backcasting by this guide; 2023-2025 preliminary; the 2025 value predates the annual accounts of November 2026 (@sec-macro-pib). PYG billion: thousand million guaraníes.",
              "es": "familia de las cuentas nacionales (BCP); precios corrientes, año base 2014, valores tal como los publica la fuente, sin retropolación por esta guía; 2023-2025 preliminares; el valor de 2025 es anterior a las cuentas anuales de noviembre de 2026 (@sec-macro-pib)."},
        trace="lignes",
        etiquettes={"en": {"pib.nominal": "Nominal GDP", "y": "PYG billion"},
                    "es": {"pib.nominal": "PIB nominal", "y": "Miles de millones de PYG"}},
    ),
    Figure(
        slug="macro-presion", volume="cadre", csv=CSV_MACRO, prefixe="",
        titre={"en": "Tax revenue of the central administration, Paraguay, 2003-2025 (% of GDP, MEFP 2001 basis, GDP base year 2014)",
               "es": "Ingresos tributarios de la Administración Central, Paraguay, 2003-2025 (% del PIB, base MEFP 2001, PIB año base 2014)"},
        colonnes=[Colonne("mefp.ingresos_tributarios_pib", {"en": "Tax revenue (% of GDP)", "es": "Ingresos tributarios (% del PIB)"}, 1)],
        source={'en': 'Ministerio de Economía y Finanzas, *MEFP 2001 Administración Central 2003-2025, serie anual*, sheet “% PIB” [@mef-mefp2001-administracion-central-2003-2025].', 'es': 'Ministerio de Economía y Finanzas, *MEFP 2001 Administración Central 2003-2025, serie anual*, hoja «% PIB» [@mef-mefp2001-administracion-central-2003-2025].'},
        note={"en": "budgetary family (numerator: accounting revenue of the central administration, SICO); denominator: nominal GDP of the BCP, base year 2014, as relayed by the MEF, without backcasting (@sec-macro-pib). Ratios as published by the MEF, rounded to one decimal.",
              "es": "familia presupuestaria (numerador: ingresos contables de la Administración Central, SICO); denominador: PIB nominal del BCP, año base 2014, según el MEF, sin retropolación (@sec-macro-pib). Cocientes tal como los publica el MEF, redondeados a un decimal."},
        trace="lignes",
        etiquettes={"en": {"mefp.ingresos_tributarios_pib": "Tax revenue", "y": "% of GDP"},
                    "es": {"mefp.ingresos_tributarios_pib": "Ingresos tributarios", "y": "% del PIB"}},
    ),
    Figure(
        slug="macro-presion-dnit", volume="cadre", csv=CSV_MACRO, prefixe="",
        titre={"en": "Tax burden measured by the tax administration, Paraguay, 2009-2020 (% of GDP; SET and DNA collection; preliminary GDP, base year 2014)",
               "es": "Presión tributaria medida por la administración tributaria, Paraguay, 2009-2020 (% del PIB; recaudación de la SET y la DNA; PIB preliminar, año base 2014)"},
        colonnes=[Colonne("dnit.presion", {"en": "Tax burden (% of GDP)", "es": "Presión tributaria (% del PIB)"}, 1)],
        donnees=[Colonne("dnit.recaudacion", {"en": "Tax revenue, SET and DNA (PYG million)",
                                              "es": "Ingresos tributarios, SET y DNA (millones de PYG)"}),
                 Colonne("dnit.pib", {"en": "GDP, base 2014, preliminary (PYG million)",
                                      "es": "PIB, base 2014, preliminar (millones de PYG)"})],
        source={"en": "Dirección Nacional de Ingresos Tributarios, Asesoría Económica, *Presión tributaria 2009-2020* [@dnit-presion-tributaria-2009-2020].",
                "es": "Dirección Nacional de Ingresos Tributarios, Asesoría Económica, *Presión tributaria 2009-2020* [@dnit-presion-tributaria-2009-2020]."},
        note={"en": "budgetary family (numerator: collection of the tax administration and of customs); denominator: GDP of the BCP, base year 2014, as known on 22 January 2021 (preliminary), which differs from the revised GDP of @sec-macro-pib. Amounts in current guaraníes and ratios as published; the source calls its figures “cifras preliminares sujetas a revisión”. This series does not join that of @fig-macro-presion: its numerator covers customs and its GDP is an earlier vintage.",
              "es": "familia presupuestaria (numerador: recaudación de la administración tributaria y de aduanas); denominador: PIB del BCP, año base 2014, al 22 de enero de 2021 (preliminar), que difiere del PIB revisado de @sec-macro-pib. Montos en guaraníes corrientes y cocientes tal como se publican; la fuente los califica de «cifras preliminares sujetas a revisión». Esta serie no se empalma con la de @fig-macro-presion: su numerador incluye las aduanas y su PIB es de una versión anterior."},
        trace="lignes",
        etiquettes={"en": {"dnit.presion": "Tax burden (SET and DNA)", "y": "% of GDP"},
                    "es": {"dnit.presion": "Presión tributaria (SET y DNA)", "y": "% del PIB"}},
    ),
    Figure(
        slug="macro-iva", volume="cadre", csv=CSV_MACRO, prefixe="",
        titre={"en": "IVA revenue of the central administration, Paraguay, 2003-2025 (% of GDP, MEFP 2001 basis, GDP base year 2014)",
               "es": "Recaudación del IVA de la Administración Central, Paraguay, 2003-2025 (% del PIB, base MEFP 2001, PIB año base 2014)"},
        colonnes=[Colonne("mefp.iva_pib", {"en": "IVA, MEFP 2001 (% of GDP)", "es": "IVA, MEFP 2001 (% del PIB)"}, 2)],
        donnees=[Colonne("mefp.iva", {"en": "IVA, MEFP 2001 (PYG billion)", "es": "IVA, MEFP 2001 (miles de millones de PYG)"}),
                 Colonne("ifp.iva", {"en": "IVA, DNIT classification (PYG billion)",
                                     "es": "IVA, clasificación de la DNIT (miles de millones de PYG)"}),
                 Colonne("ifp.iva_pib", {"en": "IVA, DNIT classification (% of GDP)",
                                         "es": "IVA, clasificación de la DNIT (% del PIB)"}, 1)],
        source={"en": "Ministerio de Economía y Finanzas, *MEFP 2001 Administración Central 2003-2025, serie anual*, line “Impuestos sobre el valor agregado”, sheets “Serie” and “% PIB” [@mef-mefp2001-administracion-central-2003-2025]; DNIT classification: *Informe de las Finanzas Públicas*, Tabla 2, 2022-2023 [@mef_ifp_2024, p. 22] and 2024-2025 [@mef_ifp_2025, p. 26].",
                "es": "Ministerio de Economía y Finanzas, *MEFP 2001 Administración Central 2003-2025, serie anual*, línea «Impuestos sobre el valor agregado», hojas «Serie» y «% PIB» [@mef-mefp2001-administracion-central-2003-2025]; clasificación de la DNIT: *Informe de las Finanzas Públicas*, Tabla 2, 2022-2023 [@mef_ifp_2024, p. 22] y 2024-2025 [@mef_ifp_2025, p. 26]."},
        note={"en": "budgetary family (accounting revenue of the central administration, SICO); denominator: nominal GDP of the BCP, base year 2014, without backcasting (@sec-macro-pib). Ratios as published by the MEF, rounded to two decimals. The two DNIT columns, in the Data tab only, come from the revenue recorded by the DNIT from sworn returns, which the MEF says “difieren levemente” from the accounting revenue [@mef_ifp_2025, p. 26]; they are not drawn and not joined to the MEFP 2001 series. Amounts in current guaraníes (PYG billion: thousand million guaraníes).",
              "es": "familia presupuestaria (ingresos contables de la Administración Central, SICO); denominador: PIB nominal del BCP, año base 2014, sin retropolación (@sec-macro-pib). Cocientes tal como los publica el MEF, redondeados a dos decimales. Las dos columnas de la DNIT, solo en la pestaña de datos, proceden de la recaudación registrada por la DNIT a partir de las declaraciones juradas, que según el MEF «difieren levemente» de los ingresos contables [@mef_ifp_2025, p. 26]; no se trazan ni se empalman con la serie MEFP 2001. Montos en guaraníes corrientes."},
        trace="lignes",
        etiquettes={"en": {"mefp.iva_pib": "IVA", "y": "% of GDP"},
                    "es": {"mefp.iva_pib": "IVA", "y": "% del PIB"}},
    ),
    Figure(
        slug="macro-cotizantes", volume="cadre", csv=CSV_MACRO, prefixe="",
        titre={"en": "Active contributors and retirees and pensioners of seven public pension funds, Paraguay, December 2020-2024 (persons)",
               "es": "Cotizantes activos y jubilados/pensionados de siete cajas previsionales públicas, Paraguay, diciembre de 2020-2024 (personas)"},
        colonnes=[
            Colonne("bess.cotizantes_7cajas", {"en": "Active contributors (persons)", "es": "Cotizantes activos (personas)"}),
            Colonne("bess.pasivos_7cajas", {"en": "Retirees and pensioners (persons)", "es": "Jubilados/pensionados (personas)"}),
        ],
        donnees=[Colonne("bess.ratio_ips", {"en": "Active contributors per pensioner, IPS (ratio)",
                                            "es": "Cotizantes activos por jubilado/pensionado, IPS (relación)"}, 2),
                 Colonne("bess.ratio_fiscal", {"en": "Active contributors per pensioner, Caja Fiscal (ratio)",
                                               "es": "Cotizantes activos por jubilado/pensionado, Caja Fiscal (relación)"}, 2)],
        source={"en": "Ministerio de Trabajo, Empleo y Seguridad Social, *Boletín Estadístico de Seguridad Social 2025*, Cuadros 67, 68 and 69 [@mtess_bess_2025, pp. 122-123].",
                "es": "Ministerio de Trabajo, Empleo y Seguridad Social, *Boletín Estadístico de Seguridad Social 2025*, cuadros 67, 68 y 69 [@mtess_bess_2025, pp. 122-123]."},
        note={"en": "administrative records of seven of the eight public pension funds (IPS, Caja Fiscal, ANDE, Bancaria, Ferroviaria, CAJUBI, Municipal), harmonised by the MTESS; December of each year; totals and ratios as published (the ratios, in the Data tab only, are not drawn). The CAJUBI is missing from the 2022 totals (empty cell in the source). The totals of the 2025 edition differ from those of the 2024 edition because of updates by the funds (Cuadro 67, note 3).",
              "es": "registros administrativos de siete de las ocho cajas previsionales públicas (IPS, Caja Fiscal, ANDE, Bancaria, Ferroviaria, CAJUBI, Municipal), armonizados por el MTESS; diciembre de cada año; totales y relaciones tal como se publican (las relaciones, solo en la pestaña de datos, no se trazan). La CAJUBI falta en los totales de 2022 (casilla vacía en la fuente). Los totales de la edición 2025 difieren de los de la edición 2024 por la actualización de las cajas (cuadro 67, nota 3)."},
        trace="lignes",
        etiquettes={"en": {"bess.cotizantes_7cajas": "Active contributors", "bess.pasivos_7cajas": "Retirees and pensioners", "y": "Persons"},
                    "es": {"bess.cotizantes_7cajas": "Cotizantes activos", "bess.pasivos_7cajas": "Jubilados/pensionados", "y": "Personas"}},
    ),
    Figure(
        slug="emploi-chomage", volume="marche_travail", csv=CSV_EMPLOI, prefixe="",
        titre={"en": "Unemployment rate by sex, Paraguay, by quarter, 2017 Q1-2026 Q3 (% of the labour force, INE, EPHC)",
               "es": "Tasa de desocupación por sexo, Paraguay, por trimestre, 2017 T1-2026 T3 (% de la fuerza de trabajo, INE, EPHC)"},
        colonnes=[
            Colonne("ephc.tasa_desocupacion", {"en": "Total (%)", "es": "Total (%)"}, 1),
            Colonne("ephc.tasa_desocupacion_hombres", {"en": "Men (%)", "es": "Hombres (%)"}, 1),
            Colonne("ephc.tasa_desocupacion_mujeres", {"en": "Women (%)", "es": "Mujeres (%)"}, 1),
        ],
        source={"en": "Instituto Nacional de Estadística, EPHC, Cuadro N° 1 “Tasa de la Fuerza de Trabajo, Ocupación, Desocupación…, Año 2017-2026”, block “Total país” [@ine-ephc-tasas-2017-2026]. Third quarter of 2026: same Cuadro in the INE's “Anexo EPHC 2017-2026” [@ine-ephc-anexo-2017-2026-t3].",
                "es": "Instituto Nacional de Estadística, EPHC, Cuadro N° 1 «Tasa de la Fuerza de Trabajo, Ocupación, Desocupación…, Año 2017-2026», bloque «Total país» [@ine-ephc-tasas-2017-2026]. Tercer trimestre de 2026: mismo Cuadro en el «Anexo EPHC 2017-2026» del INE [@ine-ephc-anexo-2017-2026-t3]."},
        note={"en": "survey family (INE, continuous household survey, quarterly); rates as published, rounded here to one decimal; weights adjusted to the 2025 revision of the population estimates and projections. The survey excludes the departments of Boquerón and Alto Paraguay, indigenous communities and collective dwellings. For the quarters marked (*) by the INE (2018 Q1 and Q3, 2020 Q2, 2025 Q3, 2026 Q1), non-respondents are not included in the working-age population.",
              "es": "familia de las encuestas (INE, encuesta continua de hogares, trimestral); tasas tal como se publican, redondeadas aquí a un decimal; factores de ponderación ajustados a la revisión 2025 de las estimaciones y proyecciones de población. La encuesta excluye los departamentos de Boquerón y Alto Paraguay, las comunidades indígenas y las viviendas colectivas. En los trimestres marcados (*) por el INE (2018 T1 y T3, 2020 T2, 2025 T3, 2026 T1), los no respondentes no se incluyen en la población en edad de trabajar."},
        trace="trimestres",
        etiquettes={"en": {"ephc.tasa_desocupacion": "Total", "ephc.tasa_desocupacion_hombres": "Men",
                           "ephc.tasa_desocupacion_mujeres": "Women", "y": "% of the labour force"},
                    "es": {"ephc.tasa_desocupacion": "Total", "ephc.tasa_desocupacion_hombres": "Hombres",
                           "ephc.tasa_desocupacion_mujeres": "Mujeres", "y": "% de la fuerza de trabajo"}},
    ),
    Figure(
        slug="emploi-activite", volume="marche_travail", csv=CSV_EMPLOI, prefixe="",
        titre={"en": "Labour force participation rate and employment rate, Paraguay, by quarter, 2017 Q1-2026 Q3 (% of the population aged 15 and over, INE, EPHC)",
               "es": "Tasa de la fuerza de trabajo y tasa de ocupación, Paraguay, por trimestre, 2017 T1-2026 T3 (% de la población de 15 años y más, INE, EPHC)"},
        colonnes=[
            Colonne("ephc.tasa_fuerza_trabajo", {"en": "Labour force participation rate (%)", "es": "Tasa de la fuerza de trabajo (%)"}, 1),
            Colonne("ephc.tasa_ocupacion", {"en": "Employment rate (%)", "es": "Tasa de ocupación (%)"}, 1),
        ],
        source={"en": "Instituto Nacional de Estadística, EPHC, Cuadro N° 1 “Tasa de la Fuerza de Trabajo, Ocupación, Desocupación…, Año 2017-2026”, block “Total país” [@ine-ephc-tasas-2017-2026]. Third quarter of 2026: same Cuadro in the INE's “Anexo EPHC 2017-2026” [@ine-ephc-anexo-2017-2026-t3].",
                "es": "Instituto Nacional de Estadística, EPHC, Cuadro N° 1 «Tasa de la Fuerza de Trabajo, Ocupación, Desocupación…, Año 2017-2026», bloque «Total país» [@ine-ephc-tasas-2017-2026]. Tercer trimestre de 2026: mismo Cuadro en el «Anexo EPHC 2017-2026» del INE [@ine-ephc-anexo-2017-2026-t3]."},
        note={"en": "survey family (INE, continuous household survey, quarterly); rates as published, rounded here to one decimal; both rates relate to the population aged 15 and over; weights adjusted to the 2025 revision of the population estimates and projections. The survey excludes the departments of Boquerón and Alto Paraguay, indigenous communities and collective dwellings. For the quarters marked (*) by the INE (2018 Q1 and Q3, 2020 Q2, 2025 Q3, 2026 Q1), non-respondents are not included in the working-age population.",
              "es": "familia de las encuestas (INE, encuesta continua de hogares, trimestral); tasas tal como se publican, redondeadas aquí a un decimal; ambas tasas se refieren a la población de 15 años y más; factores de ponderación ajustados a la revisión 2025 de las estimaciones y proyecciones de población. La encuesta excluye los departamentos de Boquerón y Alto Paraguay, las comunidades indígenas y las viviendas colectivas. En los trimestres marcados (*) por el INE (2018 T1 y T3, 2020 T2, 2025 T3, 2026 T1), los no respondentes no se incluyen en la población en edad de trabajar."},
        trace="trimestres",
        etiquettes={"en": {"ephc.tasa_fuerza_trabajo": "Labour force participation", "ephc.tasa_ocupacion": "Employment",
                           "y": "% of the population aged 15 and over"},
                    "es": {"ephc.tasa_fuerza_trabajo": "Fuerza de trabajo", "ephc.tasa_ocupacion": "Ocupación",
                           "y": "% de la población de 15 años y más"}},
    ),
    Figure(
        slug="emploi-subocupacion", volume="marche_travail", csv=CSV_EMPLOI, prefixe="",
        titre={"en": "Time-related underemployment (visible underemployment), Paraguay, by quarter, "
                     "2017 Q1-2026 Q3 (% of the labour force, INE, EPHC, two definitions)",
               "es": "Subocupación por insuficiencia de tiempo de trabajo (subocupación visible), "
                     "Paraguay, por trimestre, 2017 T1-2026 T3 (% de la fuerza de trabajo, INE, EPHC, "
                     "dos definiciones)"},
        colonnes=[
            Colonne("ephc.tasa_subocupacion_nota3", {"en": "Series of note 3/ (%)", "es": "Serie de la nota 3/ (%)"}, 1),
            Colonne("ephc.tasa_subocupacion_nota2", {"en": "Series of note 2/, main occupation (%)", "es": "Serie de la nota 2/, ocupación principal (%)"}, 1),
        ],
        source={"en": "Instituto Nacional de Estadística, EPHC, Cuadro N° 1 “Tasa de la Fuerza de "
                      "Trabajo, Ocupación, Desocupación…, Año 2017-2026”, block “Total país” "
                      "[@ine-ephc-tasas-2017-2026]. Third quarter of 2026: same Cuadro in the INE's “Anexo EPHC 2017-2026” [@ine-ephc-anexo-2017-2026-t3].",
                "es": "Instituto Nacional de Estadística, EPHC, Cuadro N° 1 «Tasa de la Fuerza de "
                      "Trabajo, Ocupación, Desocupación…, Año 2017-2026», bloque «Total país» "
                      "[@ine-ephc-tasas-2017-2026]. Tercer trimestre de 2026: mismo Cuadro en el «Anexo EPHC 2017-2026» del INE [@ine-ephc-anexo-2017-2026-t3]."},
        note={"en": "survey family (INE, continuous household survey, quarterly); the Cuadro carries two "
                    "versions of this rate, shown here as two series never joined to one "
                    "another. Note 3/ of the Cuadro: “Las cifras son comparables con los demás trimestres "
                    "menos con el 2do trim 2020” (2017 Q1-2026 Q3, missing the second quarter of 2020). "
                    "Note 2/: “Las cifras fueron recalculadas en función a la ocupación principal, dados "
                    "los ajustes en el cuestionario y no se investigaron horas en otras ocupaciones”, a "
                    "recalculation the INE applies “a partir del año 2019” (2019 Q1-2026 Q3 only). The "
                    "two series overlap from 2019 Q1 but are not merged. Rates as published, rounded here "
                    "to one decimal; missing quarters are left blank, not interpolated. Weights adjusted "
                    "to the 2025 revision of the population estimates and projections. The survey "
                    "excludes the departments of Boquerón and Alto Paraguay, indigenous communities and "
                    "collective dwellings.",
              "es": "familia de las encuestas (INE, encuesta continua de hogares, trimestral); el Cuadro "
                    "trae dos versiones de esta tasa, mostradas aquí como dos series que "
                    "nunca se empalman entre sí. Nota 3/ del Cuadro: «Las cifras son comparables con los "
                    "demás trimestres menos con el 2do trim 2020» (2017 T1-2026 T3, sin el segundo "
                    "trimestre de 2020). Nota 2/: «Las cifras fueron recalculadas en función a la "
                    "ocupación principal, dados los ajustes en el cuestionario y no se investigaron horas "
                    "en otras ocupaciones», recalculación que el INE aplica «a partir del año 2019» (2019 "
                    "T1-2026 T3 únicamente). Las dos series se superponen desde 2019 T1 pero no se "
                    "combinan. Tasas tal como se publican, redondeadas aquí a un decimal; los trimestres "
                    "faltantes se dejan en blanco, sin interpolar. Factores de ponderación ajustados a la "
                    "revisión 2025 de las estimaciones y proyecciones de población. La encuesta excluye "
                    "los departamentos de Boquerón y Alto Paraguay, las comunidades indígenas y las "
                    "viviendas colectivas."},
        trace="trimestres",
        etiquettes={"en": {"ephc.tasa_subocupacion_nota3": "Series of note 3/ (from 2017)",
                           "ephc.tasa_subocupacion_nota2": "Series of note 2/, main occupation (from 2019)",
                           "y": "% of the labour force"},
                    "es": {"ephc.tasa_subocupacion_nota3": "Serie de la nota 3/ (desde 2017)",
                           "ephc.tasa_subocupacion_nota2": "Serie de la nota 2/, ocupación principal (desde 2019)",
                           "y": "% de la fuerza de trabajo"}},
    ),
    Figure(
        slug="emploi-formalite", volume="marche_travail", csv=CSV_EMPLOI, prefixe="",
        titre={"en": "Formal employment outside agriculture, total and two occupational categories, Paraguay, by quarter, 2017 Q1-2026 Q3 (% of employed persons outside agriculture in each category, INE definition)",
               "es": "Ocupación formal no agropecuaria, total y dos categorías ocupacionales, Paraguay, por trimestre, 2017 T1-2026 T3 (% de los ocupados no agropecuarios de cada categoría, definición del INE)"},
        colonnes=[
            Colonne("ephc.formalidad_no_agro", {"en": "Total (%)", "es": "Total (%)"}, 1),
            Colonne("ephc.formalidad_no_agro_privado", {"en": "Private-sector employees (%)", "es": "Empleados/obreros privados (%)"}, 1),
            Colonne("ephc.formalidad_no_agro_cuenta_propia", {"en": "Own-account workers (%)", "es": "Trabajadores por cuenta propia (%)"}, 1),
        ],
        source={"en": "Instituto Nacional de Estadística, EPHC, Cuadro N° 14 “Población ocupada por año y ocupación formal no agropecuaria, según categoría ocupacional en la ocupación principal. Año 2017-2026”, column “%” of formal employed persons [@ine-ephc-ocupados-formales-2017-2026]. Third quarter of 2026: same Cuadro in the INE's “Anexo EPHC 2017-2026” [@ine-ephc-anexo-2017-2026-t3].",
                "es": "Instituto Nacional de Estadística, EPHC, Cuadro N° 14 «Población ocupada por año y ocupación formal no agropecuaria, según categoría ocupacional en la ocupación principal. Año 2017-2026», columna «%» de los ocupados formales [@ine-ephc-ocupados-formales-2017-2026]. Tercer trimestre de 2026: mismo Cuadro en el «Anexo EPHC 2017-2026» del INE [@ine-ephc-anexo-2017-2026-t3]."},
        note={"en": "survey family (INE, continuous household survey, quarterly); INE definition: “Son ocupados formales los asalariados que cotizan al sistema de jubilación y pensión y los trabajadores independientes que están inscriptos en el Registro Único de Contribuyentes” (@sec-emploi-informalite-definition); employment outside agriculture, main occupation; the table gives no age limit and no breakdown by sex. Percentages as published, rounded here to one decimal; the INE does not publish the informal share in this table and it is not computed here. Excludes the departments of Boquerón and Alto Paraguay, indigenous communities, collective dwellings and persons employed in economic units abroad; weights adjusted to the 2025 revision of the population estimates and projections.",
              "es": "familia de las encuestas (INE, encuesta continua de hogares, trimestral); definición del INE: «Son ocupados formales los asalariados que cotizan al sistema de jubilación y pensión y los trabajadores independientes que están inscriptos en el Registro Único de Contribuyentes» (@sec-emploi-informalite-definition); ocupación no agropecuaria, ocupación principal; el cuadro no indica límite de edad ni desagrega por sexo. Porcentajes tal como se publican, redondeados aquí a un decimal; el INE no publica la proporción de informales en este cuadro y no se calcula aquí. Excluye los departamentos de Boquerón y Alto Paraguay, las comunidades indígenas, las viviendas colectivas y los ocupados en unidades económicas fuera del país; factores de ponderación ajustados a la revisión 2025 de las estimaciones y proyecciones de población."},
        trace="trimestres",
        etiquettes={"en": {"ephc.formalidad_no_agro": "Total", "ephc.formalidad_no_agro_privado": "Private-sector employees",
                           "ephc.formalidad_no_agro_cuenta_propia": "Own-account workers", "y": "% formal"},
                    "es": {"ephc.formalidad_no_agro": "Total", "ephc.formalidad_no_agro_privado": "Empleados privados",
                           "ephc.formalidad_no_agro_cuenta_propia": "Cuenta propia", "y": "% de formales"}},
    ),
    Figure(
        slug="emploi-informalite", volume="marche_travail", csv=CSV_EMPLOI, prefixe="",
        titre={"en": "Informal employment outside agriculture by sex, Paraguay, 2022-2025 (% of employed persons aged 15 and over outside agriculture, INE definition)",
               "es": "Ocupación informal no agropecuaria por sexo, Paraguay, 2022-2025 (% de los ocupados de 15 y más años no agropecuarios, definición del INE)"},
        colonnes=[
            Colonne("ephc.informalidad_no_agro", {"en": "Total (%)", "es": "Total (%)"}, 1),
            Colonne("ephc.informalidad_no_agro_hombres", {"en": "Men (%)", "es": "Hombres (%)"}, 1),
            Colonne("ephc.informalidad_no_agro_mujeres", {"en": "Women (%)", "es": "Mujeres (%)"}, 1),
        ],
        source={"en": "Instituto Nacional de Estadística, *Ocupación Informal 2022 y 2025*, Cuadro N° 1 [@ine-ocupacion-informal-2022-2025-cuadros].",
                "es": "Instituto Nacional de Estadística, *Ocupación Informal 2022 y 2025*, cuadro N° 1 [@ine-ocupacion-informal-2022-2025-cuadros]."},
        note={"en": "survey family (INE, EPHC, annual); INE definition (self-employed not registered in the RUC, employees not contributing to a pension scheme; @sec-emploi-informalite-definition); employment outside agriculture; percentages as published, rounded here to one decimal. Excludes the departments of Boquerón and Alto Paraguay, indigenous communities, collective dwellings and persons employed in economic units abroad.",
              "es": "familia de las encuestas (INE, EPHC, anual); definición del INE (independientes no inscriptos en el RUC, dependientes que no aportan a un sistema de jubilación; @sec-emploi-informalite-definition); ocupación no agropecuaria; porcentajes tal como se publican, redondeados aquí a un decimal. Excluye los departamentos de Boquerón y Alto Paraguay, las comunidades indígenas, las viviendas colectivas y los ocupados en unidades económicas fuera del país."},
        trace="lignes",
        etiquettes={"en": {"ephc.informalidad_no_agro": "Total", "ephc.informalidad_no_agro_hombres": "Men",
                           "ephc.informalidad_no_agro_mujeres": "Women", "y": "% of non-agricultural employment"},
                    "es": {"ephc.informalidad_no_agro": "Total", "ephc.informalidad_no_agro_hombres": "Hombres",
                           "ephc.informalidad_no_agro_mujeres": "Mujeres", "y": "% de la ocupación no agropecuaria"}},
    ),
    Figure(
        slug="emploi-informalite-longue", volume="marche_travail", csv=CSV_EMPLOI, prefixe="",
        titre={"en": "Informal employment outside agriculture, Paraguay, 2012-2025: two INE series not joined (% of employed persons aged 15 and over outside agriculture)",
               "es": "Ocupación informal no agropecuaria, Paraguay, 2012-2025: dos series del INE no empalmadas (% de los ocupados de 15 y más años no agropecuarios)"},
        colonnes=[
            Colonne("ephc.informalidad_no_agro_t4_2012", {"en": "Fourth quarter, earlier weighting, 2012-2022 (%)", "es": "Cuarto trimestre, ponderación anterior, 2012-2022 (%)"}, 1),
            Colonne("ephc.informalidad_no_agro", {"en": "Annual, 2025 weighting, 2022-2025 (%)", "es": "Anual, ponderación 2025, 2022-2025 (%)"}, 1),
        ],
        donnees=[
            Colonne("ephc.informalidad_no_agro_t4_2012_hombres", {"en": "Men, fourth quarter, earlier weighting (%)", "es": "Hombres, cuarto trimestre, ponderación anterior (%)"}, 1),
            Colonne("ephc.informalidad_no_agro_t4_2012_mujeres", {"en": "Women, fourth quarter, earlier weighting (%)", "es": "Mujeres, cuarto trimestre, ponderación anterior (%)"}, 1),
        ],
        source={"en": "Instituto Nacional de Estadística, “Población de 15 y más años de edad ocupada y ocupación informal no agropecuaria por año, según área de residencia y sexo. Periodo 2012-2022”, edition archived in October 2023 [@ine-ocupacion-informal-2012-2022]; *Ocupación Informal 2022 y 2025*, Cuadro N° 1 [@ine-ocupacion-informal-2022-2025-cuadros].",
                "es": "Instituto Nacional de Estadística, «Población de 15 y más años de edad ocupada y ocupación informal no agropecuaria por año, según área de residencia y sexo. Periodo 2012-2022», edición archivada en octubre de 2023 [@ine-ocupacion-informal-2012-2022]; *Ocupación Informal 2022 y 2025*, cuadro N° 1 [@ine-ocupacion-informal-2022-2025-cuadros]."},
        note={"en": "survey family (INE). First series: fourth quarter of each year, “serie comparable” of the INE linking the EPH (2012-2016) and the EPHC (2017-2022), weights prior to the 2025 revision; a note 2/ is called on 2017 and 2018 but not given in the file. Second series: annual EPHC, weights adjusted to the 2025 revision. The two series are not joined: in 2022, the first gives 63.0 % and the second 62.5 %. Percentages as published, rounded here to one decimal. Excludes the departments of Boquerón and Alto Paraguay.",
              "es": "familia de las encuestas (INE). Primera serie: cuarto trimestre de cada año, «serie comparable» del INE que enlaza la EPH (2012-2016) y la EPHC (2017-2022), factores de ponderación anteriores a la revisión 2025; una nota 2/ se llama en 2017 y 2018 pero no figura en el archivo. Segunda serie: EPHC anual, factores de ponderación ajustados a la revisión 2025. Las dos series no se empalman: en 2022, la primera da 63,0 % y la segunda 62,5 %. Porcentajes tal como se publican, redondeados aquí a un decimal. Excluye los departamentos de Boquerón y Alto Paraguay."},
        trace="lignes",
        etiquettes={"en": {"ephc.informalidad_no_agro_t4_2012": "Fourth quarter, earlier weighting", "ephc.informalidad_no_agro": "Annual, 2025 weighting", "y": "% of non-agricultural employment"},
                    "es": {"ephc.informalidad_no_agro_t4_2012": "Cuarto trimestre, ponderación anterior", "ephc.informalidad_no_agro": "Anual, ponderación 2025", "y": "% de la ocupación no agropecuaria"}},
    ),
]


# Résultat par secteur aux prix de 2025 : mêmes séries publiées, déflatées par l'IPC annuel du BCP
_SECTEURS = next(f for f in FIGURES if f.slug == "caja-fiscal-secteurs")
FIGURES.insert(FIGURES.index(_SECTEURS) + 1, replace(
    _SECTEURS, slug="caja-fiscal-secteurs-prix-2025", prix_de=2025,
    titre={"en": "Financial result of the Caja Fiscal by sector, 2003-2025 (PYG billion, 2025 prices)",
           "es": "Resultado financiero de la Caja Fiscal por sector, 2003-2025 "
                 "(miles de millones de PYG, precios de 2025)"},
    source={"en": _SECTEURS.source["en"] + " Consumer price index: Banco Central del Paraguay, "
                  "*Anexo Estadístico*, cuadro 11 [@bcp-anexo-estadistico-2026-12-16].",
            "es": _SECTEURS.source["es"] + " Índice de precios al consumidor: Banco Central del "
                  "Paraguay, *Anexo Estadístico*, cuadro 11 [@bcp-anexo-estadistico-2026-12-16]."},
    note={"en": "the published amounts in current guaraníes, multiplied by the ratio of the annual "
                "average consumer price index of 2025 to that of each year; the amounts at 2025 "
                "prices are computed here, not observed. Same scope as the figure in current "
                "guaraníes; a negative value is a deficit.",
          "es": "los montos publicados en guaraníes corrientes, multiplicados por la razón entre el "
                "índice de precios al consumidor promedio anual de 2025 y el de cada año; los montos a "
                "precios de 2025 se calculan aquí, no se observan. Mismo alcance que el gráfico en "
                "guaraníes corrientes; un valor negativo es un déficit."},
    etiquettes={"en": {"y": "PYG billion, 2025 prices"},
                "es": {"y": "Miles de millones de PYG de 2025"}},
))


FIGURES.append(Figure(
    slug="pauvrete-inegalites", volume="cadre", csv=CSV_INEGALITES, prefixe="",
    titre={"en": "Income inequality indicators by area, Paraguay, 2022-2025 (per capita household income)",
           "es": "Indicadores de desigualdad de ingresos por área, Paraguay, 2022-2025 (ingreso per cápita del hogar)"},
    colonnes=[
        Colonne("gini.Total", {"en": "Gini index, country", "es": "Índice de Gini, Total país"}, 3),
        Colonne("gini.Urbana", {"en": "Gini index, urban", "es": "Índice de Gini, urbana"}, 3),
        Colonne("gini.Rural", {"en": "Gini index, rural", "es": "Índice de Gini, rural"}, 3),
        Colonne("gini_topcoding.Total", {"en": "Gini index, top-coded, country", "es": "Gini top-coding (suavizado), Total país"}, 3),
        Colonne("gini_topcoding.Urbana", {"en": "Gini index, top-coded, urban", "es": "Gini top-coding (suavizado), urbana"}, 3),
        Colonne("gini_topcoding.Rural", {"en": "Gini index, top-coded, rural", "es": "Gini top-coding (suavizado), rural"}, 3),
        Colonne("dlm.Total", {"en": "Mean log deviation, country", "es": "Desviación logarítmica media, Total país"}, 3),
        Colonne("dlm.Urbana", {"en": "Mean log deviation, urban", "es": "Desviación logarítmica media, urbana"}, 3),
        Colonne("dlm.Rural", {"en": "Mean log deviation, rural", "es": "Desviación logarítmica media, rural"}, 3),
        Colonne("p90_p10.Total", {"en": "P90/P10 ratio, country", "es": "Razón P90/P10, Total país"}, 3),
        Colonne("p90_p10.Urbana", {"en": "P90/P10 ratio, urban", "es": "Razón P90/P10, urbana"}, 3),
        Colonne("p90_p10.Rural", {"en": "P90/P10 ratio, rural", "es": "Razón P90/P10, rural"}, 3),
    ],
    panneaux=(
        ({"en": "Gini index", "es": "Índice de Gini"}, ("gini.Total", "gini.Urbana", "gini.Rural")),
        ({"en": "Gini index, top-coded", "es": "Gini top-coding (suavizado)"}, ("gini_topcoding.Total", "gini_topcoding.Urbana", "gini_topcoding.Rural")),
        ({"en": "Mean log deviation", "es": "Desviación logarítmica media"}, ("dlm.Total", "dlm.Urbana", "dlm.Rural")),
        ({"en": "P90/P10 ratio", "es": "Razón P90/P10"}, ("p90_p10.Total", "p90_p10.Urbana", "p90_p10.Rural")),
    ),
    source={"en": "Instituto Nacional de Estadística (INE), *Desigualdad de ingresos 2022-2025* (díptico), table "
                  "\"Indicadores de desigualdad de ingresos por área de residencia\" [@ine-diptico-desigualdad-2022-2025].",
            "es": "Instituto Nacional de Estadística (INE), *Desigualdad de ingresos 2022-2025* (díptico), cuadro "
                  "«Indicadores de desigualdad de ingresos por área de residencia» [@ine-diptico-desigualdad-2022-2025]."},
    note={"en": "household-survey family (INE, EPHC, annual), weights revised in 2025. Excluding Boquerón and Alto "
                "Paraguay, indigenous communities and collective dwellings. Gini indices between 0 and 1; mean log "
                "deviation from 0 upwards; P90/P10: ratio of the upper limit of the ninth decile to that of the first "
                "decile. Values as published, to three decimals; the díptico gives no margin of error.",
          "es": "familia de las encuestas de hogares (INE, EPHC, anual), factores de expansión revisados en 2025. "
                "Excluye Boquerón y Alto Paraguay, las comunidades indígenas y las viviendas colectivas. Índices de "
                "Gini entre 0 y 1; desviación logarítmica media desde 0; P90/P10: cociente entre el límite superior "
                "del noveno decil y el del primer decil. Valores publicados, con tres decimales; el díptico no da "
                "márgenes de error."},
    trace="grille",
    etiquettes={"en": {"Total": "Country", "Urbana": "Urban", "Rural": "Rural"},
                "es": {"Total": "Total país", "Urbana": "Urbana", "Rural": "Rural"}},
))

FIGURES.append(Figure(
    slug="pauvrete-gini-longue", volume="cadre", csv=CSV_INEGALITES, prefixe="",
    titre={"en": "Gini index of household income per capita, Paraguay, 1997-2025: two INE series, not joined",
           "es": "Índice de Gini del ingreso per cápita del hogar, Paraguay, 1997-2025: dos series del INE, no empalmadas"},
    colonnes=[
        Colonne("gini_1997.Total", {"en": "Earlier weighting, fourth quarter, 1997/98-2022", "es": "Ponderación anterior, cuarto trimestre, 1997/98-2022"}, 3),
        Colonne("gini.Total", {"en": "2025 weighting, annual, 2022-2025", "es": "Ponderación 2025, anual, 2022-2025"}, 3),
    ],
    donnees=[
        Colonne("gini_1997.Urbana", {"en": "Gini, urban, earlier weighting", "es": "Gini, urbana, ponderación anterior"}, 3),
        Colonne("gini_1997.Rural", {"en": "Gini, rural, earlier weighting", "es": "Gini, rural, ponderación anterior"}, 3),
        Colonne("gini_topcoding_1997.Total", {"en": "Gini top-coded, country, earlier weighting", "es": "Gini top-coding, total país, ponderación anterior"}, 3),
        Colonne("dlm_1997.Total", {"en": "Mean log deviation, country, earlier weighting", "es": "Desviación logarítmica media, total país, ponderación anterior"}, 3),
        Colonne("p90_p10_1997.Total", {"en": "P90/P10 ratio, country, earlier weighting", "es": "Razón P90/P10, total país, ponderación anterior"}, 2),
    ],
    source={"en": "Instituto Nacional de Estadística (INE), file “Indicadores de desigualdad de ingresos por área de residencia, según año de la encuesta. Periodo 1997/98-2022” [@ine-desigualdad-1997-2022-ponderacion-anterior]; *Desigualdad de ingresos 2022-2025* (díptico) [@ine-diptico-desigualdad-2022-2025].",
            "es": "Instituto Nacional de Estadística (INE), archivo «Indicadores de desigualdad de ingresos por área de residencia, según año de la encuesta. Periodo 1997/98-2022» [@ine-desigualdad-1997-2022-ponderacion-anterior]; *Desigualdad de ingresos 2022-2025* (díptico) [@ine-diptico-desigualdad-2022-2025]."},
    note={"en": "household-survey family (INE). Grey: the series published in 2023 on the earlier weighting (“Cuarto trimestre. Serie comparable”; EPH 1997/98-2016, EPHC 2017-2022); the 1997/98 and 2000/01 surveys are placed at 1997 and 2000. Blue: the annual series on the weights revised in 2025 (@fig-pauvrete-inegalites). The two series are not joined: for 2022, the first gives 0.453, the second 0.445. Excluding Boquerón and Alto Paraguay. Values of the file rounded here to three decimals (P90/P10: two); other indicators of the earlier series in the Data tab.",
          "es": "familia de las encuestas de hogares (INE). Gris: la serie publicada en 2023 con la ponderación anterior («Cuarto trimestre. Serie comparable»; EPH 1997/98-2016, EPHC 2017-2022); las encuestas 1997/98 y 2000/01 se sitúan en 1997 y 2000. Azul: la serie anual con los factores revisados en 2025 (@fig-pauvrete-inegalites). Las dos series no se empalman: para 2022, la primera da 0,453 y la segunda 0,445. Excluidos Boquerón y Alto Paraguay. Valores del archivo redondeados aquí a tres decimales (P90/P10: dos); otros indicadores de la serie anterior en la pestaña de datos."},
    trace="lignes",
    etiquettes={"en": {"gini_1997.Total": "Earlier weighting (published 2023)", "gini.Total": "2025 weighting, 2022-2025", "y": "Gini index"},
                "es": {"gini_1997.Total": "Ponderación anterior (publicada en 2023)", "gini.Total": "Ponderación 2025, 2022-2025", "y": "Índice de Gini"}},
))


# Parts des déciles extrêmes dans le revenu par habitant : deux éditions à l'ancienne pondération, non raccordées.
_D = {"en": {}, "es": {}}
for _k, _en, _es in ((10, "richest 10 %", "10 % más rico"), (1, "poorest 10 %", "10 % más pobre")):
    for _s, _pen, _pes in (("t4", "fourth quarter, 2016-2022", "cuarto trimestre, 2016-2022"),
                           ("anual", "annual, 2022-2024", "anual, 2022-2024")):
        _D["en"][f"decil_{_k}_part_{_s}.Total"] = (f"Share of the {_en}, {_pen} (%)", _pen[0].upper() + _pen[1:])
        _D["es"][f"decil_{_k}_part_{_s}.Total"] = (f"Participación del {_es}, {_pes} (%)", _pes[0].upper() + _pes[1:])
FIGURES.append(Figure(
    slug="pauvrete-deciles", volume="cadre", csv=CSV_INEGALITES, prefixe="",
    titre={"en": "Share of the richest and of the poorest 10 % in total per capita household income, Paraguay, 2016-2024: two INE editions on the earlier weighting, not joined (%)",
           "es": "Participación del 10 % más rico y del 10 % más pobre en el ingreso per cápita total de los hogares, Paraguay, 2016-2024: dos ediciones del INE con la ponderación anterior, no empalmadas (%)"},
    colonnes=[Colonne(sid, {l: _D[l][sid][0] for l in _D}, 2) for sid in _D["en"]],
    donnees=[Colonne(f"decil_{k}_part_t4.{a}", {"en": f"Decile {k}, {ae}, fourth quarter (%)", "es": f"Decil {k}, {aes}, cuarto trimestre (%)"}, 2)
             for k in (10, 1) for a, ae, aes in (("Urbana", "urban", "urbana"), ("Rural", "rural", "rural"))],
    panneaux=(({"en": "Richest 10 %", "es": "10 % más rico"}, ("decil_10_part_t4.Total", "decil_10_part_anual.Total")),
              ({"en": "Poorest 10 %", "es": "10 % más pobre"}, ("decil_1_part_t4.Total", "decil_1_part_anual.Total"))),
    etiquettes={l: {sid: v[1] for sid, v in _D[l].items()} for l in _D},
    source={"en": "Instituto Nacional de Estadística (INE), tables “Promedio y distribución del ingreso mensual per cápita … según deciles”, 2016-2022 (edition archived in April 2023) and 2022-2024 (edition archived in April 2025) [@ine-deciles-2016-2022; @ine-deciles-2022-2024].",
            "es": "Instituto Nacional de Estadística (INE), cuadros «Promedio y distribución del ingreso mensual per cápita … según deciles», 2016-2022 (edición archivada en abril de 2023) y 2022-2024 (edición archivada en abril de 2025) [@ine-deciles-2016-2022; @ine-deciles-2022-2024]."},
    note={"en": "household-survey family (INE). Deciles of per capita household income; share of each decile in the total income of the population, as published. Grey: fourth quarter of each year, EPH 2016 and EPHC 2017-2022 (“serie comparable”). Blue: annual EPHC 2022-2024, edition published before the 2025 revision, population volumes from the sample design alone. Both rest on weights prior to the 2025 revision and are not joined (2022: 35.72 % and 34.70 % for the richest decile). Excludes Boquerón and Alto Paraguay and live-in domestic workers; the annual edition also excludes indigenous communities and collective dwellings. Urban and rural shares in the Data tab.",
          "es": "familia de las encuestas de hogares (INE). Deciles del ingreso per cápita del hogar; participación de cada decil en el ingreso total de la población, tal como se publica. Gris: cuarto trimestre de cada año, EPH 2016 y EPHC 2017-2022 («serie comparable»). Azul: EPHC anual 2022-2024, edición publicada antes de la revisión 2025, volúmenes de población del solo diseño muestral. Ambas descansan en factores anteriores a la revisión 2025 y no se empalman (2022: 35,72 % y 34,70 % para el decil más rico). Excluye Boquerón y Alto Paraguay y el trabajo doméstico sin retiro; la edición anual excluye además las comunidades indígenas y las viviendas colectivas. Participaciones urbana y rural en la pestaña Datos."},
    trace="grille",
))

# Poids des transferts et des pensions dans le revenu des quintiles extrêmes (structure des revenus par source), deux
# éditions à l'ancienne pondération, non raccordées ; Q1 = 20 % le plus pauvre, Q5 = 20 % le plus riche.
_ED = (("t4", "Fourth quarter, 2016-2022", "Cuarto trimestre, 2016-2022"),
       ("anual", "Annual, 2022-2024", "Anual, 2022-2024"))
_PANNEAUX_Q = (("adulto_mayor", "Q1", "Pension for older persons, poorest fifth", "Pensión adultos mayores, quintil más pobre"),
               ("tekopora", "Q1", "Tekoporã, poorest fifth", "Tekoporã, quintil más pobre"),
               ("jubilacion", "Q5", "Retirement and other pensions, richest fifth", "Jubilaciones y pensiones, quintil más rico"),
               ("jubilacion", "Q1", "Retirement and other pensions, poorest fifth", "Jubilaciones y pensiones, quintil más pobre"))
FIGURES.append(Figure(
    slug="pauvrete-transferts-quintiles", volume="cadre", csv=CSV_INEGALITES, prefixe="",
    titre={"en": "Share of the pension for older persons, Tekoporã and retirement pensions in the income of the poorest and richest fifths of households, Paraguay, 2016-2024: two INE editions on the earlier weighting, not joined (% of household income)",
           "es": "Participación de la pensión de adultos mayores, Tekoporã y las jubilaciones en el ingreso de los quintiles más pobre y más rico de hogares, Paraguay, 2016-2024: dos ediciones del INE con la ponderación anterior, no empalmadas (% del ingreso de los hogares)"},
    colonnes=[Colonne(f"ingreso_{src}_{e}.{q}", {"en": f"{ten}, {een.lower()} (%)", "es": f"{tes}, {ees.lower()} (%)"}, 1)
              for src, q, ten, tes in _PANNEAUX_Q for e, een, ees in _ED],
    donnees=[Colonne(f"ingreso_{src}_{e}.{q}", {"en": f"{nen}, {qen}, {een.lower()} (%)", "es": f"{nes}, {qes}, {ees.lower()} (%)"}, 1)
             for src, nen, nes in (("adulto_mayor", "Pension for older persons", "Pensión adultos mayores"),
                                   ("tekopora", "Tekoporã", "Tekoporã"))
             for q, qen, qes in (("Q2", "second fifth", "segundo quintil"), ("Total", "all households", "total"))
             for e, een, ees in _ED],
    panneaux=tuple(({"en": ten, "es": tes}, tuple(f"ingreso_{src}_{e}.{q}" for e, _a, _b in _ED))
                   for src, q, ten, tes in _PANNEAUX_Q),
    etiquettes={"en": {f"ingreso_{src}_{e}.{q}": een for src, q, _t, _u in _PANNEAUX_Q for e, een, _x in _ED},
                "es": {f"ingreso_{src}_{e}.{q}": ees for src, q, _t, _u in _PANNEAUX_Q for e, _x, ees in _ED}},
    source={"en": "Instituto Nacional de Estadística (INE), tables “Estructura de los ingresos familiares mensuales por quintiles de ingreso per cápita mensual, según año de la encuesta y fuente de ingreso”, 2016-2022 (edition archived in April 2023) and 2022-2024 (edition archived in April 2025) [@ine-quintiles-estructura-2016-2022; @ine-quintiles-estructura-2022-2024].",
            "es": "Instituto Nacional de Estadística (INE), cuadros «Estructura de los ingresos familiares mensuales por quintiles de ingreso per cápita mensual, según año de la encuesta y fuente de ingreso», 2016-2022 (edición archivada en abril de 2023) y 2022-2024 (edición archivada en abril de 2025) [@ine-quintiles-estructura-2016-2022; @ine-quintiles-estructura-2022-2024]."},
    note={"en": "household-survey family (INE). Households ranked by fifths (quintiles) of per capita monthly income; share of each source in the income of the households of the fifth, as published. Grey: fourth quarter of each year, EPH 2016 and EPHC 2017-2022 (“serie comparable”). Blue: annual EPHC 2022-2024, edition published before the 2025 revision. The two editions rest on weights prior to the 2025 revision and are not joined. “Retirement and other pensions” is the survey's income from “jubilación o pensión”; the pension for older persons and Tekoporã are the State's cash transfers. Gaps: cells the INE masks as based on fewer than 30 sample cases. Excludes Boquerón and Alto Paraguay and live-in domestic workers; the annual edition also excludes indigenous communities and collective dwellings. Second fifth and all households in the Data tab.",
          "es": "familia de las encuestas de hogares (INE). Hogares clasificados por quintiles de ingreso per cápita mensual; participación de cada fuente en el ingreso de los hogares del quintil, tal como se publica. Gris: cuarto trimestre de cada año, EPH 2016 y EPHC 2017-2022 («serie comparable»). Azul: EPHC anual 2022-2024, edición publicada antes de la revisión 2025. Las dos ediciones descansan en factores anteriores a la revisión 2025 y no se empalman. «Jubilaciones y pensiones» es el ingreso por «jubilación o pensión» de la encuesta; la pensión de adultos mayores y Tekoporã son transferencias monetarias del Estado. Huecos: celdas que el INE oculta por basarse en menos de 30 casos muestrales. Excluye Boquerón y Alto Paraguay y el trabajo doméstico sin retiro; la edición anual excluye además las comunidades indígenas y las viviendas colectivas. Segundo quintil y total en la pestaña Datos."},
    trace="grille", ymax=10,
))

# Informalité 2012-2022 par groupe (« serie comparable », 4e trimestre, pondération antérieure) : petits multiples,
# un groupe de classes par panneau ; pauvreté 2017-2022 seulement.
_A = "ephc.informalidad_no_agro_t4_2012"
_GROUPES_2012 = (
    ({"en": "By occupational category", "es": "Por categoría ocupacional"}, (
        ("_cat_publico", "Public employees", "Empleados públicos"),
        ("_cat_privado", "Private employees", "Empleados privados"),
        ("_cat_cuenta_propia", "Own-account workers", "Cuenta propia"),
        ("_cat_domestico", "Domestic workers", "Trabajo doméstico"))),
    ({"en": "By age", "es": "Por edad"}, (
        ("_edad_15_19", "15 to 19", "15 a 19"), ("_edad_25_29", "25 to 29", "25 a 29"),
        ("_edad_40_44", "40 to 44", "40 a 44"), ("_edad_65_mas", "65 and over", "65 y más"))),
    ({"en": "By years of schooling", "es": "Por años de estudio"}, (
        ("_estudio_1_6", "1 to 6 years", "1 a 6 años"), ("_estudio_7_12", "7 to 12 years", "7 a 12 años"),
        ("_estudio_13_18", "13 to 18 years", "13 a 18 años"))),
    ({"en": "By size of the firm", "es": "Por tamaño de la empresa"}, (
        ("_empresa_1", "Alone", "Solo"), ("_empresa_6_10", "6 to 10 persons", "6 a 10 personas"),
        ("_empresa_21_50", "21 to 50 persons", "21 a 50 personas"),
        ("_empresa_500_mas", "More than 500", "Más de 500"))),
    ({"en": "By branch of activity", "es": "Por rama de actividad"}, (
        ("_rama_industria", "Manufacturing", "Industria"), ("_rama_construccion", "Construction", "Construcción"),
        ("_rama_comercio", "Trade, restaurants, hotels", "Comercio, restaurantes, hoteles"),
        ("_rama_finanzas", "Finance, real estate", "Finanzas, inmuebles"))),
    ({"en": "By household poverty (2017-2022)", "es": "Por pobreza del hogar (2017-2022)"}, (
        ("_pobre", "Poor", "Pobres"), ("_no_pobre", "Non-poor", "No pobres"))),
)
FIGURES.append(Figure(
    slug="emploi-informalite-groupes-longue", volume="marche_travail", csv=CSV_EMPLOI, prefixe="",
    titre={"en": "Informal employment outside agriculture by group, Paraguay, 2012-2022, fourth quarter, earlier weighting (% of employed persons outside agriculture in the group)",
           "es": "Ocupación informal no agropecuaria por grupo, Paraguay, 2012-2022, cuarto trimestre, ponderación anterior (% de los ocupados no agropecuarios del grupo)"},
    colonnes=[Colonne(_A + s, {"en": f"{p['en']}: {en} (%)", "es": f"{p['es']}: {es} (%)"}, 1)
              for p, g in _GROUPES_2012 for s, en, es in g],
    panneaux=tuple((p, tuple(_A + s for s, _en, _es in g)) for p, g in _GROUPES_2012),
    etiquettes={"en": {_A + s: en for _p, g in _GROUPES_2012 for s, en, _es in g},
                "es": {_A + s: es for _p, g in _GROUPES_2012 for s, _en, es in g}},
    source={"en": "Instituto Nacional de Estadística (INE), tables “Población de 15 y más años de edad ocupada y ocupación informal no agropecuaria por año, según …”, 2012-2022 (occupational category, age groups, years of schooling, size of the firm, branch of activity) and 2017-2022 (poverty status), editions archived in October 2023 [@ine-ocupacion-informal-2012-2022-cuadros; @ine-ocupacion-informal-pobreza-2017-2022].",
            "es": "Instituto Nacional de Estadística (INE), cuadros «Población de 15 y más años de edad ocupada y ocupación informal no agropecuaria por año, según …», 2012-2022 (categoría ocupacional, grupos de edad, años de estudio, tamaño de la empresa, rama de actividad) y 2017-2022 (condición de pobreza), ediciones archivadas en octubre de 2023 [@ine-ocupacion-informal-2012-2022-cuadros; @ine-ocupacion-informal-pobreza-2017-2022]."},
    note={"en": "survey family (INE). Fourth quarter of each year, “serie comparable” linking the EPH (2012-2016) and the EPHC (2017-2022), weights prior to the 2025 revision; same series as the grey line of @fig-emploi-informalite-longue, not joined to the 2022-2025 tables of @sec-emploi-informalite-qui. Selected classes only; all classes are in the Data tab of this figure or in the INE files. The size classes differ from those of the 2022-2025 tables. The poverty table excludes live-in domestic workers and starts in 2017; poverty is the monetary poverty of the household on the earlier method. Excludes the departments of Boquerón and Alto Paraguay. Percentages as published, rounded here to one decimal.",
          "es": "familia de las encuestas (INE). Cuarto trimestre de cada año, «serie comparable» que enlaza la EPH (2012-2016) y la EPHC (2017-2022), factores de ponderación anteriores a la revisión 2025; misma serie que la línea gris de @fig-emploi-informalite-longue, no empalmada con los cuadros 2022-2025 de @sec-emploi-informalite-qui. Solo algunas clases; todas figuran en la pestaña Datos de este gráfico o en los archivos del INE. Las clases de tamaño difieren de las de los cuadros 2022-2025. El cuadro de pobreza excluye el trabajo doméstico sin retiro y empieza en 2017; la pobreza es la pobreza monetaria del hogar con el método anterior. Excluye los departamentos de Boquerón y Alto Paraguay. Porcentajes tal como se publican, redondeados aquí a un decimal."},
    trace="grille", ymax=100,
))


# Pensions perçues par les 60 ans et plus, 2016-2020 (INE, ancienne pondération) : un panneau par aire.
_TYPES_60 = (("alguna", "Any pension", "Alguna pensión"),
             ("adulto_mayor", "Pension for older persons", "Pensión de adultos mayores"),
             ("jubilacion", "Retirement pension (jubilación)", "Jubilación"),
             ("pension", "Other pension (pensión)", "Pensión"))
_AIRES_60 = (("Total", "Country", "Total país"), ("Urbana", "Urban areas", "Área urbana"),
             ("Rural", "Rural areas", "Área rural"))
FIGURES.append(Figure(
    slug="retraites-pension-60", volume="retraites", csv=CSV_COUVERTURE,
    titre={"en": "Persons aged 60 and over who receive a pension, by type, Paraguay, 2016-2020, fourth quarter (% of persons aged 60 and over)",
           "es": "Población de 60 y más años de edad que percibe una pensión o jubilación, por tipo, Paraguay, 2016-2020, cuarto trimestre (% de la población de 60 y más años)"},
    colonnes=[Colonne(f"pension60.{t}.{a}", {"en": f"{ae}: {te} (%)", "es": f"{aes}: {tes} (%)"}, 1)
              for a, ae, aes in _AIRES_60 for t, te, tes in _TYPES_60],
    donnees=[Colonne(f"pension60.{t}.Total", {"en": f"Country: {te} (%)", "es": f"Total país: {tes} (%)"}, 1)
             for t, te, tes in (("tekopora", "Tekoporã", "Tekoporã"),
                                ("divorcio", "divorce or child-care allowance", "divorcio o cuidado de hijos"))]
            + [Colonne("pension60.poblacion.Total", {"en": "Persons aged 60 and over, country", "es": "Población de 60 y más años, total país"})],
    panneaux=tuple(({"en": ae, "es": aes}, tuple(f"pension60.{t}.{a}" for t, _te, _tes in _TYPES_60))
                   for a, ae, aes in _AIRES_60),
    etiquettes={"en": {f"pension60.{t}.{a}": te for a, _ae, _aes in _AIRES_60 for t, te, _tes in _TYPES_60},
                "es": {f"pension60.{t}.{a}": tes for a, _ae, _aes in _AIRES_60 for t, _te, tes in _TYPES_60}},
    source={"en": "Instituto Nacional de Estadística (INE), file “Población de 60 y más años de edad por año y área de residencia, según tipo de pensión o jubilación que percibe (%). Periodo 2016-2020” [@ine-pension-60-2016-2020].",
            "es": "Instituto Nacional de Estadística (INE), archivo «Población de 60 y más años de edad por año y área de residencia, según tipo de pensión o jubilación que percibe (%). Periodo 2016-2020» [@ine-pension-60-2016-2020]."},
    note={"en": "survey family (INE). Fourth quarter of each year, “serie comparable” (EPH 2016, EPHC 2017-2020), weights prior to the 2025 revision; the INE has published no later edition of this table. What the person declares receiving: *jubilación* is a retirement pension of a contributory scheme, *pensión* another pension (survivors’, disability or other), the pension for older persons is the non-contributory *pensión alimentaria* (“Ley de Adulto mayor”), which then required the person to be poor. The types add up to the share receiving any pension, to the rounding of the file; Tekoporã, the divorce or child-care allowance and the number of persons aged 60 and over are in the Data tab. Excludes Boquerón and Alto Paraguay. Percentages of the file rounded here to one decimal.",
          "es": "familia de las encuestas (INE). Cuarto trimestre de cada año, «serie comparable» (EPH 2016, EPHC 2017-2020), factores de ponderación anteriores a la revisión 2025; el INE no ha publicado una edición posterior de este cuadro. Lo que la persona declara percibir: la *jubilación* es la de un régimen contributivo, la *pensión* otra pensión (de sobrevivencia, de invalidez u otra), la pensión de adultos mayores es la *pensión alimentaria* no contributiva («Ley de Adulto mayor»), que entonces exigía la condición de pobreza. Los tipos suman la proporción que percibe alguna pensión, al redondeo del archivo; Tekoporã, el divorcio o cuidado de hijos y la población de 60 y más años figuran en la pestaña Datos. Excluye Boquerón y Alto Paraguay. Porcentajes del archivo redondeados aquí a un decimal."},
    trace="grille", ymax=50,
))


# Salariés qui cotisent à un régime de retraite, 1997/98-2022 (INE, ancienne pondération).
FIGURES.append(Figure(
    slug="emploi-cotisants-longue", volume="marche_travail", csv=CSV_COUVERTURE, prefixe="",
    titre={"en": "Wage earners who contribute to a pension scheme, Paraguay, 1997-2022, fourth quarter, earlier weighting (% of wage earners)",
           "es": "Población ocupada asalariada que aporta a un sistema de jubilación, Paraguay, 1997-2022, cuarto trimestre, ponderación anterior (% de los asalariados)"},
    colonnes=[Colonne(f"aporte_asal.{a}", {"en": f"{ae} (%)", "es": f"{aes} (%)"}, 1) for a, ae, aes in _AIRES_60],
    donnees=[Colonne(f"aporte_asal_n.{a}", {"en": f"{ae}: contributing wage earners (persons)", "es": f"{aes}: asalariados que aportan (personas)"})
             for a, ae, aes in _AIRES_60],
    source={"en": "Instituto Nacional de Estadística (INE), file “Población de 10 y más años de edad ocupada asalariada que aporta a un sistema de jubilación por año de la encuesta, según área de residencia, 1997/98 al 2022. Serie comparable” [@ine-seguridad-social-1997-2022].",
            "es": "Instituto Nacional de Estadística (INE), archivo «Población de 10 y más años de edad ocupada asalariada que aporta a un sistema de jubilación por año de la encuesta, según área de residencia, 1997/98 al 2022. Serie comparable» [@ine-seguridad-social-1997-2022]."},
    note={"en": "survey family (INE). Employed wage earners aged 10 and over, excluding domestic employees; a contribution to any pension scheme, not only to the IPS. Fourth quarter, “serie comparable” (EPH 1997/98-2016, EPHC 2017-2022), weights prior to the 2025 revision; the 1997/98 and 2000/01 surveys are placed at 1997 and 2000. Not joined to the MTESS figure for 2023, which covers all wage earners. Excludes Boquerón and Alto Paraguay. Percentages of the file rounded here to one decimal; numbers of persons in the Data tab.",
          "es": "familia de las encuestas (INE). Ocupados asalariados de 10 y más años, sin los empleados domésticos; aporte a cualquier sistema de jubilación, no solo al IPS. Cuarto trimestre, «serie comparable» (EPH 1997/98-2016, EPHC 2017-2022), factores de ponderación anteriores a la revisión 2025; las encuestas 1997/98 y 2000/01 se sitúan en 1997 y 2000. No se empalma con la cifra del MTESS para 2023, que abarca a todos los asalariados. Excluye Boquerón y Alto Paraguay. Porcentajes del archivo redondeados aquí a un decimal; número de personas en la pestaña Datos."},
    trace="lignes",
    etiquettes={"en": {"aporte_asal.Total": "Country", "aporte_asal.Urbana": "Urban areas", "aporte_asal.Rural": "Rural areas", "y": "% of wage earners"},
                "es": {"aporte_asal.Total": "Total país", "aporte_asal.Urbana": "Área urbana", "aporte_asal.Rural": "Área rural", "y": "% de los asalariados"}},
))


def _annees(fig: Figure, series) -> list[int]:
    return sorted({a for c in fig.colonnes for a in series[c.serie]})


def tableau(fig: Figure, series, langue: str) -> str:
    annees = _annees(fig, series)
    colonnes = fig.colonnes + fig.donnees
    entete = [(TRIMESTRE if fig.trace == "trimestres" else ANNEE)[langue]] + [
        c.titre[langue] for c in colonnes]
    lignes = ["| " + " | ".join(entete) + " |",
              "|---|" + "---:|" * len(colonnes)]
    for a in annees:
        cellules = [_etiquette(a, langue)] + [nombre(series[c.serie][a] * c.facteur, langue, c.decimales)
                               if a in series[c.serie] else "" for c in colonnes]
        lignes.append("| " + " | ".join(cellules) + " |")
    return "\n".join(lignes)


def graphique(fig: Figure, series, langue: str):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    bleu, orange, gris = "#1f4e79", "#c55a11", "#595959"
    annees = _annees(fig, series)
    sep = (lambda v, _p: nombre(v, langue))
    if fig.trace == "barres":
        s = series[fig.colonnes[0].serie]
        f, ax = plt.subplots(figsize=(7, 3.6))
        ax.bar(annees, [s[a] / 1000 for a in annees], color=bleu, width=0.6)
        ax.set_ylabel(fig.colonnes[0].titre[langue].replace("(persons)", "(thousands)")
                      .replace("(personas)", "(miles)"))
    elif fig.trace == "barres-groupees":
        # une grappe par année, une barre par colonne tracée
        f, ax = plt.subplots(figsize=(7, 3.6))
        n, w = len(fig.colonnes), 0.8 / len(fig.colonnes)
        for k, (c, couleur) in enumerate(zip(fig.colonnes, (bleu, orange, gris, "#9dc3e6"))):
            s = series[c.serie]
            ax.bar([a + (k - (n - 1) / 2) * w for a in annees], [s[a] * c.facteur for a in annees], width=w,
                   color=couleur, label=fig.etiquettes[langue].get(c.serie, c.titre[langue]))
        ax.set_ylabel(fig.etiquettes[langue]["y"])
        ax.legend(frameon=False, fontsize=9)
    elif fig.trace == "panneaux":
        e = fig.etiquettes[langue]
        f, axes = plt.subplots(1, 2, figsize=(9, 3.6))
        for ax, cle, (s_ips, s_cf) in zip(axes, ("cot", "pas"),
                                          (("ips.cotizantes", "cajafiscal.cotizantes"),
                                           ("ips.pasivos", "cajafiscal.pasivos"))):
            ax.plot(annees, [series[s_ips][a] / 1000 for a in annees], marker="o", color=bleu,
                    label="IPS")
            ax.plot(annees, [series[s_cf][a] / 1000 for a in annees], marker="s", color=orange,
                    label="Caja Fiscal")
            ax.set_title(e[cle], fontsize=10)
            ax.set_ylim(bottom=0)
            ax.legend(frameon=False, fontsize=9)
    elif fig.trace == "lignes":
        f, ax = plt.subplots(figsize=(7, 3.6))
        couleurs = (bleu,) if len(fig.colonnes) == 1 else (gris, bleu, orange) if len(fig.colonnes) <= 3 \
            else (bleu, bleu, orange, orange)
        styles = ("-",) * 3 if len(fig.colonnes) <= 3 else ("--", "-", "--", "-")
        for c, couleur, marque, style in zip(fig.colonnes, couleurs, ("o", "s", "^", "D"), styles):
            s = series[c.serie]
            xs = [a for a in annees if a in s]
            ax.plot(xs, [s[a] * c.facteur for a in xs], style, marker=marque, color=couleur,
                    label=fig.etiquettes[langue].get(c.serie, c.titre[langue]))
        ax.set_ylim(bottom=0)
        if max(v * c.facteur for c in fig.colonnes for v in series[c.serie].values()) < 2:  # indices (Gini…)
            sep = (lambda v, _p: nombre(v, langue, 1))
        ax.set_ylabel(fig.etiquettes[langue]["y"])
        ax.legend(frameon=False, fontsize=9)
    elif fig.trace == "trimestres":
        # périodes (année, trimestre) placées à année + (trimestre - 1) / 4 ; graduations annuelles
        f, ax = plt.subplots(figsize=(7, 3.6))
        couleurs = (bleu,) if len(fig.colonnes) == 1 else (bleu, gris, orange)
        styles = ("-", "--", ":")
        for c, couleur, style in zip(fig.colonnes, couleurs, styles):
            s = series[c.serie]
            # trimestre manquant à l'intérieur de la série : point vide (NaN), la courbe est coupée
            xs = [p for p in annees if min(s) <= p <= max(s)]
            ax.plot([a + (q - 1) / 4 for a, q in xs], [s.get(p, float("nan")) for p in xs], style, color=couleur,
                    linewidth=2 if couleur == bleu else 1.3,
                    label=fig.etiquettes[langue].get(c.serie, c.titre[langue]))
        ax.set_ylim(bottom=0)
        ax.set_ylabel(fig.etiquettes[langue]["y"])
        ax.legend(frameon=False, fontsize=9)
        annees = list(range(annees[0][0], annees[-1][0] + 1))
    elif fig.trace == "grille":
        # petits multiples : un panneau par indicateur, mêmes séries (aires) dans chaque panneau
        n = len(fig.panneaux)
        # mêmes séries dans chaque panneau (légende unique, clé = suffixe après « . ») ou groupes propres à chaque
        # panneau (légende par panneau, clé = identifiant complet) ; année absente d'une série = trou.
        propres = any(sid in fig.etiquettes[langue] for _t, ids in fig.panneaux for sid in ids)
        f, axes = plt.subplots((n + 1) // 2, 2, figsize=(9, (4.0 if propres else 3.2) * ((n + 1) // 2)))
        for k, (ax, (titre, ids)) in enumerate(zip(f.axes, fig.panneaux)):
            for sid, couleur, marque in zip(ids, (gris, bleu, orange, "#548235"), ("o", "s", "^", "D")):
                s = series[sid]
                ax.plot(annees, [s.get(a, float("nan")) for a in annees], marker=marque, color=couleur,
                        markersize=4 if propres else 6,
                        label=fig.etiquettes[langue][sid if propres else sid.split(".", 1)[1]])
            ax.set_title(titre[langue], fontsize=10)
            ax.set_ylim(bottom=0, top=fig.ymax)
            if propres:
                ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(steps=[1, 2, 5, 10]))  # légende sous le panneau, pour ne pas couvrir les courbes
                ax.legend(frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2)
            elif k == 0:
                ax.legend(frameon=False, fontsize=9, loc="lower left")
        for ax in f.axes[n:]:
            ax.set_visible(False)
        # groupes propres : graduations 1-2-5 et décimales minimales (5 et non 5.0 ; 0.5 garde la sienne)
        sep = (lambda v, _p: nombre(v, langue, (0 if abs(v - round(v)) < 1e-9 else 1) if propres
                                    else 1 if v == 0 or abs(v) >= 1 else 2))
    elif fig.trace == "paliers":
        # niveau constant d'une date d'effet à la suivante ; pas de trait à travers une lacune
        s = series[fig.colonnes[0].serie]
        connues = sorted(s)
        f, ax = plt.subplots(figsize=(7, 3.6))
        for a, b in zip(connues, connues[1:]):
            if not any(a < l < b for l in fig.lacunes):
                ax.step([a, b], [s[a], s[b]], where="post", color=bleu)
        ax.plot(connues, [s[a] for a in connues], "o", color=bleu)
        ax.set_ylim(bottom=0)
        ax.set_ylabel(fig.etiquettes[langue]["y"])
        annees = list(range(connues[0], connues[-1] + 1))
    elif fig.trace == "secteurs":
        # une ligne par secteur, de part et d'autre de zéro (soldes)
        f, ax = plt.subplots(figsize=(7, 4))
        palette = (gris, "#7f7f7f", bleu, "#9dc3e6", orange, "#843c0c")
        styles = ("-", ":", "-", ":", "-", "-")
        for c, couleur, style in zip(fig.colonnes, palette, styles):
            s = series[c.serie]
            ax.plot(annees, [s[a] * c.facteur for a in annees], style, color=couleur, linewidth=1.8,
                    label=c.titre[langue])
        ax.axhline(0, color="black", linewidth=0.8)
        ax.set_ylabel(fig.etiquettes[langue]["y"])
        ax.legend(frameon=False, fontsize=8, loc="lower left", ncol=2)
    else:  # soldes
        e = fig.etiquettes[langue]
        civ = [series["cajafiscal.saldo_civil"][a] for a in annees]
        nc = [series["cajafiscal.saldo_no_civil"][a] for a in annees]
        tot = [series["cajafiscal.saldo"][a] for a in annees]
        f, ax = plt.subplots(figsize=(7, 3.6))
        w = 0.35
        ax.bar([a - w / 2 for a in annees], civ, width=w, color=bleu, label=e["civil"])
        ax.bar([a + w / 2 for a in annees], nc, width=w, color=orange, label=e["nc"])
        ax.plot(annees, tot, marker="o", color=gris, label=e["tot"])
        ax.axhline(0, color="black", linewidth=0.8)
        ax.set_ylabel(e["y"])
        ax.legend(frameon=False, fontsize=9, loc="lower left")
    for ax in f.axes:
        pas = 1 if len(annees) <= (8 if fig.trace == "grille" else 12) else 2 if len(annees) <= 24 else 5
        ax.set_xticks([a for a in annees if (a - annees[0]) % pas == 0] if pas < 5 else [a for a in annees if a % 5 == 0])
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(sep))
        ax.spines[["top", "right"]].set_visible(False)
    f.tight_layout()
    tampon = io.BytesIO()
    f.savefig(tampon, format="png", dpi=110, metadata={"Software": None})
    plt.close(f)
    return tampon.getvalue()


def bloc(fig: Figure, series, langue: str) -> str:
    g, d = ONGLETS[langue]
    return "\n".join([
        f"<!-- Engendré par reperes_paraguay.figures_poids depuis {fig.csv} ; ne pas éditer. -->",
        "", "::: {.panel-tabset}", "", f"## {g}", "",
        f"![{fig.titre[langue]}](_gen/{fig.nom}.png){{#fig-{fig.slug}}}", "",
        f"## {d}", "", tableau(fig, series, langue), "", ":::", "",
        f"{SOURCE[langue]}: {fig.source[langue]}", "",
        f"{NOTE[langue]}: {fig.note[langue]}", "",
    ])


def _ecrire(chemin: Path, contenu: bytes) -> bool:
    if chemin.exists() and chemin.read_bytes() == contenu:
        return False
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_bytes(contenu)
    return True


def engendrer(racine: Path) -> list[Path]:
    ecrits = []
    for fig in FIGURES:
        series = series_figure(fig, racine)
        for langue in LANGUES:
            dossier = racine / "site" / langue / fig.volume
            for chemin, contenu in (
                (dossier / "_gen" / f"{fig.nom}.png", graphique(fig, series, langue)),
                (dossier / "_gen" / f"{fig.nom}.md", bloc(fig, series, langue).encode()),
            ):
                if _ecrire(chemin, contenu):
                    ecrits.append(chemin)
    return ecrits


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--racine", type=Path, default=Path("."))
    a = p.parse_args(argv)
    ecrits = engendrer(a.racine)
    print(f"figures_poids : {len(ecrits)} fichier(s) écrit(s)")
    for c in ecrits:
        print(f"  {c}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

