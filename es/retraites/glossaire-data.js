// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "aguinaldo": {
  "autre": "Thirteenth-month bonus (aguinaldo)",
  "definition": "Pago de un duodécimo adicional previsto en el Código del Trabajo, exonerado del Impuesto a la Renta Personal (art. 56, n° 5).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 56 n° 5",
  "terme": "Aguinaldo"
 },
 "aporte-del-estado": {
  "autre": "State contribution as employer",
  "definition": "Contribución del Estado a la Caja Fiscal, de al menos el 10 % de la remuneración imponible de todos los afiliados; computan todos los créditos presupuestarios asignados al régimen, divididos por el número de afiliados (Ley 7633/2026, art. 4 b).",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal), art. 4 b)",
  "terme": "Aporte del Estado en carácter de contribución patronal"
 },
 "base-reguladora": {
  "autre": "Reference wage (base reguladora, analytical term)",
  "definition": "Término analítico de esta guía; la ley dice «promedio de los últimos 120 meses de salarios declarados y registrados, anteriores al último aporte» (Ley 7446/2024, art. 2). Promedio de los salarios declarados y registrados en los últimos N meses anteriores al último aporte, los 36 meses más recientes a valor nominal y los anteriores actualizados según el índice de precios al consumidor; N pasa de 36 a 120, a razón de un mes por cada mes de vigencia de la ley (Ley 7446/2024, arts. 2 a) y 6).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, arts. 2 a) y 6",
  "terme": "Base reguladora (término analítico)"
 },
 "caja-fiscal": {
  "autre": "Caja Fiscal (public-sector pension system)",
  "definition": "Sistema de jubilaciones y pensiones del sector público —administración civil, docentes, docentes universitarios, magistrados, fuerzas armadas y policía—, administrado por el Ministerio de Economía y Finanzas y reformado por la Ley 2345/2003 y la Ley 7633/2026.",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal)",
  "terme": "Caja Fiscal"
 },
 "deficit-actuarial": {
  "autre": "Actuarial deficit",
  "definition": "En la evaluación actuarial del MEF sobre la Caja Fiscal, las reservas matemáticas menos los aportes futuros y los superávits acumulados, en dólares estadounidenses.",
  "source": "Informe de Evaluación Actuarial del Sistema de Jubilaciones y Pensiones del Sector Público de la República del Paraguay",
  "terme": "Déficit actuarial"
 },
 "derecho-adquirido": {
  "autre": "Acquired right and mere expectation",
  "definition": "El derecho jubilatorio ya adquirido mantiene el régimen anterior, con opción irrevocable por la ley nueva; los nuevos afiliados y quienes tienen una simple expectativa quedan sujetos a la ley nueva (Ley 7633/2026, arts. 19 y 20).",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal), arts. 19 y 20",
  "terme": "Derecho adquirido y mera expectativa"
 },
 "dgjp": {
  "acronyme": "DGJP",
  "autre": "General Directorate of Pensions (DGJP)",
  "definition": "Dirección del Ministerio de Economía y Finanzas que administra la Caja Fiscal (Ley 7633/2026, art. 1).",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal), art. 1",
  "terme": "Dirección General de Jubilaciones y Pensiones"
 },
 "equiparacion-al-activo": {
  "autre": "Alignment of retirement pay on active pay (\"equiparado al activo\")",
  "definition": "Regla por la cual los haberes de los militares y policías en situación de retiro se equiparan con el sueldo del personal en actividad del grado que ostentaban al retirarse (Ley 4493/2011, art. 12); la Ley 7633/2026, art. 21, la deroga.",
  "source": "Ley N° 4493 que establece los montos de la escala del sueldo básico mensual y otras remuneraciones de los integrantes de las Fuerzas Públicas, art. 12",
  "terme": "Equiparación de los haberes de retiro con el sueldo del personal en actividad"
 },
 "fondo-comun-jubilaciones": {
  "autre": "Common Pension Fund",
  "definition": "Fondo del Instituto de Previsión Social con el que se pagan las jubilaciones y pensiones, financiado con el 12,5 % de las remuneraciones imponibles.",
  "source": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, art. 2 (art. 23 del Decreto-Ley 1860/50)",
  "terme": "Fondo Común de Jubilaciones y Pensiones"
 },
 "haber-de-retiro": {
  "autre": "Retirement pay (haber de retiro)",
  "definition": "Haber mensual del militar o policía en situación de retiro, proporcional al tiempo de servicio: antes de 2026, del 50 % a los 15 años al 100 % a los 30 años para los militares (Ley 1115/1997, art. 188) y del 30 % a los 10 años al 100 % a los 30 años para los policías (Ley 222/1993, art. 75); desde la Ley 7633/2026 (arts. 17 y 18) exige 55 años de edad y 25 años de aportes.",
  "source": "Ley N° 1115 del Estatuto del Personal Militar, art. 188",
  "terme": "Haber de retiro"
 },
 "haber-jubilatorio": {
  "autre": "Pension amount (haber jubilatorio)",
  "definition": "Monto mensual de la jubilación del Instituto de Previsión Social: un porcentaje del promedio de las remuneraciones declaradas, de un período que se alarga de 36 a 120 meses, y nunca inferior al 33 % del salario mínimo (Ley 7446/2024, arts. 2 y 6; Ley 4426/2011, art. 1).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, arts. 2 y 6",
  "terme": "Haber jubilatorio"
 },
 "haber-minimo": {
  "autre": "Minimum pension",
  "definition": "Piso de todas las jubilaciones y pensiones del Instituto de Previsión Social, nuevas o ya en curso de pago: el 33 % del salario mínimo legal para actividades diversas no especificadas, actualizado cada año según el índice de precios al consumidor (Ley 4426/2011, arts. 1 y 2).",
  "source": "Ley N° 4426 que establece un haber mínimo jubilatorio y de pensiones para los asegurados del Instituto de Previsión Social, arts. 1 y 2",
  "terme": "Haber mínimo jubilatorio"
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
 "jubilacion-anticipada": {
  "autre": "Early retirement pension",
  "definition": "Jubilación a partir de los 55 años de edad y 30 años de aportes, con el 80 % del promedio de referencia más 4 puntos por cada año de edad sobre los 55, hasta los 59 (96 %) (Ley 7446/2024, art. 2 b).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, art. 2 b)",
  "terme": "Jubilación anticipada"
 },
 "jubilacion-invalidez": {
  "autre": "Disability pension",
  "definition": "Jubilación del asegurado que pierde total o parcialmente su capacidad de trabajo: por enfermedad común o accidente no laboral, 50 % del promedio de los últimos 120 meses más 1,5 punto por cada año de aportes que exceda de tres, hasta el 100 %; los accidentes y enfermedades profesionales tienen una escala propia (Ley 7446/2024, art. 3).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, art. 3",
  "terme": "Jubilación por invalidez"
 },
 "jubilacion-ordinaria": {
  "autre": "Ordinary retirement pension",
  "definition": "Jubilación del Instituto de Previsión Social a partir de los 60 años de edad y 25 años de aportes, con el 100 % del promedio de referencia (Ley 7446/2024, art. 2 a).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, art. 2 a)",
  "terme": "Jubilación ordinaria"
 },
 "jubilacion-proporcional": {
  "autre": "Proportional retirement pension",
  "definition": "Jubilación del asegurado retirado de la actividad, a partir de los 65 años y con al menos 15 años de aportes, del 60 % para 15 años y proporcional al tiempo de aportes efectivamente realizados (Ley 7446/2024, art. 2 c).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, art. 2 c)",
  "terme": "Jubilación proporcional"
 },
 "pension-sobrevivientes": {
  "autre": "Survivors' pension",
  "definition": "Pensión que se paga al fallecer un asegurado, equivalente al 60 % de la jubilación que percibía o a la que tenía derecho, a los sobrevivientes en un orden excluyente de beneficiarios; corresponde si el causante era jubilado, tenía derecho a jubilación, contaba con al menos 750 semanas de aportes o falleció a consecuencia de un accidente de trabajo o enfermedad profesional (Ley 98/1992, art. 2).",
  "source": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, art. 2 (art. 62 del Decreto-Ley 1860/50)",
  "terme": "Pensión de sobrevivientes"
 },
 "remuneracion-imponible": {
  "autre": "Contribution base (taxable pay)",
  "definition": "Remuneración sobre la cual se calculan los aportes; en la Caja Fiscal tiene como tope la remuneración del Contralor General de la República (objetos de gasto 111 y 113; Ley 7633/2026, art. 5).",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal), art. 5",
  "terme": "Remuneración imponible"
 },
 "revalorizacion": {
  "autre": "Revaluation of pensions (Caja Fiscal)",
  "definition": "Ajuste de las jubilaciones y pensiones en curso de pago: desde 2026, en proporción a la variación del salario mínimo, con tope del 25 % del salario mínimo por beneficiario, en lugar del aumento promedio de las remuneraciones del sector público con tope en el índice de precios (Ley 7633/2026, art. 6; Ley 2345/2003, art. 8).",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal), art. 6",
  "terme": "Actualización anual de las prestaciones previsionales"
 },
 "sectores-deficitarios": {
  "autre": "Deficit and surplus sectors",
  "definition": "Sectores de la Caja Fiscal clasificados según su resultado financiero del ejercicio anterior; los afiliados de los sectores deficitarios aportan el 19 % y los de los superavitarios el 16 % de la remuneración imponible (Ley 7633/2026, arts. 3 f) y 4 a).",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal), arts. 3 f) y 4 a)",
  "terme": "Sectores deficitarios y superavitarios"
 },
 "sml": {
  "acronyme": "SML",
  "autre": "Legal minimum wage",
  "definition": "Remuneración mínima mensual de los trabajadores del sector privado, fijada por decreto: G. 2.899.048 al mes desde el 1 de julio de 2025 y G. 3.044.000 desde el 1 de julio de 2026 para actividades diversas no especificadas (Decreto 4122/2025, art. 2; Decreto 6225/2026, arts. 1 y 2). Varias prestaciones y bases de aportes se indexan sobre él.",
  "source": "Decreto N° 6225 por el cual se dispone el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado, arts. 1 y 2",
  "terme": "Salario mínimo legal"
 },
 "tasa-de-sustitucion": {
  "autre": "Replacement rate (tasa de sustitución, analytical term)",
  "definition": "Término analítico de esta guía; la ley dice «porcentaje» del promedio (Ley 7446/2024, art. 2). Porcentaje del promedio de los salarios declarados y registrados que representa la jubilación: 100 % en la ordinaria, 80 % más 4 puntos por año de los 55 a los 59 en la anticipada, 60 % en la proporcional con 15 años de aportes (Ley 7446/2024, art. 2).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, art. 2",
  "terme": "Tasa de sustitución (término analítico)"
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
