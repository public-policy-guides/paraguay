"""Figures « Ce que pèse … » des présentations de volume, en blocs Markdown statiques.

Les valeurs sont lues dans ``data/series/securite-sociale.csv`` (relevées sur pièce, jamais calculées
ici) ; pour chaque figure et chaque langue, la commande écrit :

- ``site/<l>/<volume>/_gen/poids-<slug>.png`` : le graphique (dans `_gen/`, versionné, pas `_fig/` ignoré) ;
- ``site/<l>/<volume>/_gen/poids-<slug>.md`` : le bloc à onglets (graphique, données), la ligne
  Source et la note de lecture, que le ``index.qmd`` inclut par ``{{< include _gen/poids-<slug>.md >}}``.

Aucun noyau Jupyter au rendu (comme ``socle-engendrer``) ; un fichier n'est réécrit que s'il change.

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
    if fig.prix_de is None:
        return series
    ipc = lire_series(racine / CSV_MACRO)["bcp.ipc_1980"]
    for c in fig.colonnes:
        series[c.serie] = {a: v * ipc[fig.prix_de] / ipc[a] for a, v in series[c.serie].items()}
    return series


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
                    "from those published by the IPS. The revenue those contributions yield is not "
                    "shown: no series of it has been read in a primary source for this edition.",
              "es": "personas con al menos un aporte, stock de diciembre de cada año, a partir de los "
                    "registros administrativos del IPS armonizados por el MTESS; las cifras pueden "
                    "diferir de las que publica el IPS. No se muestra lo que recaudan esos aportes: "
                    "ninguna serie se ha leído en una fuente primaria para esta edición."},
        trace="barres",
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
        note={"en": 'household-survey family (INE, EPHC, annual); share of the population living in households whose income per person is below the total (which includes the extremely poor) line, on the weights revised in 2025. Excluding Boquerón and Alto Paraguay, indigenous communities and collective dwellings. Estimates rounded to one decimal, as published; the rates published for years before 2022 are not on these weights and are not joined to this series.',
              "es": 'familia de las encuestas de hogares (INE, EPHC, anual); proporción de la población que vive en hogares cuyo ingreso per cápita es inferior a la línea de pobreza total (que incluye a los pobres extremos), con los factores de expansión revisados en 2025. Excluidos Boquerón y Alto Paraguay, las comunidades indígenas y las viviendas colectivas. Estimaciones redondeadas a un decimal, como se publican; las tasas publicadas para los años anteriores a 2022 no tienen estos factores y no se empalman con esta serie.'},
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
        note={"en": 'household-survey family (INE, EPHC, annual); share of the population living in households whose income per person is below the extreme line, on the weights revised in 2025. Excluding Boquerón and Alto Paraguay, indigenous communities and collective dwellings. Estimates rounded to one decimal, as published; the rates published for years before 2022 are not on these weights and are not joined to this series.',
              "es": 'familia de las encuestas de hogares (INE, EPHC, anual); proporción de la población que vive en hogares cuyo ingreso per cápita es inferior a la línea de pobreza extrema, con los factores de expansión revisados en 2025. Excluidos Boquerón y Alto Paraguay, las comunidades indígenas y las viviendas colectivas. Estimaciones redondeadas a un decimal, como se publican; las tasas publicadas para los años anteriores a 2022 no tienen estos factores y no se empalman con esta serie.'},
        trace="lignes",
        etiquettes={"en": {"pobreza.extrema": "Country", "pobreza.extrema_urbana": "Urban",
                           "pobreza.extrema_rural": "Rural", "y": "% of population"},
                    "es": {"pobreza.extrema": "Total país", "pobreza.extrema_urbana": "Urbana",
                           "pobreza.extrema_rural": "Rural", "y": "% de la población"}},
    ),
    Figure(
        slug="sml-nominal", volume="marche_travail", csv=CSV_SML, prefixe="",
        titre={"en": 'Legal minimum wage for "actividades diversas no especificadas", monthly, '
                     'November 2016 - July 2026 (guaraníes, current prices)',
               "es": 'Salario mínimo legal para «actividades diversas no especificadas», mensual, '
                     'noviembre de 2016 - julio de 2026 (guaraníes, precios corrientes)'},
        colonnes=[
            Colonne("sml.mensual", {"en": "Monthly (guaraníes)", "es": "Mensual (guaraníes)"}),
            Colonne("sml.jornal", {"en": "Daily, jornal (guaraníes)", "es": "Diario, jornal (guaraníes)"}),
        ],
        source={"en": "MTESS record of the minimum wage for 2016-2022 [@mtess_sml_historial_oficio]; "
                      "MTESS report for 2023 [@mtess_reporte_tecnico_2_2024, p. 7]; decrees for 2025 "
                      "and 2026 [@decreto4122_2025, art. 2; @decreto6225_2026, art. 2].",
                "es": "Registro del MTESS del salario mínimo para 2016-2022 [@mtess_sml_historial_oficio]; "
                      "informe del MTESS para 2023 [@mtess_reporte_tecnico_2_2024, p. 7]; decretos para "
                      "2025 y 2026 [@decreto4122_2025, art. 2; @decreto6225_2026, art. 2]."},
        note={"en": "family of texts and administrative records; amounts in current guaraníes, by year of "
                    "the date of effect (November in 2016, 1 July from 2017). Each amount applies until the "
                    "next adjustment; there was none in 2020. The amount of July 2024 is not established "
                    "from an official text, hence the break in the line between 2023 and 2025; the daily "
                    "amount of 2023 has not been read. Amounts before 2016 are not shown.",
              "es": "familia de los textos y registros administrativos; montos en guaraníes corrientes, por "
                    "año de la fecha de vigencia (noviembre en 2016, 1 de julio desde 2017). Cada monto rige "
                    "hasta el reajuste siguiente; no lo hubo en 2020. El monto de julio de 2024 no está "
                    "establecido a partir de un texto oficial, de ahí el corte de la línea entre 2023 y "
                    "2025; el monto diario de 2023 no se ha leído. No se muestran los montos anteriores "
                    "a 2016."},
        trace="paliers",
        lacunes=(2024,),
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
        source={"en": "Dirección Nacional de Ingresos Tributarios, Asesoría Económica, *Presión tributaria 2009-2020* [@dnit-presion-tributaria-2009-2020].",
                "es": "Dirección Nacional de Ingresos Tributarios, Asesoría Económica, *Presión tributaria 2009-2020* [@dnit-presion-tributaria-2009-2020]."},
        note={"en": "budgetary family (numerator: collection of the tax administration and of customs); denominator: GDP of the BCP, base year 2014, as known on 22 January 2021 (preliminary). Ratios as published. This series does not join that of @fig-macro-presion: its numerator covers customs and its GDP is an earlier vintage.",
              "es": "familia presupuestaria (numerador: recaudación de la administración tributaria y de aduanas); denominador: PIB del BCP, año base 2014, al 22 de enero de 2021 (preliminar). Cocientes tal como se publican. Esta serie no se empalma con la de @fig-macro-presion: su numerador incluye las aduanas y su PIB es de una versión anterior."},
        trace="lignes",
        etiquettes={"en": {"dnit.presion": "Tax burden (SET and DNA)", "y": "% of GDP"},
                    "es": {"dnit.presion": "Presión tributaria (SET y DNA)", "y": "% del PIB"}},
    ),
    Figure(
        slug="macro-iva", volume="cadre", csv=CSV_MACRO, prefixe="",
        titre={"en": "IVA revenue of the central administration, Paraguay, 2003-2025 (% of GDP, MEFP 2001 basis, GDP base year 2014)",
               "es": "Recaudación del IVA de la Administración Central, Paraguay, 2003-2025 (% del PIB, base MEFP 2001, PIB año base 2014)"},
        colonnes=[Colonne("mefp.iva_pib", {"en": "IVA (% of GDP)", "es": "IVA (% del PIB)"}, 2)],
        source={"en": "Ministerio de Economía y Finanzas, *MEFP 2001 Administración Central 2003-2025, serie anual*, line “Impuestos sobre el valor agregado”, sheet “% PIB” [@mef-mefp2001-administracion-central-2003-2025].",
                "es": "Ministerio de Economía y Finanzas, *MEFP 2001 Administración Central 2003-2025, serie anual*, línea «Impuestos sobre el valor agregado», hoja «% PIB» [@mef-mefp2001-administracion-central-2003-2025]."},
        note={"en": "budgetary family (accounting revenue of the central administration, SICO); denominator: nominal GDP of the BCP, base year 2014, without backcasting (@sec-macro-pib). Ratios as published by the MEF, rounded to two decimals. The DNIT series (@tbl-macro-iva) is not drawn here.",
              "es": "familia presupuestaria (ingresos contables de la Administración Central, SICO); denominador: PIB nominal del BCP, año base 2014, sin retropolación (@sec-macro-pib). Cocientes tal como los publica el MEF, redondeados a dos decimales. La serie de la DNIT (@tbl-macro-iva) no se traza aquí."},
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
        source={"en": "Ministerio de Trabajo, Empleo y Seguridad Social, *Boletín Estadístico de Seguridad Social 2025*, Cuadros 67 and 68 [@mtess_bess_2025, p. 122].",
                "es": "Ministerio de Trabajo, Empleo y Seguridad Social, *Boletín Estadístico de Seguridad Social 2025*, cuadros 67 y 68 [@mtess_bess_2025, p. 122]."},
        note={"en": "administrative records of seven of the eight public pension funds (IPS, Caja Fiscal, ANDE, Bancaria, Ferroviaria, CAJUBI, Municipal), harmonised by the MTESS; December of each year; totals as published. The CAJUBI is missing from the 2022 totals (empty cell in the source).",
              "es": "registros administrativos de siete de las ocho cajas previsionales públicas (IPS, Caja Fiscal, ANDE, Bancaria, Ferroviaria, CAJUBI, Municipal), armonizados por el MTESS; diciembre de cada año; totales tal como se publican. La CAJUBI falta en los totales de 2022 (casilla vacía en la fuente)."},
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

def _annees(fig: Figure, series) -> list[int]:
    return sorted({a for c in fig.colonnes for a in series[c.serie]})


def tableau(fig: Figure, series, langue: str) -> str:
    annees = _annees(fig, series)
    entete = [(TRIMESTRE if fig.trace == "trimestres" else ANNEE)[langue]] + [
        c.titre[langue] for c in fig.colonnes]
    lignes = ["| " + " | ".join(entete) + " |",
              "|---|" + "---:|" * len(fig.colonnes)]
    for a in annees:
        cellules = [_etiquette(a, langue)] + [nombre(series[c.serie][a] * c.facteur, langue, c.decimales)
                               if a in series[c.serie] else "" for c in fig.colonnes]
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
        couleurs = (bleu,) if len(fig.colonnes) == 1 else (gris, bleu, orange)
        for c, couleur, marque in zip(fig.colonnes, couleurs, ("o", "s", "^")):
            s = series[c.serie]
            xs = [a for a in annees if a in s]
            ax.plot(xs, [s[a] * c.facteur for a in xs], marker=marque, color=couleur,
                    label=fig.etiquettes[langue].get(c.serie, c.titre[langue]))
        ax.set_ylim(bottom=0)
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
        f, axes = plt.subplots((n + 1) // 2, 2, figsize=(9, 3.2 * ((n + 1) // 2)))
        for k, (ax, (titre, ids)) in enumerate(zip(f.axes, fig.panneaux)):
            for sid, couleur, marque in zip(ids, (gris, bleu, orange), ("o", "s", "^")):
                s = series[sid]
                ax.plot(annees, [s[a] for a in annees], marker=marque, color=couleur,
                        label=fig.etiquettes[langue][sid.split(".", 1)[1]])
            ax.set_title(titre[langue], fontsize=10)
            ax.set_ylim(bottom=0)
            if k == 0:
                ax.legend(frameon=False, fontsize=9, loc="lower left")
        sep = (lambda v, _p: nombre(v, langue, 1 if v == 0 or abs(v) >= 1 else 2))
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
        pas = 1 if len(annees) <= 12 else 2 if len(annees) <= 24 else 5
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
