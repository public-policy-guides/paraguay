// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "aguinaldo": {
  "autre": "Aguinaldo",
  "definition": "Thirteenth-month salary provided for by the Labour Code, exempt from the personal income tax (art. 56, no. 5).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 56 n° 5",
  "terme": "Thirteenth-month bonus (aguinaldo)"
 },
 "aporte-del-estado": {
  "autre": "Aporte del Estado en carácter de contribución patronal",
  "definition": "Contribution of the State to the Caja Fiscal, at least 10 % of the taxable pay of all members; all budget appropriations made to the scheme, divided by the number of members, count towards it (Ley 7633/2026, art. 4 b).",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal), art. 4 b)",
  "terme": "State contribution as employer"
 },
 "base-reguladora": {
  "autre": "Base reguladora (término analítico)",
  "definition": "Analytical term of this guide; the law speaks of the \"promedio de los últimos 120 meses de salarios declarados y registrados\" (Ley 7446/2024, art. 2). Average of the wages declared and recorded over the last N months before the last contribution, the 36 most recent months at face value and earlier months revalued on consumer prices; N rises from 36 to 120, one month for each month the law is in force (Ley 7446/2024, arts. 2 a and 6).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, arts. 2 a) y 6",
  "terme": "Reference wage (base reguladora, analytical term)"
 },
 "caja-fiscal": {
  "autre": "Caja Fiscal",
  "definition": "Pension system for public servants — civil administration, teachers, university teaching staff, judges, the armed forces and the police — administered by the Ministry of Economy and Finance and reformed by Ley 2345/2003 and Ley 7633/2026.",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal)",
  "terme": "Caja Fiscal (public-sector pension system)"
 },
 "deficit-actuarial": {
  "autre": "Déficit actuarial",
  "definition": "In the MEF's evaluation of the Caja Fiscal, the mathematical reserves less future contributions and accumulated surpluses, in US dollars.",
  "source": "Informe de Evaluación Actuarial del Sistema de Jubilaciones y Pensiones del Sector Público de la República del Paraguay",
  "terme": "Actuarial deficit"
 },
 "derecho-adquirido": {
  "autre": "Derecho adquirido y mera expectativa",
  "definition": "A pension right already acquired keeps the former rules, with an irrevocable option for the new law; new members and holders of a mere expectation fall under the new law (Ley 7633/2026, arts. 19 and 20).",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal), arts. 19 y 20",
  "terme": "Acquired right and mere expectation"
 },
 "dgjp": {
  "acronyme": "DGJP",
  "autre": "Dirección General de Jubilaciones y Pensiones",
  "definition": "Directorate of the Ministry of Economy and Finance that administers the Caja Fiscal (Ley 7633/2026, art. 1).",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal), art. 1",
  "terme": "General Directorate of Pensions (DGJP)"
 },
 "equiparacion-al-activo": {
  "autre": "Equiparación de los haberes de retiro con el sueldo del personal en actividad",
  "definition": "Rule under which the retirement pay of military and police personnel follows the pay of serving members of the rank held at retirement (Ley 4493/2011, art. 12); Ley 7633/2026, art. 21, repeals it.",
  "source": "Ley N° 4493 que establece los montos de la escala del sueldo básico mensual y otras remuneraciones de los integrantes de las Fuerzas Públicas, art. 12",
  "terme": "Alignment of retirement pay on active pay (\"equiparado al activo\")"
 },
 "fondo-comun-jubilaciones": {
  "autre": "Fondo Común de Jubilaciones y Pensiones",
  "definition": "Fund of the Social Insurance Institute that pays retirement, disability and survivors' pensions, financed by 12.5 % of taxable pay.",
  "source": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, art. 2 (art. 23 del Decreto-Ley 1860/50)",
  "terme": "Common Pension Fund"
 },
 "haber-de-retiro": {
  "autre": "Haber de retiro",
  "definition": "Monthly pay of a member of the armed forces or the police placed in retirement, proportional to the years of service: before 2026, 50 % of the last pay after 15 years rising to 100 % at 30 years for the military (Ley 1115/1997, art. 188), 30 % after 10 years rising to 100 % at 30 years for the police (Ley 222/1993, art. 75); since Ley 7633/2026 (arts. 17-18), it requires 55 years of age and 25 years of contributions.",
  "source": "Ley N° 1115 del Estatuto del Personal Militar, art. 188",
  "terme": "Retirement pay (haber de retiro)"
 },
 "haber-jubilatorio": {
  "autre": "Haber jubilatorio",
  "definition": "Monthly amount of a retirement pension of the Social Insurance Institute: a percentage of the average of the declared wages, over a period lengthening from 36 to 120 months, and never below 33 % of the legal minimum wage (Ley 7446/2024, arts. 2 and 6; Ley 4426/2011, art. 1).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, arts. 2 y 6",
  "terme": "Pension amount (haber jubilatorio)"
 },
 "haber-minimo": {
  "autre": "Haber mínimo jubilatorio",
  "definition": "Floor for every pension of the Social Insurance Institute, new or already in payment: 33 % of the legal minimum wage for miscellaneous unspecified activities, updated each year on the consumer price index (Ley 4426/2011, arts. 1 and 2).",
  "source": "Ley N° 4426 que establece un haber mínimo jubilatorio y de pensiones para los asegurados del Instituto de Previsión Social, arts. 1 y 2",
  "terme": "Minimum pension"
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
 "jubilacion-anticipada": {
  "autre": "Jubilación anticipada",
  "definition": "Pension from 55 years of age with 30 years of contributions, at 80 % of the reference average plus 4 points for each year of age above 55, up to 59 (96 %) (Ley 7446/2024, art. 2 b).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, art. 2 b)",
  "terme": "Early retirement pension"
 },
 "jubilacion-invalidez": {
  "autre": "Jubilación por invalidez",
  "definition": "Pension for an insured person who loses all or part of the capacity to work: for common illness or non-occupational accident, 50 % of the average of the last 120 months plus 1.5 points for each year of contributions beyond three, up to 100 %; occupational accidents and diseases follow a separate scale (Ley 7446/2024, art. 3).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, art. 3",
  "terme": "Disability pension"
 },
 "jubilacion-ordinaria": {
  "autre": "Jubilación ordinaria",
  "definition": "Pension of the Social Insurance Institute from 60 years of age with 25 years of contributions, at 100 % of the reference average (Ley 7446/2024, art. 2 a).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, art. 2 a)",
  "terme": "Ordinary retirement pension"
 },
 "jubilacion-proporcional": {
  "autre": "Jubilación proporcional",
  "definition": "Pension for an insured person who has left work, from 65 years of age with at least 15 years of contributions, at 60 % for 15 years and proportional to the contributions made (Ley 7446/2024, art. 2 c).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, art. 2 c)",
  "terme": "Proportional retirement pension"
 },
 "pension-sobrevivientes": {
  "autre": "Pensión de sobrevivientes",
  "definition": "Pension paid when an insured person dies, equal to 60 % of the pension the deceased received or was entitled to, to the survivors in an exclusive order of beneficiaries; due if the deceased was a pensioner, was entitled to a pension, had at least 750 weeks of contributions, or died of a work accident or occupational disease (Ley 98/1992, art. 2).",
  "source": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, art. 2 (art. 62 del Decreto-Ley 1860/50)",
  "terme": "Survivors' pension"
 },
 "remuneracion-imponible": {
  "autre": "Remuneración imponible",
  "definition": "Pay on which contributions are assessed: the wage paid in the general scheme of the Social Insurance Institute; in the Caja Fiscal, pay capped at that of the Comptroller General of the Republic (expenditure items 111 and 113; Ley 7633/2026, art. 5).",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal), art. 5",
  "terme": "Contribution base (taxable pay)"
 },
 "revalorizacion": {
  "autre": "Actualización anual de las prestaciones previsionales",
  "definition": "Adjustment of pensions in payment: on the variation of the minimum wage since 2026, capped at 25 % of the minimum wage per beneficiary, in place of the average increase in public-sector pay capped by consumer prices (Ley 7633/2026, art. 6; Ley 2345/2003, art. 8).",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal), art. 6",
  "terme": "Revaluation of pensions (Caja Fiscal)"
 },
 "sectores-deficitarios": {
  "autre": "Sectores deficitarios y superavitarios",
  "definition": "Sectors of the Caja Fiscal classified by their financial result in the previous financial year; members of deficit sectors contribute 19 % of taxable pay and those of surplus sectors 16 % (Ley 7633/2026, arts. 3 f and 4 a).",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal), arts. 3 f) y 4 a)",
  "terme": "Deficit and surplus sectors"
 },
 "sml": {
  "acronyme": "SML",
  "autre": "Salario mínimo legal",
  "definition": "Monthly minimum pay of private-sector workers, set by decree: G. 2,899,048 a month from 1 July 2025 and G. 3,044,000 from 1 July 2026 for miscellaneous unspecified activities (Decreto 4122/2025, art. 2; Decreto 6225/2026, arts. 1-2). Several benefits and contribution bases are indexed on it.",
  "source": "Decreto N° 6225 por el cual se dispone el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado, arts. 1 y 2",
  "terme": "Legal minimum wage"
 },
 "tasa-de-sustitucion": {
  "autre": "Tasa de sustitución (término analítico)",
  "definition": "Analytical term of this guide; the law speaks of a \"porcentaje\" of the average wage (Ley 7446/2024, art. 2). Share of the reference wage that the pension represents: 100 % for the ordinary pension, 80 % plus 4 points a year from 55 to 59 for the early pension, 60 % for the proportional pension at 15 years of contributions (Ley 7446/2024, art. 2).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, art. 2",
  "terme": "Replacement rate (tasa de sustitución, analytical term)"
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
