// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "asignacion-mensual": {
  "autre": "Asignación mensual",
  "definition": "Monthly amount of the universal pension: not less than 25 % of the legal minimum wage in force, adjusted automatically (Ley 7322/2024, art. 3).",
  "source": "Ley N° 7322 que establece la pensión universal para las personas adultas mayores y dispone beneficios de acceso e inclusión, art. 3",
  "terme": "Monthly allowance"
 },
 "bono-alimentario": {
  "autre": "Bono alimentario",
  "definition": "Fixed part of the Tekoporã transfer, paid per family: G 112,500 according to the Ministry of Social Development.",
  "source": "Resolución MDS N° 433/2024 que abroga la Resolución N° 563/2016 y aprueba el Manual Operativo del Programa Tekoporã, Anexo I, § 1.1.4",
  "terme": "Food allowance (bono alimentario)"
 },
 "bono-familiar": {
  "autre": "Bono familiar",
  "definition": "Variable part of the Tekoporã transfer: G 50,000 per participant — up to four children or adolescents aged 0 to 18, one pregnant woman, one older adult and one person with a mild disability — and G 187,500 per person with a severe disability, up to two (MDS).",
  "source": "Resolución MDS N° 433/2024 que abroga la Resolución N° 563/2016 y aprueba el Manual Operativo del Programa Tekoporã, Anexo I, § 1.1.4",
  "terme": "Family bonus"
 },
 "corresponsabilidades": {
  "autre": "Corresponsabilidades",
  "definition": "Commitments of the beneficiary family of a conditional cash transfer: school attendance of the children, vaccination of children under 15, prenatal care and annual check-ups, under a signed act of commitment (Ley 4087/2011, art. 4).",
  "source": "Ley N° 4087 de regulación de transferencias monetarias condicionadas, art. 4",
  "terme": "Co-responsibilities"
 },
 "dnit": {
  "acronyme": "DNIT",
  "autre": "Dirección Nacional de Ingresos Tributarios",
  "definition": "Paraguay's tax and customs administration, created by Ley 7143/2023 as an autonomous public body (art. 1). It took over the Subsecretaría de Estado de Tributación (SET) and the customs directorate, now its Gerencia General de Impuestos Internos and Gerencia General de Aduanas (arts. 5 and 23); in force from August 2023 (Decreto 82/2023).",
  "source": "Ley N° 7143 Que crea la Dirección Nacional de Ingresos Tributarios, arts. 1 y 23",
  "terme": "National Directorate of Tax Revenue (DNIT)"
 },
 "fondo-pension-universal": {
  "autre": "Fondo de Pensión Universal",
  "definition": "Fund of the universal pension, financed by \"ingresos genuinos\" of the DNIT, entered in the budget under a dedicated expenditure item and which may not be reduced; it receives the balances of the former food-pension fund (Ley 7322/2024, arts. 7, 8 and 17).",
  "source": "Ley N° 7322 que establece la pensión universal para las personas adultas mayores y dispone beneficios de acceso e inclusión, arts. 7 y 8",
  "terme": "Universal Pension Fund"
 },
 "hambre-cero": {
  "autre": "Hambre Cero",
  "definition": "School feeding programme \"Hambre Cero en Nuestras Escuelas\", financed by the National School Feeding Fund created by Ley 7264/2024; Decreto 1584/2024 extends it to all pupils enrolled in early, basic and secondary education in public or subsidised private schools, for every day of the school year.",
  "source": "Decreto N° 1584 por el cual se reglamenta la Ley N° 7264/2024 (Hambre Cero en Nuestras Escuelas y Sistema Educativo), arts. 3-4",
  "terme": "Zero Hunger"
 },
 "incorporacion-gradual": {
  "autre": "Incorporación gradual",
  "definition": "Entry of the persons on the list of potential beneficiaries into the universal pension from the oldest to the youngest according to budget availability, with at least 30,000 new beneficiaries a year (Ley 7322/2024, arts. 5, 6 and 9).",
  "source": "Ley N° 7322 que establece la pensión universal para las personas adultas mayores y dispone beneficios de acceso e inclusión, arts. 5, 6 y 9",
  "terme": "Gradual incorporation"
 },
 "mds": {
  "acronyme": "MDS",
  "autre": "Ministerio de Desarrollo Social",
  "definition": "Ministry in charge of the universal pension for older persons and of the Tekoporã programme, created in 2018 by raising the Social Action Secretariat to ministerial rank (Ley 6137/2018).",
  "source": "Ley N° 6137 que eleva al rango de Ministerio a la Secretaría de Acción Social y pasa a denominarse Ministerio de Desarrollo Social",
  "terme": "Ministry of Social Development (MDS)"
 },
 "pension-alimentaria": {
  "autre": "Pensión alimentaria para las personas adultas mayores",
  "definition": "Earlier pension for older persons created by Ley 3728/2009: a monthly pension of no less than one quarter of the minimum wage for Paraguayans by birth over 65, poor and resident in the country (art. 1), in force twelve months after its promulgation of 24 August 2009 (art. 9); it had its own fund, and Ley 7322/2024 repealed it in favour of the universal pension (arts. 17 and 19).",
  "source": "Ley N° 7322 que establece la pensión universal para las personas adultas mayores y dispone beneficios de acceso e inclusión, arts. 17 y 19",
  "terme": "Food pension for older persons (before 2024)"
 },
 "pension-universal": {
  "autre": "Pensión universal para las personas adultas mayores",
  "definition": "Non-contributory monthly pension for persons over 65 (from 60 with a severe disability, from 55 for Indigenous communities), run by the Ministry of Social Development; it excludes anyone who receives a salary or a pension, contributes to social security, pays income tax or owns more than thirty head of cattle (Ley 7322/2024, arts. 3 and 12).",
  "source": "Ley N° 7322 que establece la pensión universal para las personas adultas mayores y dispone beneficios de acceso e inclusión, arts. 3 y 12",
  "terme": "Universal pension for older persons"
 },
 "sml": {
  "acronyme": "SML",
  "autre": "Salario mínimo legal",
  "definition": "Monthly minimum pay of private-sector workers, set by decree: G. 2,899,048 a month from 1 July 2025 and G. 3,044,000 from 1 July 2026 for miscellaneous unspecified activities (Decreto 4122/2025, art. 2; Decreto 6225/2026, arts. 1-2). Several benefits and contribution bases are indexed on it.",
  "source": "Decreto N° 6225 por el cual se dispone el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado, arts. 1 y 2",
  "terme": "Legal minimum wage"
 },
 "tekopora": {
  "autre": "Tekoporã",
  "definition": "Conditional cash transfer programme of the Ministry of Social Development for families in poverty and extreme poverty, running since 2005 according to CEPAL and under Ley 4087/2011 since 2011; known in its present form as Tekoporã Mbarete.",
  "source": "Tekoporã – Programas",
  "terme": "Tekoporã (Tekoporã Mbarete)"
 },
 "tmc": {
  "acronyme": "TMC",
  "autre": "Transferencias monetarias condicionadas",
  "definition": "Direct cash subsidies to poor and extremely poor households, subject to conditions such as school attendance and health checks (Ley 4087/2011, arts. 1 and 4).",
  "source": "Ley N° 4087 de regulación de transferencias monetarias condicionadas, arts. 1 y 4",
  "terme": "Conditional cash transfers"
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
