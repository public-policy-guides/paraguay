// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "actividades-diversas": {
  "autre": "Miscellaneous activities not otherwise specified",
  "definition": "Categoría residual de la escala de salarios mínimos cuyo monto es el salario mínimo legal de referencia; más de noventa otros mínimos rigen para oficios y formas de trabajo particulares.",
  "source": "Decreto N° 6225 por el cual se dispone el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado, art. 2",
  "terme": "Actividades diversas no especificadas"
 },
 "conasam": {
  "acronyme": "CONASAM",
  "autre": "National Minimum Wage Council",
  "definition": "Consejo a cuya propuesta el Poder Ejecutivo considera el reajuste anual del salario mínimo; puede reunirse fuera de calendario ante una profunda alteración macroeconómica o elevadas tasas de inflación.",
  "source": "Ley N° 5764 que modifica el artículo 255 de la Ley N° 213/93 «Que establece el Código del Trabajo» y deroga el artículo 256 del mismo, art. 1 (art. 255)",
  "terme": "Consejo Nacional de Salarios Mínimos"
 },
 "cotizante-activo": {
  "autre": "Active contributor (cotizante activo)",
  "definition": "En el Boletín Estadístico de Seguridad Social, persona con al menos un salario declarado en diciembre o, en su defecto, en octubre o noviembre.",
  "source": "Boletín Estadístico de Seguridad Social 2025",
  "terme": "Cotizante activo"
 },
 "desocupacion": {
  "autre": "Unemployment",
  "definition": "Situación de las personas de 15 y más años que no trabajaron ni 1 hora en los 7 días anteriores a la entrevista, estaban disponibles para trabajar y buscaron activamente trabajo; la tasa de desocupación relaciona los desocupados con la fuerza de trabajo.",
  "source": "Boletín trimestral. Encuesta Permanente de Hogares Continua (EPHC), 3er trimestre 2026",
  "terme": "Desocupación"
 },
 "dnit": {
  "acronyme": "DNIT",
  "autre": "National Directorate of Tax Revenue (DNIT)",
  "definition": "Administración tributaria y aduanera del Paraguay, creada por la Ley 7143/2023 como ente autárquico y autónomo (art. 1). Absorbe la Subsecretaría de Estado de Tributación (SET) y la Dirección Nacional de Aduanas, hoy Gerencia General de Impuestos Internos y Gerencia General de Aduanas (arts. 5 y 23); vigente desde agosto de 2023 (Decreto 82/2023).",
  "source": "Ley N° 7143 Que crea la Dirección Nacional de Ingresos Tributarios, arts. 1 y 23",
  "terme": "Dirección Nacional de Ingresos Tributarios"
 },
 "ephc": {
  "acronyme": "EPHC",
  "autre": "Continuous Permanent Household Survey (EPHC)",
  "definition": "Encuesta de hogares del Instituto Nacional de Estadística, realizada de enero a diciembre, de la que se calculan las tasas oficiales de pobreza.",
  "source": "Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025), p. 3",
  "terme": "Encuesta Permanente de Hogares Continua (EPHC)"
 },
 "escalafonado": {
  "autre": "Wage earner classified in a pay scale",
  "definition": "Trabajador clasificado en un escalafón salarial, con salario mínimo propio.",
  "source": "Salario mínimo legal en Paraguay: normativa, evolución y cobertura, p. 2",
  "terme": "Escalafonado"
 },
 "fuerza-de-trabajo": {
  "autre": "Labour force",
  "definition": "Personas de 15 y más años que, en los 7 días anteriores a la entrevista, realizaron alguna actividad económica por lo menos durante 1 hora (ocupados) o no trabajaron, estaban disponibles y buscaron activamente trabajo (desocupados); la tasa de la fuerza de trabajo las relaciona con la población de 15 y más años.",
  "source": "Boletín trimestral. Encuesta Permanente de Hogares Continua (EPHC), 3er trimestre 2026",
  "terme": "Fuerza de trabajo"
 },
 "ipc": {
  "acronyme": "IPC",
  "autre": "Consumer price index",
  "definition": "Índice de precios publicado por el Banco Central del Paraguay, según el cual se actualiza cada año el haber mínimo y se actualizan las remuneraciones anteriores en el promedio de referencia de la jubilación (Ley 4426/2011, art. 1; Ley 7446/2024, art. 6).",
  "source": "Ley N° 4426 que establece un haber mínimo jubilatorio y de pensiones para los asegurados del Instituto de Previsión Social, art. 1",
  "terme": "Índice de precios al consumidor"
 },
 "ips": {
  "acronyme": "IPS",
  "autre": "Social Insurance Institute (IPS)",
  "definition": "Ente que administra el seguro social obligatorio de los trabajadores del sector privado: salud, maternidad y, mediante su fondo de jubilaciones y pensiones, jubilaciones, invalidez y pensiones de sobrevivientes.",
  "source": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, art. 2",
  "terme": "Instituto de Previsión Social"
 },
 "jornal-minimo": {
  "autre": "Minimum daily wage",
  "definition": "Forma diaria del salario mínimo legal, fijada en el mismo decreto: G. 117.077 por día desde el 1 de julio de 2026.",
  "source": "Decreto N° 6225 por el cual se dispone el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado, art. 2",
  "terme": "Jornal mínimo"
 },
 "ocupacion-informal": {
  "autre": "Informal employment",
  "definition": "Según el INE, trabajadores independientes no inscriptos en el RUC y dependientes que no aportan a un sistema de jubilación o pensión (60,1 % de las ocupaciones no agropecuarias en 2025).",
  "source": "La ocupación informal fue de 60,1 % en el año 2025",
  "terme": "Ocupación informal"
 },
 "rango-no-incidido": {
  "autre": "Untaxed range (before 2020)",
  "definition": "Tramo de ingresos no gravado en el régimen de 2012: 10 salarios mínimos mensuales el primer año, reducido en uno por año hasta 3 (Ley 2421/2004, art. 15.2 según Ley 4673/2012).",
  "source": "Ley N° 4673 Que modifica y amplía disposiciones de la creación del Impuesto a la Renta del Servicio de Carácter Personal, art. 1 (art. 15.2 nuevo de la Ley 2421/2004)",
  "terme": "Rango no incidido"
 },
 "reajuste": {
  "autre": "Adjustment of the minimum wage",
  "definition": "Revisión anual del salario mínimo por el Poder Ejecutivo, a propuesta del CONASAM, sobre la base de la variación interanual del IPC al mes de junio y su impacto en la economía nacional.",
  "source": "Ley N° 5764 que modifica el artículo 255 de la Ley N° 213/93 «Que establece el Código del Trabajo» y deroga el artículo 256 del mismo, art. 1 (art. 255)",
  "terme": "Reajuste del salario mínimo"
 },
 "ruc": {
  "acronyme": "RUC",
  "autre": "Taxpayer register",
  "definition": "Registro de contribuyentes de la Dirección Nacional de Ingresos Tributarios (DNIT); según el INE, el trabajador independiente no inscripto en él es ocupado informal.",
  "source": "La ocupación informal fue de 60,1 % en el año 2025",
  "terme": "Registro Único de Contribuyentes"
 },
 "sml": {
  "acronyme": "SML",
  "autre": "Legal minimum wage",
  "definition": "Remuneración mínima mensual de los trabajadores del sector privado, fijada por decreto: G. 2.899.048 al mes desde el 1 de julio de 2025 y G. 3.044.000 desde el 1 de julio de 2026 para actividades diversas no especificadas (Decreto 4122/2025, art. 2; Decreto 6225/2026, arts. 1 y 2). Varias prestaciones y bases de aportes se indexan sobre él.",
  "source": "Decreto N° 6225 por el cual se dispone el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado, arts. 1 y 2",
  "terme": "Salario mínimo legal"
 },
 "subocupacion": {
  "autre": "Time-related underemployment",
  "definition": "Situación de las personas ocupadas que trabajan menos de 30 horas por semana en su ocupación principal y en las demás, desean trabajar más horas y están disponibles para hacerlo; junto con la desocupación, forma parte de la subutilización de la fuerza de trabajo.",
  "source": "Boletín trimestral. Encuesta Permanente de Hogares Continua (EPHC), 3er trimestre 2026",
  "terme": "Subocupación por insuficiencia de tiempo de trabajo"
 },
 "trabajo-domestico": {
  "autre": "Domestic work",
  "definition": "Trabajo de las trabajadoras y trabajadores domésticos, que gozan del salario mínimo legal para actividades diversas no especificadas (Ley 5407/2015, art. 10, modificado por la Ley 6338/2019).",
  "source": "Ley N° 6338 que modifica el artículo 10 de la Ley N° 5407/15 «Del trabajo doméstico», art. 10",
  "terme": "Trabajo doméstico"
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
