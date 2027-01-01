// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "asignacion-mensual": {
  "autre": "Monthly allowance",
  "definition": "Monto mensual de la pensión universal: no menor al 25 % del salario mínimo legal vigente, con reajuste automático (Ley 7322/2024, art. 3).",
  "source": "Ley N° 7322 que establece la pensión universal para las personas adultas mayores y dispone beneficios de acceso e inclusión, art. 3",
  "terme": "Asignación mensual"
 },
 "bono-alimentario": {
  "autre": "Food allowance (bono alimentario)",
  "definition": "Parte fija de la transferencia de Tekoporã, que se paga por familia: G. 112.500 según el Ministerio de Desarrollo Social.",
  "source": "Resolución MDS N° 433/2024 que abroga la Resolución N° 563/2016 y aprueba el Manual Operativo del Programa Tekoporã, Anexo I, § 1.1.4",
  "terme": "Bono alimentario"
 },
 "bono-familiar": {
  "autre": "Family bonus",
  "definition": "Parte variable de la transferencia de Tekoporã: G 50.000 por participante —hasta cuatro niños o adolescentes de 0 a 18 años, una mujer embarazada, un adulto mayor y una persona con discapacidad leve— y G 187.500 por persona con discapacidad severa, hasta dos (MDS).",
  "source": "Resolución MDS N° 433/2024 que abroga la Resolución N° 563/2016 y aprueba el Manual Operativo del Programa Tekoporã, Anexo I, § 1.1.4",
  "terme": "Bono familiar"
 },
 "conae": {
  "acronyme": "CONAE",
  "autre": "National School Feeding Council",
  "definition": "Consejo creado por la Ley 7264/2024 que rige el Fondo Nacional de Alimentación Escolar; está presidido por el Ministerio de Desarrollo Social (Ley 7264/2024, arts. 3-4).",
  "source": "Ley N° 7264 que crea el Fondo Nacional de Alimentación Escolar para la Universalización Equitativa de la Alimentación Escolar (Hambre Cero en Nuestras Escuelas y Sistema Educativo), arts. 3-4",
  "terme": "Consejo Nacional de Alimentación Escolar"
 },
 "corresponsabilidades": {
  "autre": "Co-responsibilities",
  "definition": "Compromisos de la familia beneficiaria de una transferencia monetaria condicionada: asistencia escolar de los hijos, vacunación de los niños menores de 15 años, control prenatal y exámenes médicos anuales, mediante un acta de compromiso (Ley 4087/2011, art. 4).",
  "source": "Ley N° 4087 de regulación de transferencias monetarias condicionadas, art. 4",
  "terme": "Corresponsabilidades"
 },
 "dnit": {
  "acronyme": "DNIT",
  "autre": "National Directorate of Tax Revenue (DNIT)",
  "definition": "Administración tributaria y aduanera del Paraguay, creada por la Ley 7143/2023 como ente autárquico y autónomo (art. 1). Absorbe la Subsecretaría de Estado de Tributación (SET) y la Dirección Nacional de Aduanas, hoy Gerencia General de Impuestos Internos y Gerencia General de Aduanas (arts. 5 y 23); vigente desde agosto de 2023 (Decreto 82/2023).",
  "source": "Ley N° 7143 Que crea la Dirección Nacional de Ingresos Tributarios, arts. 1 y 23",
  "terme": "Dirección Nacional de Ingresos Tributarios"
 },
 "fonae": {
  "acronyme": "FONAE",
  "autre": "National School Feeding Fund",
  "definition": "Fondo creado por la Ley 7264/2024 como «patrimonio de afectación fiscal blindado», destinado exclusivamente a la alimentación escolar; recibe asignaciones del Presupuesto General de la Nación y el 80 % de los recursos de Itaipú de la Nota Reversal N° 4 de 2009 (Ley 7264/2024, arts. 1-2).",
  "source": "Ley N° 7264 que crea el Fondo Nacional de Alimentación Escolar para la Universalización Equitativa de la Alimentación Escolar (Hambre Cero en Nuestras Escuelas y Sistema Educativo), arts. 1-2",
  "terme": "Fondo Nacional de Alimentación Escolar"
 },
 "fondo-pension-universal": {
  "autre": "Universal Pension Fund",
  "definition": "Fondo de la pensión universal, financiado con «ingresos genuinos» de la DNIT, inscrito en el presupuesto bajo un objeto de gasto propio y que no puede reducirse; recibe los saldos del antiguo Fondo de Pensión Alimentaria (Ley 7322/2024, arts. 7, 8 y 17).",
  "source": "Ley N° 7322 que establece la pensión universal para las personas adultas mayores y dispone beneficios de acceso e inclusión, arts. 7 y 8",
  "terme": "Fondo de Pensión Universal"
 },
 "hambre-cero": {
  "autre": "Zero Hunger",
  "definition": "Programa de alimentación escolar «Hambre Cero en Nuestras Escuelas», financiado por el Fondo Nacional de Alimentación Escolar creado por la Ley 7264/2024; el Decreto 1584/2024 lo extiende a todos los estudiantes matriculados en educación inicial, escolar básica y media, en instituciones del sector público o privado subvencionado, todos los días del año lectivo.",
  "source": "Decreto N° 1584 por el cual se reglamenta la Ley N° 7264/2024 (Hambre Cero en Nuestras Escuelas y Sistema Educativo), arts. 3-4",
  "terme": "Hambre Cero"
 },
 "incorporacion-gradual": {
  "autre": "Gradual incorporation",
  "definition": "Ingreso a la pensión universal de las personas de la lista de potenciales beneficiarios del mayor al menor según la disponibilidad presupuestaria, con al menos 30.000 nuevos beneficiarios por año (Ley 7322/2024, arts. 5, 6 y 9).",
  "source": "Ley N° 7322 que establece la pensión universal para las personas adultas mayores y dispone beneficios de acceso e inclusión, arts. 5, 6 y 9",
  "terme": "Incorporación gradual"
 },
 "mds": {
  "acronyme": "MDS",
  "autre": "Ministry of Social Development (MDS)",
  "definition": "Ministerio a cargo de la pensión universal para las personas adultas mayores y del programa Tekoporã, creado en 2018 al elevar a rango ministerial la Secretaría de Acción Social (Ley 6137/2018).",
  "source": "Ley N° 6137 que eleva al rango de Ministerio a la Secretaría de Acción Social y pasa a denominarse Ministerio de Desarrollo Social",
  "terme": "Ministerio de Desarrollo Social"
 },
 "pension-alimentaria": {
  "autre": "Food pension for older persons (before 2024)",
  "definition": "Pensión anterior para adultos mayores creada por la Ley 3728/2009: una pensión mensual no menor a la cuarta parte del salario mínimo para los paraguayos naturales mayores de 65 años, en situación de pobreza y residentes en el país (art. 1), en vigor doce meses después de su promulgación del 24 de agosto de 2009 (art. 9); tenía fondo propio, y la Ley 7322/2024 la derogó en favor de la pensión universal (arts. 17 y 19).",
  "source": "Ley N° 7322 que establece la pensión universal para las personas adultas mayores y dispone beneficios de acceso e inclusión, arts. 17 y 19",
  "terme": "Pensión alimentaria para las personas adultas mayores"
 },
 "pension-universal": {
  "autre": "Universal pension for older persons",
  "definition": "Pensión mensual no contributiva para mayores de 65 años (desde los 60 con discapacidad severa y los 55 en comunidades indígenas), a cargo del Ministerio de Desarrollo Social; excluye a quien percibe salario o jubilación, aporta a la seguridad social, es contribuyente del impuesto a la renta o posee más de treinta cabezas de ganado (Ley 7322/2024, arts. 3 y 12).",
  "source": "Ley N° 7322 que establece la pensión universal para las personas adultas mayores y dispone beneficios de acceso e inclusión, arts. 3 y 12",
  "terme": "Pensión universal para las personas adultas mayores"
 },
 "precio-tope": {
  "autre": "ceiling price (per ration)",
  "definition": "Límite máximo, fijado por departamento en el anexo 1 de la Resolución CONAE 053/2024, del precio referencial de una ración en las licitaciones públicas; según la Resolución CONAE 001/2025 (art. 1), el precio adjudicado puede superar el precio referencial en un 5 % como máximo.",
  "source": "Resolución CONAE N.° 053/2024 por la cual se aprueban los lineamientos para los servicios de alimentación escolar, en el marco del Programa de Alimentación Escolar Hambre Cero en las Escuelas (PAE-H0) V2, anexo 1",
  "terme": "precio tope"
 },
 "racion": {
  "autre": "ration",
  "definition": "Comida servida a un estudiante en un día de clase en el marco de Hambre Cero (Decreto 1584/2024); su contenido energético lo fija la Resolución CONAE 053/2024 como una parte del valor calórico total del día.",
  "source": "Decreto N° 1584 por el cual se reglamenta la Ley N° 7264/2024 (Hambre Cero en Nuestras Escuelas y Sistema Educativo), arts. 4-5",
  "terme": "ración"
 },
 "sml": {
  "acronyme": "SML",
  "autre": "Legal minimum wage",
  "definition": "Remuneración mínima mensual de los trabajadores del sector privado, fijada por decreto: G. 2.899.048 al mes desde el 1 de julio de 2025 y G. 3.044.000 desde el 1 de julio de 2026 para actividades diversas no especificadas (Decreto 4122/2025, art. 2; Decreto 6225/2026, arts. 1 y 2). Varias prestaciones y bases de aportes se indexan sobre él.",
  "source": "Decreto N° 6225 por el cual se dispone el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado, arts. 1 y 2",
  "terme": "Salario mínimo legal"
 },
 "tekopora": {
  "autre": "Tekoporã (Tekoporã Mbarete)",
  "definition": "Programa de transferencias monetarias condicionadas del Ministerio de Desarrollo Social para familias en situación de pobreza y pobreza extrema, en marcha desde 2005 según la CEPAL y regulado por la Ley 4087/2011 desde 2011; conocido hoy como Tekoporã Mbarete.",
  "source": "Tekoporã – Programas",
  "terme": "Tekoporã"
 },
 "tmc": {
  "acronyme": "TMC",
  "autre": "Conditional cash transfers",
  "definition": "Subsidios directos en dinero a hogares pobres y extremadamente pobres, sujetos a condiciones como la asistencia escolar y los controles de salud (Ley 4087/2011, arts. 1 y 4).",
  "source": "Ley N° 4087 de regulación de transferencias monetarias condicionadas, arts. 1 y 4",
  "terme": "Transferencias monetarias condicionadas"
 },
 "vct": {
  "acronyme": "VCT",
  "autre": "total energy intake",
  "definition": "Aporte energético total del día, que la Resolución CONAE 053/2024 reparte entre los tiempos de comida: desayuno 20 %, colación 10 %, almuerzo 25 %, merienda 20 % y cena 25 %.",
  "source": "Resolución CONAE N.° 053/2024 por la cual se aprueban los lineamientos para los servicios de alimentación escolar, en el marco del Programa de Alimentación Escolar Hambre Cero en las Escuelas (PAE-H0) V2, anexo, cuadro 1",
  "terme": "valor calórico total"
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
