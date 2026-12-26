// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "afiliacion-voluntaria": {
  "autre": "Incorporación voluntaria al seguro social",
  "definition": "Scheme opened in 2013 to independent workers, employers and persons working in the home: they pay 13 % of a base of at least one legal minimum wage (12.5 % to the pension fund, 0.5 % to administration) and are entitled to long-term benefits only, without health cover (Ley 4933/2013, arts. 1 and 5).",
  "source": "Ley N° 4933 que autoriza la incorporación voluntaria de trabajadores independientes, empleadores, amas de casa y trabajadores domésticos al seguro social — Fondo de Jubilaciones y Pensiones del IPS, arts. 1 y 5",
  "terme": "Voluntary affiliation"
 },
 "agente-recaudador": {
  "autre": "Agente recaudador",
  "definition": "Role of the Social Insurance Institute, which collects the additional 2.5 % employer contribution and transfers each month to the Ministries of Health and of Labour the difference between that 2.5 % and the share it keeps, which rises by 0.5 point a year (Ley 7446/2024, arts. 7 and 9).",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, arts. 7 y 9",
  "terme": "Collecting agent"
 },
 "aportes": {
  "autre": "Aporte obrero y aporte patronal",
  "definition": "Compulsory payments on the wage to the Social Insurance Institute: 9 % borne by the employee (aporte obrero) and 14 % by the employer (aporte patronal) in the general scheme, plus an additional 2.5 % employer contribution that the institute collects (Ley 98/1992, art. 2; Ley 7446/2024, art. 7).",
  "source": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, art. 2 (art. 17 a y b del Decreto-Ley 1860/50)",
  "terme": "Social insurance contributions (employee and employer)"
 },
 "caja-fiscal": {
  "autre": "Caja Fiscal",
  "definition": "Pension system for public servants — civil administration, teachers, university teaching staff, judges, the armed forces and the police — administered by the Ministry of Economy and Finance and reformed by Ley 2345/2003 and Ley 7633/2026.",
  "source": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (de la reforma de la Caja Fiscal)",
  "terme": "Caja Fiscal (public-sector pension system)"
 },
 "continuidad-seguro": {
  "autre": "Continuidad en el seguro",
  "definition": "Option for a former employee to keep paying into the pension fund at 12.5 % of the average of the last 36 wages contributed, on a base never lower than the legal minimum wage; since 2024 the update of that average follows consumer prices alone (Ley 3404/2007, art. 1; Ley 7446/2024, art. 5).",
  "source": "Ley N° 3404 que modifica el artículo 25 de la Ley N° 430/1973, modificado por el artículo 4° de la Ley N° 98/1992, art. 1",
  "terme": "Voluntary continuation of insurance"
 },
 "fondo-comun-jubilaciones": {
  "autre": "Fondo Común de Jubilaciones y Pensiones",
  "definition": "Fund of the Social Insurance Institute that pays retirement, disability and survivors' pensions, financed by 12.5 % of taxable pay.",
  "source": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, art. 2 (art. 23 del Decreto-Ley 1860/50)",
  "terme": "Common Pension Fund"
 },
 "fondo-enfermedad-maternidad": {
  "autre": "Fondo de Enfermedad-Maternidad",
  "definition": "Fund of the Social Insurance Institute that finances health and maternity cover; it received 9 % of the wage under Ley 98/1992 and is to receive 12 %, reached by steps (10 % in the first year, then 0.5 point more a year, so 10.5 % in 2026) under Ley 7446/2024, art. 8.",
  "source": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social, art. 8 (nuevo art. 24 del Decreto-Ley 1860/50)",
  "terme": "Sickness and Maternity Fund"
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
 "sml": {
  "acronyme": "SML",
  "autre": "Salario mínimo legal",
  "definition": "Monthly minimum pay of private-sector workers, set by decree: G. 2,899,048 a month from 1 July 2025 and G. 3,044,000 from 1 July 2026 for miscellaneous unspecified activities (Decreto 4122/2025, art. 2; Decreto 6225/2026, arts. 1-2). Several benefits and contribution bases are indexed on it.",
  "source": "Decreto N° 6225 por el cual se dispone el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado, arts. 1 y 2",
  "terme": "Legal minimum wage"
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
