// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "actividades-diversas": {
  "autre": "Actividades diversas no especificadas",
  "definition": "Residual category of the minimum-wage scale whose amount is the reference legal minimum wage; more than ninety other minimum wages apply to particular trades and forms of work.",
  "source": "Decreto N° 6225 por el cual se dispone el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado, art. 2",
  "terme": "Miscellaneous activities not otherwise specified"
 },
 "conasam": {
  "acronyme": "CONASAM",
  "autre": "Consejo Nacional de Salarios Mínimos",
  "definition": "Council whose proposal the Executive considers when adjusting the minimum wage each year; it may also meet outside the calendar in case of serious macroeconomic upheaval or high inflation.",
  "source": "Ley N° 5764 que modifica el artículo 255 de la Ley N° 213/93 «Que establece el Código del Trabajo» y deroga el artículo 256 del mismo, art. 1 (art. 255)",
  "terme": "National Minimum Wage Council"
 },
 "cotizante-activo": {
  "autre": "Cotizante activo",
  "definition": "In the MTESS statistical bulletin, a person with at least one wage declared in December, or failing that in October or November.",
  "source": "Boletín Estadístico de Seguridad Social 2025",
  "terme": "Active contributor (cotizante activo)"
 },
 "desocupacion": {
  "autre": "Desocupación",
  "definition": "Situation of persons aged 15 and over who did not work even one hour in the seven days before the interview, were available to work and actively looked for work; the unemployment rate relates the unemployed to the labour force.",
  "source": "Boletín trimestral. Encuesta Permanente de Hogares Continua (EPHC), 3er trimestre 2026",
  "terme": "Unemployment"
 },
 "dnit": {
  "acronyme": "DNIT",
  "autre": "Dirección Nacional de Ingresos Tributarios",
  "definition": "Paraguay's tax and customs administration, created by Ley 7143/2023 as an autonomous public body (art. 1). It took over the Subsecretaría de Estado de Tributación (SET) and the customs directorate, now its Gerencia General de Impuestos Internos and Gerencia General de Aduanas (arts. 5 and 23); in force from August 2023 (Decreto 82/2023).",
  "source": "Ley N° 7143 Que crea la Dirección Nacional de Ingresos Tributarios, arts. 1 y 23",
  "terme": "National Directorate of Tax Revenue (DNIT)"
 },
 "ephc": {
  "acronyme": "EPHC",
  "autre": "Encuesta Permanente de Hogares Continua (EPHC)",
  "definition": "Household survey of the National Institute of Statistics, carried out from January to December, from which the official poverty rates are computed.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 3",
  "terme": "Continuous Permanent Household Survey (EPHC)"
 },
 "escalafonado": {
  "autre": "Escalafonado",
  "definition": "Worker whose minimum wage is set by a pay scale (escalafón) rather than by the general category.",
  "source": "Salario mínimo legal en Paraguay: normativa, evolución y cobertura, p. 2",
  "terme": "Wage earner classified in a pay scale"
 },
 "fuerza-de-trabajo": {
  "autre": "Fuerza de trabajo",
  "definition": "Persons aged 15 and over who, in the seven days before the interview, worked at least one hour in an economic activity (the employed) or did not work, were available and actively looked for work (the unemployed); the labour-force rate relates them to the population aged 15 and over.",
  "source": "Boletín trimestral. Encuesta Permanente de Hogares Continua (EPHC), 3er trimestre 2026",
  "terme": "Labour force"
 },
 "ipc": {
  "acronyme": "IPC",
  "autre": "Índice de precios al consumidor",
  "definition": "Price index published by the Central Bank of Paraguay, on which the minimum pension is updated each year and earlier wages are revalued in the pension reference average (Ley 4426/2011, art. 1; Ley 7446/2024, art. 6).",
  "source": "Ley N° 4426 que establece un haber mínimo jubilatorio y de pensiones para los asegurados del Instituto de Previsión Social, art. 1",
  "terme": "Consumer price index"
 },
 "ips": {
  "acronyme": "IPS",
  "autre": "Instituto de Previsión Social",
  "definition": "Public body that runs compulsory social insurance for private-sector employees: health and maternity cover and, through its pension fund, retirement, disability and survivors' pensions.",
  "source": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, art. 2",
  "terme": "Social Insurance Institute (IPS)"
 },
 "jornal-minimo": {
  "autre": "Jornal mínimo",
  "definition": "Daily form of the legal minimum wage, set in the same decree: G. 117,077 a day from 1 July 2026.",
  "source": "Decreto N° 6225 por el cual se dispone el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado, art. 2",
  "terme": "Minimum daily wage"
 },
 "ocupacion-informal": {
  "autre": "Ocupación informal",
  "definition": "In the INE's definition, independent workers not registered in the RUC and dependent workers who contribute to no retirement or pension scheme (60.1 % of employment outside agriculture in 2025).",
  "source": "La ocupación informal fue de 60,1 % en el año 2025",
  "terme": "Informal employment"
 },
 "rango-no-incidido": {
  "autre": "Rango no incidido",
  "definition": "Band of income not taxed under the 2012 regime, set at 10 monthly minimum wages the first year and reduced by one a year down to 3 (Ley 2421/2004, art. 15.2 as rewritten by Ley 4673/2012).",
  "source": "Ley N° 4673 Que modifica y amplía disposiciones de la creación del Impuesto a la Renta del Servicio de Carácter Personal, art. 1 (art. 15.2 nuevo de la Ley 2421/2004)",
  "terme": "Untaxed range (before 2020)"
 },
 "reajuste": {
  "autre": "Reajuste del salario mínimo",
  "definition": "Yearly revision of the minimum wage by the Executive, on a proposal of the CONASAM, based on the year-on-year change of the consumer price index to June and its impact on the economy.",
  "source": "Ley N° 5764 que modifica el artículo 255 de la Ley N° 213/93 «Que establece el Código del Trabajo» y deroga el artículo 256 del mismo, art. 1 (art. 255)",
  "terme": "Adjustment of the minimum wage"
 },
 "ruc": {
  "acronyme": "RUC",
  "autre": "Registro Único de Contribuyentes",
  "definition": "Register of taxpayers kept by the national tax administration (DNIT); in the INE's definition, an independent worker not registered in it is informal.",
  "source": "La ocupación informal fue de 60,1 % en el año 2025",
  "terme": "Taxpayer register"
 },
 "sml": {
  "acronyme": "SML",
  "autre": "Salario mínimo legal",
  "definition": "Monthly minimum pay of private-sector workers, set by decree: G. 2,899,048 a month from 1 July 2025 and G. 3,044,000 from 1 July 2026 for miscellaneous unspecified activities (Decreto 4122/2025, art. 2; Decreto 6225/2026, arts. 1-2). Several benefits and contribution bases are indexed on it.",
  "source": "Decreto N° 6225 por el cual se dispone el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado, arts. 1 y 2",
  "terme": "Legal minimum wage"
 },
 "subocupacion": {
  "autre": "Subocupación por insuficiencia de tiempo de trabajo",
  "definition": "Situation of employed persons who work fewer than 30 hours a week in all their occupations, wish to work more hours and are available to do so; with unemployment, part of the underutilisation of the labour force.",
  "source": "Boletín trimestral. Encuesta Permanente de Hogares Continua (EPHC), 3er trimestre 2026",
  "terme": "Time-related underemployment"
 },
 "trabajo-domestico": {
  "autre": "Trabajo doméstico",
  "definition": "Work of domestic workers, who benefit from the legal minimum wage for miscellaneous activities (Ley 5407/2015, art. 10 as amended by Ley 6338/2019), in proportion where hours are below the legal maximum.",
  "source": "Ley N° 6338 que modifica el artículo 10 de la Ley N° 5407/15 «Del trabajo doméstico», art. 10",
  "terme": "Domestic work"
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
