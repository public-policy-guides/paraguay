// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "administracion-central": {
  "autre": "Administración Central",
  "definition": "Institutional scope of the MEF's budgetary series: the central government's own accounts, narrower than general government and the public sector as a whole.",
  "source": "MEFP 2001 Administración Central 2003-2025, serie anual (Serie, % PIB, % Var.)",
  "terme": "Central administration (Administración Central)"
 },
 "almuerzo-escolar": {
  "autre": "Almuerzo escolar",
  "definition": "Meal served to schoolchildren under the Hambre Cero programme; the INE values it and imputes it to the income of the households whose children receive it.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 6",
  "terme": "School lunch"
 },
 "brecha-pobreza": {
  "autre": "Brecha de la pobreza (intensidad)",
  "definition": "Difference between the average income of the poor and the total poverty line, as a proportion of the line: the share of the cost of the basic consumption basket that a poor household, on average, does not cover with its income. It says how poor the poor are.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), pp. 17, 27",
  "terme": "Poverty gap"
 },
 "caja-fiscal": {
  "autre": "Caja Fiscal",
  "definition": "Pension system for public servants — civil administration, teachers, university teaching staff, judges, the armed forces and the police — administered by the Ministry of Economy and Finance and reformed by Ley 2345/2003 and Ley 7633/2026.",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal)",
  "terme": "Caja Fiscal (public-sector pension system)"
 },
 "canasta-basica": {
  "autre": "Canasta básica de consumo",
  "definition": "Basket of goods and services whose cost gives the poverty line; the food part gives the extreme poverty line.",
  "terme": "Basic consumption basket"
 },
 "canasta-basica-de-alimentos": {
  "acronyme": "CBA",
  "autre": "Canasta Básica de Alimentos (CBA)",
  "definition": "Food part of the basic consumption basket, whose calorie and protein content meets minimum nutritional requirements; its cost is the extreme poverty line.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), pp. 5-6",
  "terme": "Basic food basket"
 },
 "comite-tecnico-interinstitucional-de-pobreza": {
  "autre": "Comité Técnico Interinstitucional de Pobreza",
  "definition": "Body that brings together representatives of public institutions, international agencies and expert researchers on poverty, set up in 2009 and still in place; the National Institute of Statistics agrees with it the method of measuring monetary poverty (INE, 2025).",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), pp. 4 y 7",
  "terme": "Interinstitutional Technical Poverty Committee"
 },
 "cotizante-activo": {
  "autre": "Cotizante activo",
  "definition": "In the MTESS statistical bulletin, a person with at least one wage declared in December, or failing that in October or November.",
  "source": "Boletín Estadístico de Seguridad Social 2025",
  "terme": "Active contributor (cotizante activo)"
 },
 "deficit-actuarial": {
  "autre": "Déficit actuarial",
  "definition": "In the MEF's evaluation of the Caja Fiscal, the mathematical reserves less future contributions and accumulated surpluses, in US dollars.",
  "source": "Informe de Evaluación Actuarial del Sistema de Jubilaciones y Pensiones del Sector Público de la República del Paraguay",
  "terme": "Actuarial deficit"
 },
 "desviacion-logaritmica-media": {
  "autre": "Desviación logarítmica media",
  "definition": "Inequality measure of the generalised entropy family, equal to zero for an equal distribution of income and rising, without upper bound, with inequality.",
  "source": "Desigualdad de ingresos 2022-2025 (díptico)",
  "terme": "Mean log deviation"
 },
 "dna": {
  "acronyme": "DNA",
  "autre": "Dirección Nacional de Aduanas",
  "definition": "Customs administration, absorbed in 2023 by the DNIT, where it is now the Gerencia General de Aduanas.",
  "source": "Ley N° 7143 Que crea la Dirección Nacional de Ingresos Tributarios, arts. 5 y 23",
  "terme": "National Directorate of Customs"
 },
 "dnit": {
  "acronyme": "DNIT",
  "autre": "Dirección Nacional de Ingresos Tributarios",
  "definition": "Paraguay's tax and customs administration, created by Ley 7143/2023 as an autonomous public body (art. 1). It took over the Subsecretaría de Estado de Tributación (SET) and the customs directorate, now its Gerencia General de Impuestos Internos and Gerencia General de Aduanas (arts. 5 and 23); in force from August 2023 (Decreto 82/2023).",
  "source": "Ley N° 7143 Que crea la Dirección Nacional de Ingresos Tributarios, arts. 1 y 23",
  "terme": "National Directorate of Tax Revenue (DNIT)"
 },
 "eigcv": {
  "acronyme": "EIGCV",
  "autre": "Encuesta de Ingresos y Gastos y de Condiciones de Vida (EIGCV)",
  "definition": "Survey of 2011/2012 from which the content of the baskets that define the poverty lines is drawn; its method has not been read here.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 5",
  "terme": "Income and expenditure and living conditions survey (EIGCV)"
 },
 "ephc": {
  "acronyme": "EPHC",
  "autre": "Encuesta Permanente de Hogares Continua (EPHC)",
  "definition": "Household survey of the National Institute of Statistics, carried out from January to December, from which the official poverty rates are computed.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 3",
  "terme": "Continuous Permanent Household Survey (EPHC)"
 },
 "hambre-cero": {
  "autre": "Hambre Cero",
  "definition": "School feeding programme \"Hambre Cero en Nuestras Escuelas\", financed by the National School Feeding Fund created by Ley 7264/2024; Decreto 1584/2024 extends it to all pupils enrolled in early, basic and secondary education in public or subsidised private schools, for every day of the school year.",
  "source": "Decreto N° 1584 por el cual se reglamenta la Ley N° 7264/2024 (Hambre Cero en Nuestras Escuelas y Sistema Educativo), arts. 3-4",
  "terme": "Zero Hunger"
 },
 "icv": {
  "acronyme": "ICV",
  "autre": "Índice de Calidad de Vida",
  "definition": "Instrument that ranks the households with potential beneficiaries of the older-adult pension by the quality of life reached by their members (economic vulnerability) and by the non-economic vulnerability of the older adults, from the application of the Ficha Hogar; the official name of this version is Quality of Life Index – Older Adults (ICV-AM) (Decreto 3816/2020). An index of the same name, computed from the household form, also selected Tekoporã households in 2015 (Ministerio de Hacienda, Tekoporã evaluation, 2015, p. 6).",
  "source": "Decreto N° 3816/2020 por el cual se reglamenta la Ley N° 6381/2020, «Que modifica y amplía la Ley N° 3728/2009, que establece el derecho a la pensión alimentaria para las personas adultas mayores en situación de pobreza», reglamento, § III (definiciones) y VI (selección)",
  "terme": "Quality of Life Index (ICV)"
 },
 "indice-de-gini": {
  "autre": "Índice de Gini",
  "definition": "Measure of income inequality, equal to 0 when all incomes are equal and 1 when a single person receives all income.",
  "terme": "Gini index"
 },
 "ingreso-per-capita": {
  "autre": "Ingreso per cápita",
  "definition": "Sum of all household income minus tax paid, divided by the number of persons usually resident in the household, excluding live-in domestic employees.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 32",
  "terme": "Per capita income"
 },
 "ips": {
  "acronyme": "IPS",
  "autre": "Instituto de Previsión Social",
  "definition": "Public body that runs compulsory social insurance for private-sector employees: health and maternity cover and, through its pension fund, retirement, disability and survivors' pensions.",
  "source": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, art. 2",
  "terme": "Social Insurance Institute (IPS)"
 },
 "irp": {
  "acronyme": "IRP",
  "autre": "Impuesto a la Renta Personal",
  "definition": "Annual tax on the income of individuals (Ley 6380/2019, art. 47), settled separately for two categories: income from personal services (IRP-RSP) and income and gains from capital (IRP-RGC).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 47",
  "terme": "Personal income tax"
 },
 "iva": {
  "acronyme": "IVA",
  "autre": "Impuesto al Valor Agregado",
  "definition": "Tax on the sale of goods, on services other than salaried personal services, and on imports (art. 80); general rate 10 %, reduced rate 5 % (art. 90). Created by Ley 125/1991.",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, arts. 80-106",
  "terme": "Value added tax"
 },
 "jubilado-pensionado": {
  "autre": "Jubilado y pensionado",
  "definition": "In the MTESS statistical bulletin, a person receiving a retirement or survivor pension, counted in the month of December.",
  "source": "Boletín Estadístico de Seguridad Social 2025",
  "terme": "Retiree and pensioner (jubilado, pensionado)"
 },
 "linea-de-pobreza": {
  "acronyme": "LPT",
  "autre": "Línea de Pobreza Total (LPT)",
  "definition": "Monthly income per person needed to buy the basic consumption basket, set separately for urban and rural areas.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 5",
  "terme": "Poverty line (total, LPT)"
 },
 "linea-de-pobreza-extrema": {
  "acronyme": "LPE",
  "autre": "Línea de Pobreza Extrema (LPE)",
  "definition": "Monthly cost per person of the basic food basket; a person whose household income is below it is counted as extremely poor.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 5",
  "terme": "Extreme poverty line (LPE)"
 },
 "mds": {
  "acronyme": "MDS",
  "autre": "Ministerio de Desarrollo Social",
  "definition": "Ministry in charge of the universal pension for older persons and of the Tekoporã programme, created in 2018 by raising the Social Action Secretariat to ministerial rank (Ley 6137/2018).",
  "source": "Ley N° 6137 que eleva al rango de Ministerio a la Secretaría de Acción Social y pasa a denominarse Ministerio de Desarrollo Social",
  "terme": "Ministry of Social Development (MDS)"
 },
 "mefp2001": {
  "acronyme": "MEFP 2001",
  "autre": "Manual de Estadísticas de Finanzas Públicas 2001",
  "definition": "IMF manual (2001) according to which the MEF presents the annual series of the central administration for 2003-2025, with amounts, shares of GDP and annual changes.",
  "source": "MEFP 2001 Administración Central 2003-2025, serie anual (Serie, % PIB, % Var.)",
  "terme": "Government Finance Statistics Manual 2001"
 },
 "pib-base-2014": {
  "autre": "PIB año base 2014",
  "definition": "Nominal gross domestic product of the Banco Central del Paraguay, with 2014 as base year, used as denominator of every ratio to GDP in the guide.",
  "source": "Presión tributaria 2009-2020 (PIB año base 2014)",
  "terme": "GDP, base year 2014"
 },
 "pobreza-monetaria": {
  "autre": "Pobreza monetaria (total y extrema)",
  "definition": "Share of the population whose income is below the poverty line; extreme poverty uses the food basket as the line (National Institute of Statistics, household survey).",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 5",
  "terme": "Monetary poverty"
 },
 "presion-tributaria": {
  "autre": "Presión tributaria",
  "definition": "Tax revenue collected by the tax administration and customs as a share of GDP; it excludes social security contributions and so differs from the OECD's tax-to-GDP ratio.",
  "source": "Presión tributaria 2009-2020 (PIB año base 2014)",
  "terme": "Tax burden (presión tributaria)"
 },
 "programa-civil": {
  "autre": "Programa Civil",
  "definition": "Civil part of the Caja Fiscal, evaluated separately from the non-civil programme, which covers the police and the armed forces.",
  "source": "Informe de Evaluación Actuarial del Sistema de Jubilaciones y Pensiones del Sector Público de la República del Paraguay",
  "terme": "Civil programme (Programa Civil)"
 },
 "razon-p90-p10": {
  "autre": "Razón P90/P10",
  "definition": "Ratio of the upper limit of the ninth income decile to that of the first: the income of the rich as a multiple of that of the poor. It compares only the two ends of the distribution.",
  "source": "Desigualdad de ingresos 2022-2025 (díptico)",
  "terme": "P90/P10 ratio"
 },
 "severidad-pobreza": {
  "autre": "Severidad de la pobreza",
  "definition": "Poverty measure that gives greater weight to the relative distances of the poorest from the line; the INE reads it as a measure of the inequality of income among the poor.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), pp. 19, 27",
  "terme": "Poverty severity"
 },
 "sico": {
  "acronyme": "SICO",
  "autre": "Sistema Integrado de Contabilidad",
  "definition": "The government's integrated accounting system, whose records feed the revenue published in the SITUFIN reports.",
  "source": "Informe SITUFIN diciembre 2025",
  "terme": "Integrated Accounting System"
 },
 "situfin": {
  "acronyme": "SITUFIN",
  "autre": "Informe de Situación Financiera de la Administración Central",
  "definition": "Report of the Ministry of Economy and Finance on the financial situation of the central administration, drawn from the SICO accounting records; published monthly, and as a long series for 1980-2022.",
  "source": "Informe SITUFIN diciembre 2025",
  "terme": "SITUFIN (financial situation report of the central administration)"
 },
 "tekopora": {
  "autre": "Tekoporã",
  "definition": "Conditional cash transfer programme of the Ministry of Social Development for families in poverty and extreme poverty, running since 2005 according to CEPAL and under Ley 4087/2011 since 2011; known in its present form as Tekoporã Mbarete.",
  "source": "Tekoporã – Programas",
  "terme": "Tekoporã (Tekoporã Mbarete)"
 }
}
;
// <<< glossaire-json
(function () {
  if (document.getElementById("glossaire-infobulles")) return;
  const bloc = document.createElement("script");
  bloc.type = "application/json";
  bloc.id = "glossaire-infobulles";
  bloc.textContent = JSON.stringify(SOCLE_GLOSSAIRE);
  document.head.appendChild(bloc);
})();
