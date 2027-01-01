// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "administracion-central": {
  "autre": "Central administration (Administración Central)",
  "definition": "Ámbito institucional de las series presupuestarias del MEF, más estrecho que el Gobierno General y el Sector Público en su conjunto.",
  "source": "MEFP 2001 Administración Central 2003-2025, serie anual (Serie, % PIB, % Var.)",
  "terme": "Administración Central"
 },
 "almuerzo-escolar": {
  "autre": "School lunch",
  "definition": "Comida servida a los escolares en el marco del programa Hambre Cero; el INE la valora y la imputa al ingreso de los hogares cuyos hijos la reciben.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 6",
  "terme": "Almuerzo escolar"
 },
 "brecha-pobreza": {
  "autre": "Poverty gap",
  "definition": "Diferencia entre el ingreso promedio de los pobres y la línea de pobreza total, en proporción de la línea: el porcentaje del valor de la canasta básica de consumo que en promedio un hogar pobre no logra cubrir con sus ingresos. Indica qué tan pobres son los pobres.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), pp. 17, 27",
  "terme": "Brecha de la pobreza (intensidad)"
 },
 "caja-fiscal": {
  "autre": "Caja Fiscal (public-sector pension system)",
  "definition": "Sistema de jubilaciones y pensiones del sector público —administración civil, docentes, docentes universitarios, magistrados, fuerzas armadas y policía—, administrado por el Ministerio de Economía y Finanzas y reformado por la Ley 2345/2003 y la Ley 7633/2026.",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal)",
  "terme": "Caja Fiscal"
 },
 "canasta-basica": {
  "autre": "Basic consumption basket",
  "definition": "Conjunto de bienes y servicios cuyo costo da la línea de pobreza; la parte alimentaria da la línea de pobreza extrema.",
  "terme": "Canasta básica de consumo"
 },
 "canasta-basica-de-alimentos": {
  "acronyme": "CBA",
  "autre": "Basic food basket",
  "definition": "Parte alimentaria de la canasta básica de consumo, cuyo contenido calórico y proteico satisface los requerimientos nutricionales mínimos; su costo es la Línea de Pobreza Extrema.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), pp. 5-6",
  "terme": "Canasta Básica de Alimentos (CBA)"
 },
 "comite-tecnico-interinstitucional-de-pobreza": {
  "autre": "Interinstitutional Technical Poverty Committee",
  "definition": "Instancia conformada en 2009 por representantes de instituciones públicas, agencias internacionales e investigadores expertos en pobreza, con la cual el INE consensúa la metodología de medición de la pobreza monetaria (INE, 2025).",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), pp. 4 y 7",
  "terme": "Comité Técnico Interinstitucional de Pobreza"
 },
 "cotizante-activo": {
  "autre": "Active contributor (cotizante activo)",
  "definition": "En el Boletín Estadístico de Seguridad Social, persona con al menos un salario declarado en diciembre o, en su defecto, en octubre o noviembre.",
  "source": "Boletín Estadístico de Seguridad Social 2025",
  "terme": "Cotizante activo"
 },
 "deficit-actuarial": {
  "autre": "Actuarial deficit",
  "definition": "En la evaluación actuarial del MEF sobre la Caja Fiscal, las reservas matemáticas menos los aportes futuros y los superávits acumulados, en dólares estadounidenses.",
  "source": "Informe de Evaluación Actuarial del Sistema de Jubilaciones y Pensiones del Sector Público de la República del Paraguay",
  "terme": "Déficit actuarial"
 },
 "desviacion-logaritmica-media": {
  "autre": "Mean log deviation",
  "definition": "Medida de desigualdad de la familia de entropía generalizada, que vale cero para una distribución equitativa del ingreso y crece, sin límite superior, con la desigualdad.",
  "source": "Desigualdad de ingresos 2022-2025 (díptico)",
  "terme": "Desviación logarítmica media"
 },
 "dna": {
  "acronyme": "DNA",
  "autre": "National Directorate of Customs",
  "definition": "Administración aduanera, absorbida en 2023 por la DNIT, donde es hoy la Gerencia General de Aduanas.",
  "source": "Ley N° 7143 Que crea la Dirección Nacional de Ingresos Tributarios, arts. 5 y 23",
  "terme": "Dirección Nacional de Aduanas"
 },
 "dnit": {
  "acronyme": "DNIT",
  "autre": "National Directorate of Tax Revenue (DNIT)",
  "definition": "Administración tributaria y aduanera del Paraguay, creada por la Ley 7143/2023 como ente autárquico y autónomo (art. 1). Absorbe la Subsecretaría de Estado de Tributación (SET) y la Dirección Nacional de Aduanas, hoy Gerencia General de Impuestos Internos y Gerencia General de Aduanas (arts. 5 y 23); vigente desde agosto de 2023 (Decreto 82/2023).",
  "source": "Ley N° 7143 Que crea la Dirección Nacional de Ingresos Tributarios, arts. 1 y 23",
  "terme": "Dirección Nacional de Ingresos Tributarios"
 },
 "eigcv": {
  "acronyme": "EIGCV",
  "autre": "Income and expenditure and living conditions survey (EIGCV)",
  "definition": "Encuesta de 2011/2012 de la que proviene el contenido de las canastas que definen las líneas de pobreza; su metodología no ha sido releída aquí.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 5",
  "terme": "Encuesta de Ingresos y Gastos y de Condiciones de Vida (EIGCV)"
 },
 "ephc": {
  "acronyme": "EPHC",
  "autre": "Continuous Permanent Household Survey (EPHC)",
  "definition": "Encuesta de hogares del Instituto Nacional de Estadística, realizada de enero a diciembre, de la que se calculan las tasas oficiales de pobreza.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 3",
  "terme": "Encuesta Permanente de Hogares Continua (EPHC)"
 },
 "hambre-cero": {
  "autre": "Zero Hunger",
  "definition": "Programa de alimentación escolar «Hambre Cero en Nuestras Escuelas», financiado por el Fondo Nacional de Alimentación Escolar creado por la Ley 7264/2024; el Decreto 1584/2024 lo extiende a todos los estudiantes matriculados en educación inicial, escolar básica y media, en instituciones del sector público o privado subvencionado, todos los días del año lectivo.",
  "source": "Decreto N° 1584 por el cual se reglamenta la Ley N° 7264/2024 (Hambre Cero en Nuestras Escuelas y Sistema Educativo), arts. 3-4",
  "terme": "Hambre Cero"
 },
 "icv": {
  "acronyme": "ICV",
  "autre": "Quality of Life Index (ICV)",
  "definition": "Instrumento que ordena los hogares con potenciales beneficiarios de la pensión alimentaria de las personas adultas mayores según la calidad de vida de sus integrantes (vulnerabilidad económica) y la vulnerabilidad no económica de las personas adultas mayores, a partir de la aplicación de la Ficha Hogar; en el decreto se llama Índice de Calidad de Vida – Adultos Mayores (ICV-AM) (Decreto 3816/2020). Un índice del mismo nombre, calculado a partir de la ficha-hogar, seleccionaba también a los hogares de Tekoporã en 2015 (Ministerio de Hacienda, evaluación de Tekoporã, 2015, p. 6).",
  "source": "Decreto N° 3816/2020 por el cual se reglamenta la Ley N° 6381/2020, «Que modifica y amplía la Ley N° 3728/2009, que establece el derecho a la pensión alimentaria para las personas adultas mayores en situación de pobreza», reglamento, § III (definiciones) y VI (selección)",
  "terme": "Índice de Calidad de Vida"
 },
 "indice-de-gini": {
  "autre": "Gini index",
  "definition": "Medida de la desigualdad de ingresos, igual a 0 cuando todos los ingresos son iguales y a 1 cuando una sola persona recibe todo el ingreso.",
  "terme": "Índice de Gini"
 },
 "ingreso-per-capita": {
  "autre": "Per capita income",
  "definition": "Suma de todos los ingresos del hogar menos el gasto por impuesto, dividida por la cantidad de personas que residen habitualmente en el hogar, a excepción del servicio doméstico sin retiro.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 32",
  "terme": "Ingreso per cápita"
 },
 "ips": {
  "acronyme": "IPS",
  "autre": "Social Insurance Institute (IPS)",
  "definition": "Ente que administra el seguro social obligatorio de los trabajadores del sector privado: salud, maternidad y, mediante su fondo de jubilaciones y pensiones, jubilaciones, invalidez y pensiones de sobrevivientes.",
  "source": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, art. 2",
  "terme": "Instituto de Previsión Social"
 },
 "irp": {
  "acronyme": "IRP",
  "autre": "Personal income tax",
  "definition": "Impuesto anual sobre las rentas de las personas físicas (Ley 6380/2019, art. 47), que se liquida por separado en dos categorías: rentas de servicios personales (IRP-RSP) y rentas y ganancias del capital (IRP-RGC).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 47",
  "terme": "Impuesto a la Renta Personal"
 },
 "iva": {
  "acronyme": "IVA",
  "autre": "Value added tax",
  "definition": "Impuesto que grava la enajenación de bienes, la prestación de servicios, excluidos los personales en relación de dependencia, y la importación de bienes (art. 80); tasa general del 10 % y tasa del 5 % (art. 90). Creado por la Ley 125/1991.",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, arts. 80-106",
  "terme": "Impuesto al Valor Agregado"
 },
 "jubilado-pensionado": {
  "autre": "Retiree and pensioner (jubilado, pensionado)",
  "definition": "En el Boletín Estadístico de Seguridad Social, persona que percibe una jubilación o una pensión, contada en el mes de diciembre.",
  "source": "Boletín Estadístico de Seguridad Social 2025",
  "terme": "Jubilado y pensionado"
 },
 "linea-de-pobreza": {
  "acronyme": "LPT",
  "autre": "Poverty line (total, LPT)",
  "definition": "Ingreso mensual por persona necesario para comprar la canasta básica de consumo, fijado por separado para áreas urbanas y rurales.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 5",
  "terme": "Línea de Pobreza Total (LPT)"
 },
 "linea-de-pobreza-extrema": {
  "acronyme": "LPE",
  "autre": "Extreme poverty line (LPE)",
  "definition": "Costo mensual por persona de la canasta básica de alimentos; la población con ingreso inferior a esta línea es considerada en pobreza extrema.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 5",
  "terme": "Línea de Pobreza Extrema (LPE)"
 },
 "mds": {
  "acronyme": "MDS",
  "autre": "Ministry of Social Development (MDS)",
  "definition": "Ministerio a cargo de la pensión universal para las personas adultas mayores y del programa Tekoporã, creado en 2018 al elevar a rango ministerial la Secretaría de Acción Social (Ley 6137/2018).",
  "source": "Ley N° 6137 que eleva al rango de Ministerio a la Secretaría de Acción Social y pasa a denominarse Ministerio de Desarrollo Social",
  "terme": "Ministerio de Desarrollo Social"
 },
 "mefp2001": {
  "acronyme": "MEFP 2001",
  "autre": "Government Finance Statistics Manual 2001",
  "definition": "Manual del FMI (2001) según el cual el Ministerio de Economía y Finanzas presenta la serie anual de la Administración Central 2003-2025, en monto, % del PIB y % de variación.",
  "source": "MEFP 2001 Administración Central 2003-2025, serie anual (Serie, % PIB, % Var.)",
  "terme": "Manual de Estadísticas de Finanzas Públicas 2001"
 },
 "pib-base-2014": {
  "autre": "GDP, base year 2014",
  "definition": "Producto interno bruto nominal del Banco Central del Paraguay con año base 2014, utilizado como denominador de todas las razones al PIB de la guía.",
  "source": "Presión tributaria 2009-2020 (PIB año base 2014)",
  "terme": "PIB año base 2014"
 },
 "pobreza-monetaria": {
  "autre": "Monetary poverty",
  "definition": "Proporción de la población cuyo ingreso es inferior a la línea de pobreza; la pobreza extrema usa la canasta de alimentos como línea (Instituto Nacional de Estadística, encuesta de hogares).",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 5",
  "terme": "Pobreza monetaria (total y extrema)"
 },
 "presion-tributaria": {
  "autre": "Tax burden (presión tributaria)",
  "definition": "Recaudación de la administración tributaria y de aduanas como proporción del PIB; no incluye las cotizaciones sociales, a diferencia de la relación impuestos/PIB de la OCDE.",
  "source": "Presión tributaria 2009-2020 (PIB año base 2014)",
  "terme": "Presión tributaria"
 },
 "programa-civil": {
  "autre": "Civil programme (Programa Civil)",
  "definition": "Parte civil de la Caja Fiscal, evaluada separadamente del Programa No Civil, que comprende a la policía y a las fuerzas armadas.",
  "source": "Informe de Evaluación Actuarial del Sistema de Jubilaciones y Pensiones del Sector Público de la República del Paraguay",
  "terme": "Programa Civil"
 },
 "razon-p90-p10": {
  "autre": "P90/P10 ratio",
  "definition": "Cociente entre el límite superior del noveno decil de ingreso y el del primer decil: el ingreso de los ricos como múltiplo del de los pobres. Compara solo los dos extremos de la distribución.",
  "source": "Desigualdad de ingresos 2022-2025 (díptico)",
  "terme": "Razón P90/P10"
 },
 "severidad-pobreza": {
  "autre": "Poverty severity",
  "definition": "Medida de pobreza que da un peso mayor a las distancias relativas de los más pobres respecto de la línea; el INE la lee como el grado de desigualdad entre los pobres.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), pp. 19, 27",
  "terme": "Severidad de la pobreza"
 },
 "sico": {
  "acronyme": "SICO",
  "autre": "Integrated Accounting System",
  "definition": "Sistema de contabilidad del Estado cuyos registros alimentan los ingresos publicados en los informes SITUFIN.",
  "source": "Informe SITUFIN diciembre 2025",
  "terme": "Sistema Integrado de Contabilidad"
 },
 "situfin": {
  "acronyme": "SITUFIN",
  "autre": "SITUFIN (financial situation report of the central administration)",
  "definition": "Informe del Ministerio de Economía y Finanzas sobre la situación financiera de la Administración Central, elaborado a partir del SICO; se publica mensualmente y como serie larga 1980-2022.",
  "source": "Informe SITUFIN diciembre 2025",
  "terme": "Informe de Situación Financiera de la Administración Central"
 },
 "tekopora": {
  "autre": "Tekoporã (Tekoporã Mbarete)",
  "definition": "Programa de transferencias monetarias condicionadas del Ministerio de Desarrollo Social para familias en situación de pobreza y pobreza extrema, en marcha desde 2005 según la CEPAL y regulado por la Ley 4087/2011 desde 2011; conocido hoy como Tekoporã Mbarete.",
  "source": "Tekoporã – Programas",
  "terme": "Tekoporã"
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
