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
 "canasta-familiar": {
  "autre": "Canasta familiar",
  "definition": "Basic foods taxed at 5 % VAT: rice, noodles, vegetable oil, yerba mate, milk, eggs, flour and iodised salt (art. 90 c); composition specified by Decreto 3107/2019, Anexo, art. 23.",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 90 c)",
  "terme": "Family basket (canasta familiar)"
 },
 "dnit": {
  "acronyme": "DNIT",
  "autre": "Dirección Nacional de Ingresos Tributarios",
  "definition": "Paraguay's tax and customs administration, created by Ley 7143/2023 as an autonomous public body (art. 1). It took over the Subsecretaría de Estado de Tributación (SET) and the customs directorate, now its Gerencia General de Impuestos Internos and Gerencia General de Aduanas (arts. 5 and 23); in force from August 2023 (Decreto 82/2023).",
  "source": "Ley N° 7143 Que crea la Dirección Nacional de Ingresos Tributarios, arts. 1 y 23",
  "terme": "National Directorate of Tax Revenue (DNIT)"
 },
 "familiares-a-cargo": {
  "autre": "Familiares a cargo",
  "definition": "Persons whose personal expenses the taxpayer may deduct: spouse who is not a taxpayer, minor children or siblings, adult students, ascendants and in-laws whose income does not exceed G. 30,000,000 a year, and persons with a maintenance claim or a disability (art. 65).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 65",
  "terme": "Dependent family members"
 },
 "idu": {
  "acronyme": "IDU",
  "autre": "Impuesto a los Dividendos y a las Utilidades",
  "definition": "Tax on dividends and profits distributed, at 8 % for resident and 15 % for non-resident beneficiaries (art. 43); for resident individuals it is a single and final payment (art. 41).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, arts. 40-46",
  "terme": "Dividend and profit tax"
 },
 "irp": {
  "acronyme": "IRP",
  "autre": "Impuesto a la Renta Personal",
  "definition": "Annual tax on the income of individuals (Ley 6380/2019, art. 47), settled separately for two categories: income from personal services (IRP-RSP) and income and gains from capital (IRP-RGC).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 47",
  "terme": "Personal income tax"
 },
 "irp-rgc": {
  "acronyme": "IRP-RGC",
  "autre": "Rentas y ganancias del capital",
  "definition": "Category of the personal income tax on capital income and gains not subject to the dividend and profit tax (art. 57), at 8 % (art. 60) on presumed bases (art. 59).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 57",
  "terme": "IRP on capital income and gains"
 },
 "irp-rsp": {
  "acronyme": "IRP-RSP",
  "autre": "Rentas derivadas de la prestación de servicios personales",
  "definition": "Category of the personal income tax on income of Paraguayan source from personal work, salaried or not (art. 62). It applies once gross income of the year exceeds G. 80,000,000.",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 62",
  "terme": "IRP on personal service income"
 },
 "isc": {
  "acronyme": "ISC",
  "autre": "Impuesto Selectivo al Consumo",
  "definition": "Excise tax on the goods listed in the law (tobacco, beverages, high-energy packaged foods, petroleum fuels and a few others), levied once, on import or on the first sale of goods produced in Paraguay (arts. 107, 115-119); the law sets maximum rates and the executive sets the rates applied by decree (art. 120). Created by Ley 125/1991.",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional (Libro I, Título II: Impuesto Selectivo al Consumo), arts. 107, 115-120",
  "terme": "Selective consumption tax"
 },
 "iva": {
  "acronyme": "IVA",
  "autre": "Impuesto al Valor Agregado",
  "definition": "Tax on the sale of goods, on services other than salaried personal services, and on imports (art. 80); general rate 10 %, reduced rate 5 % (art. 90). Created by Ley 125/1991.",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, arts. 80-106",
  "terme": "Value added tax"
 },
 "iva-credito": {
  "autre": "IVA Crédito",
  "definition": "Tax paid on purchases, imports and withholdings that may be deducted from the output tax (art. 88), subject to use for taxable transactions, real expense and a compliant invoice (art. 89). For personal-service providers, input tax on vehicles is deductible up to 30 %.",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, arts. 88-89",
  "terme": "Input VAT (IVA Crédito)"
 },
 "iva-debito": {
  "autre": "IVA Débito",
  "definition": "Tax charged on the taxable transactions of the month, from which the input tax (IVA Crédito) is deducted to obtain the amount payable (arts. 86-88).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, arts. 86-88",
  "terme": "Output VAT (IVA Débito)"
 },
 "monto-no-alcanzado": {
  "acronyme": "MNA",
  "autre": "Monto No Alcanzado",
  "definition": "Gross annual income threshold of G. 80,000,000 above which a person becomes liable to the IRP on personal service income (art. 62).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, art. 62",
  "terme": "Non-reached amount"
 },
 "pago-unico-definitivo": {
  "autre": "Pago único y definitivo",
  "definition": "Payment made by withholding or collection at source that discharges the tax on the income concerned: dividends of resident individuals under the IDU (art. 41), lottery prizes and some other capital income under the IRP-RGC (art. 61).",
  "source": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional, arts. 41, 61",
  "terme": "Single and final payment"
 },
 "rango-no-incidido": {
  "autre": "Rango no incidido",
  "definition": "Band of income not taxed under the 2012 regime, set at 10 monthly minimum wages the first year and reduced by one a year down to 3 (Ley 2421/2004, art. 15.2 as rewritten by Ley 4673/2012).",
  "source": "Ley N° 4673 Que modifica y amplía disposiciones de la creación del Impuesto a la Renta del Servicio de Carácter Personal, art. 1 (art. 15.2 nuevo de la Ley 2421/2004)",
  "terme": "Untaxed range (before 2020)"
 },
 "renta-servicio-personal": {
  "autre": "Impuesto a la Renta del Servicio de Carácter Personal",
  "definition": "Former personal income tax created by chapter III of Ley 2421/2004 and rewritten by Ley 4673/2012; repealed on 1 January 2020 and replaced by the IRP (Ley 6380/2019, art. 153).",
  "source": "Ley N° 4673 Que modifica y amplía disposiciones de la creación del Impuesto a la Renta del Servicio de Carácter Personal, art. 1",
  "terme": "Tax on personal-service income (before 2020)"
 },
 "saldo-tecnico": {
  "autre": "Saldo técnico",
  "definition": "Excess of input VAT over output VAT in a month, carried forward to later periods without a right to refund, except for exporters (Ley 6380, art. 88; Decreto 3107/2019, Anexo, art. 20).",
  "source": "Decreto N° 3107/2019 por el cual se reglamenta el Impuesto al Valor Agregado (IVA) establecido en la Ley N° 6380/2019, Anexo, art. 20",
  "terme": "Technical balance"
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
