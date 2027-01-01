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
 "canasta-familiar": {
  "autre": "Family basket (canasta familiar)",
  "definition": "Alimentos básicos gravados con IVA del 5 %: arroz, fideos, aceite vegetal, yerba mate, leche, huevos, harina y sal yodada (art. 90 c); su composición precisa el Decreto 3107/2019, Anexo, art. 23.",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 90 c)",
  "terme": "Canasta familiar"
 },
 "dnit": {
  "acronyme": "DNIT",
  "autre": "National Directorate of Tax Revenue (DNIT)",
  "definition": "Administración tributaria y aduanera del Paraguay, creada por la Ley 7143/2023 como ente autárquico y autónomo (art. 1). Absorbe la Subsecretaría de Estado de Tributación (SET) y la Dirección Nacional de Aduanas, hoy Gerencia General de Impuestos Internos y Gerencia General de Aduanas (arts. 5 y 23); vigente desde agosto de 2023 (Decreto 82/2023).",
  "source": "Ley N° 7143 Que crea la Dirección Nacional de Ingresos Tributarios, arts. 1 y 23",
  "terme": "Dirección Nacional de Ingresos Tributarios"
 },
 "familiares-a-cargo": {
  "autre": "Dependent family members",
  "definition": "Personas cuyos gastos personales puede deducir el contribuyente: cónyuge no contribuyente, hijos o hermanos menores, hijos mayores estudiantes, ascendientes y suegros con ingresos de hasta G. 30.000.000 anuales, y personas con obligación alimentaria o discapacidad (art. 65).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 65",
  "terme": "Familiares a cargo"
 },
 "idu": {
  "acronyme": "IDU",
  "autre": "Dividend and profit tax",
  "definition": "Impuesto sobre dividendos y utilidades distribuidos, con tasa del 8 % para beneficiarios residentes y del 15 % para no residentes (art. 43); para personas físicas residentes es pago único y definitivo (art. 41).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, arts. 40-46",
  "terme": "Impuesto a los Dividendos y a las Utilidades"
 },
 "irp": {
  "acronyme": "IRP",
  "autre": "Personal income tax",
  "definition": "Impuesto anual sobre las rentas de las personas físicas (Ley 6380/2019, art. 47), que se liquida por separado en dos categorías: rentas de servicios personales (IRP-RSP) y rentas y ganancias del capital (IRP-RGC).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 47",
  "terme": "Impuesto a la Renta Personal"
 },
 "irp-rgc": {
  "acronyme": "IRP-RGC",
  "autre": "IRP on capital income and gains",
  "definition": "Categoría del Impuesto a la Renta Personal que grava las rentas y ganancias del capital no alcanzadas por el impuesto a los dividendos y utilidades (art. 57), con tasa del 8 % (art. 60) sobre bases presuntas (art. 59).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 57",
  "terme": "Rentas y ganancias del capital"
 },
 "irp-rsp": {
  "acronyme": "IRP-RSP",
  "autre": "IRP on personal service income",
  "definition": "Categoría del Impuesto a la Renta Personal que grava las rentas de fuente paraguaya del trabajo personal, en relación de dependencia o no (art. 62); se paga cuando el ingreso bruto supera G. 80.000.000.",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 62",
  "terme": "Rentas derivadas de la prestación de servicios personales"
 },
 "isc": {
  "acronyme": "ISC",
  "autre": "Selective consumption tax",
  "definition": "Impuesto sobre los bienes enumerados en la ley (tabaco, bebidas, productos envasados de alto contenido calórico, combustibles derivados del petróleo y algunos otros), que se aplica una sola vez, en la importación o en la primera enajenación de los bienes de producción nacional (arts. 107, 115-119); la ley fija tasas máximas y el Poder Ejecutivo fija por decreto las tasas aplicadas (art. 120). Creado por la Ley 125/1991.",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional (Libro I, Título II: Impuesto Selectivo al Consumo), arts. 107, 115-120",
  "terme": "Impuesto Selectivo al Consumo"
 },
 "iva": {
  "acronyme": "IVA",
  "autre": "Value added tax",
  "definition": "Impuesto que grava la enajenación de bienes, la prestación de servicios, excluidos los personales en relación de dependencia, y la importación de bienes (art. 80); tasa general del 10 % y tasa del 5 % (art. 90). Creado por la Ley 125/1991.",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, arts. 80-106",
  "terme": "Impuesto al Valor Agregado"
 },
 "iva-credito": {
  "autre": "Input VAT (IVA Crédito)",
  "definition": "Impuesto de las compras, importaciones y retenciones que se descuenta del IVA Débito (art. 88), con afectación a operaciones gravadas, gasto real y comprobante conforme (art. 89). Para los prestadores de servicios personales, el crédito por autovehículos llega hasta el 30 %.",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, arts. 88-89",
  "terme": "IVA Crédito"
 },
 "iva-debito": {
  "autre": "Output VAT (IVA Débito)",
  "definition": "Impuesto correspondiente a las operaciones gravadas del mes, del cual se deduce el IVA Crédito para obtener el impuesto a pagar (arts. 86-88).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, arts. 86-88",
  "terme": "IVA Débito"
 },
 "monto-no-alcanzado": {
  "acronyme": "MNA",
  "autre": "Non-reached amount",
  "definition": "Umbral de ingresos brutos anuales de G. 80.000.000 a partir del cual una persona queda alcanzada por el IRP de servicios personales (art. 62). La ley dice «sea superior a G. 80.000.000»; la denominación procede del uso administrativo (fuente por precisar).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 62",
  "terme": "Monto No Alcanzado"
 },
 "pago-unico-definitivo": {
  "autre": "Single and final payment",
  "definition": "Pago por retención o percepción que cancela el impuesto sobre la renta de que se trata: dividendos de personas físicas residentes en el IDU (art. 41), premios de loterías y otras rentas del capital en el IRP-RGC (art. 61).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, arts. 41, 61",
  "terme": "Pago único y definitivo"
 },
 "rango-no-incidido": {
  "autre": "Untaxed range (before 2020)",
  "definition": "Tramo de ingresos no gravado en el régimen de 2012: 10 salarios mínimos mensuales el primer año, reducido en uno por año hasta 3 (Ley 2421/2004, art. 15.2 según Ley 4673/2012).",
  "source": "Ley N° 4673 Que modifica y amplía disposiciones de la creación del Impuesto a la Renta del Servicio de Carácter Personal, art. 1 (art. 15.2 nuevo de la Ley 2421/2004)",
  "terme": "Rango no incidido"
 },
 "renta-servicio-personal": {
  "autre": "Tax on personal-service income (before 2020)",
  "definition": "Antiguo impuesto personal creado por el Capítulo III de la Ley 2421/2004 y reformado por la Ley 4673/2012; derogado y sustituido por el IRP de la Ley 6380/2019 (art. 153).",
  "source": "Ley N° 4673 Que modifica y amplía disposiciones de la creación del Impuesto a la Renta del Servicio de Carácter Personal, art. 1",
  "terme": "Impuesto a la Renta del Servicio de Carácter Personal"
 },
 "saldo-tecnico": {
  "autre": "Technical balance",
  "definition": "Excedente del IVA Crédito sobre el IVA Débito de un período, que se traslada a los períodos siguientes sin derecho a devolución, salvo para los exportadores (Ley 6380, art. 88; Decreto 3107/2019, Anexo, art. 20).",
  "source": "Decreto N° 3107/2019 por el cual se reglamenta el Impuesto al Valor Agregado (IVA) establecido en la Ley N° 6380/2019, Anexo, art. 20",
  "terme": "Saldo técnico"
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
