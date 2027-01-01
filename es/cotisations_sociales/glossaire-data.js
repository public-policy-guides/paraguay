// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "afiliacion-voluntaria": {
  "autre": "Voluntary affiliation",
  "definition": "Régimen abierto en 2013 a trabajadores independientes, empleadores y amas de casa: aportan el 13 % de una base no inferior a un salario mínimo (12,5 % al fondo de jubilaciones, 0,5 % a administración) y solo tienen derecho a prestaciones de largo plazo, sin cobertura de salud (Ley 4933/2013, arts. 1 y 5).",
  "source": "Ley N° 4933 que autoriza la incorporación voluntaria de trabajadores independientes, empleadores, amas de casa y trabajadores domésticos al seguro social — Fondo de Jubilaciones y Pensiones del IPS, arts. 1 y 5",
  "terme": "Incorporación voluntaria al seguro social"
 },
 "agente-recaudador": {
  "autre": "Collecting agent",
  "definition": "Función del Instituto de Previsión Social, que recauda el aporte adicional del empleador del 2,5 % y transfiere cada mes a los Ministerios de Salud y de Trabajo la diferencia entre ese 2,5 % y la parte que retiene, que aumenta 0,5 punto por año (Ley 7446/2024, arts. 7 y 9).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, arts. 7 y 9",
  "terme": "Agente recaudador"
 },
 "aportes": {
  "autre": "Social insurance contributions (employee and employer)",
  "definition": "Cotizaciones obligatorias sobre la remuneración al Instituto de Previsión Social: 9 % a cargo del trabajador (aporte obrero) y 14 % a cargo del empleador (aporte patronal) en el régimen general, más un aporte adicional del empleador del 2,5 % que el instituto recauda (Ley 98/1992, art. 2; Ley 7446/2024, art. 7).",
  "source": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, art. 2 (art. 17 a y b del Decreto-Ley 1860/50)",
  "terme": "Aporte obrero y aporte patronal"
 },
 "caja-fiscal": {
  "autre": "Caja Fiscal (public-sector pension system)",
  "definition": "Sistema de jubilaciones y pensiones del sector público —administración civil, docentes, docentes universitarios, magistrados, fuerzas armadas y policía—, administrado por el Ministerio de Economía y Finanzas y reformado por la Ley 2345/2003 y la Ley 7633/2026.",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal)",
  "terme": "Caja Fiscal"
 },
 "continuidad-seguro": {
  "autre": "Voluntary continuation of insurance",
  "definition": "Facultad del asegurado que dejó de ser dependiente de seguir aportando al fondo de jubilaciones, con el 12,5 % del promedio de los últimos 36 salarios cotizados, sobre una base nunca inferior al salario mínimo; desde 2024 la actualización del promedio sigue solo el índice de precios al consumidor (Ley 3404/2007, art. 1; Ley 7446/2024, art. 5).",
  "source": "Ley N° 3404 que modifica el artículo 25 de la Ley N° 430/1973, modificado por el artículo 4° de la Ley N° 98/1992, art. 1",
  "terme": "Continuidad en el seguro"
 },
 "fondo-comun-jubilaciones": {
  "autre": "Common Pension Fund",
  "definition": "Fondo del Instituto de Previsión Social con el que se pagan las jubilaciones y pensiones, financiado con el 12,5 % de las remuneraciones imponibles.",
  "source": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, art. 2 (art. 23 del Decreto-Ley 1860/50)",
  "terme": "Fondo Común de Jubilaciones y Pensiones"
 },
 "fondo-enfermedad-maternidad": {
  "autre": "Sickness and Maternity Fund",
  "definition": "Fondo del Instituto de Previsión Social que financia las prestaciones de salud y maternidad; recibía el 9 % de la remuneración según la Ley 98/1992 y debe recibir el 12 %, de modo gradual (10 % el primer ejercicio, luego 0,5 punto más por año, es decir 10,5 % en 2026), según la Ley 7446/2024, art. 8.",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, art. 8 (nuevo art. 24 del Decreto-Ley 1860/50)",
  "terme": "Fondo de Enfermedad-Maternidad"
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
 "sml": {
  "acronyme": "SML",
  "autre": "Legal minimum wage",
  "definition": "Remuneración mínima mensual de los trabajadores del sector privado, fijada por decreto: G. 2.899.048 al mes desde el 1 de julio de 2025 y G. 3.044.000 desde el 1 de julio de 2026 para actividades diversas no especificadas (Decreto 4122/2025, art. 2; Decreto 6225/2026, arts. 1 y 2). Varias prestaciones y bases de aportes se indexan sobre él.",
  "source": "Decreto N° 6225 por el cual se dispone el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado, arts. 1 y 2",
  "terme": "Salario mínimo legal"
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
