# Données IPS et Caja Fiscal pour les figures d'index — note documentaire (2026-12-18)

Statut : lecture seule ; PDF locaux déjà dans `~/data/policy-guides-sources/paraguay/corpus/{mtess,mef}/` (rien de nouveau téléchargé).
Les valeurs sont **lues** dans les pièces (pdftotext), jamais calculées.

## 1. Séries trouvées (sources primaires, V = vérifié sur pièce)

### 1.1 Effectifs, IPS et Caja Fiscal, 2020-2024 — V
- Document : MTESS, DGSS, *Boletín Estadístico de Seguridad Social 2025* (déc. 2026 ; PDF `corpus/mtess/boletin-seguridad-social-2025.pdf`). Données issues des registres administratifs des caisses ; stock de décembre (ou oct.-nov. à défaut). Le bulletin 2024 couvre 2020-2023 (mêmes valeurs ; les totaux « toutes caisses » ont été révisés).
- **IPS, Cuadro 2** (p. imprimée 14, pdf p. 17), personnes :

| | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Cotizantes activos | 557.564 | 608.074 | 699.728 | 726.972 | 799.664 |
| Jubilados/pensionados | 61.962 | 64.236 | 69.669 | 76.105 | 90.280 |

- **Caja Fiscal, Cuadro 12** (p. imprimée ~33, pdf p. 36) :

| | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Cotizantes | 215.465 | 217.420 | 219.043 | 222.688 | 222.795 |
| Jubilados/pensionados | 67.339 | 67.797 | 70.619 | 74.330 | 78.967 |

- **Cuadros 67 et 68** (p. 122, pdf p. 125) : mêmes séries pour IPS, Fiscal, Bancaria, Municipal, ANDE, CAJUBI, Ferroviaria ; total toutes caisses 2024 : 1.050.347 cotizantes, 180.211 pensionnés. Cuadro 69 : ratio actifs/passifs (IPS 8,86 ; Fiscal 2,82 en 2024).
- Ruptures : le Cuadro 2 du bulletin 2025 note « casos no clasificados » exclus en 2024 pour certaines répartitions (voir figures). CAJUBI 2022 manquant (case vide).
- **Pas de 2015-2019 ni de 2025 dans ce bulletin pour l'IPS.**

### 1.2 Caja Fiscal, effectifs par secteur à déc. 2025 — V
- MEF, *Informe de las Finanzas Públicas 2025* (`corpus/mef/ifp-2025.pdf`), §4.1.1, **Tabla 32** (p. 66) : source MEF-DGJP, déc. 2025. Aportantes 237.853 ; jubilados et pensionados 83.437 (ratio 2,9). Par secteur (aportantes / pasivos) : Administración Pública 83.697 / 20.669 ; Magistrados 3.007 / 954 ; Magisterio 82.292 / 40.344 ; Docentes universitarios 13.176 / 2.051 ; FFAA 17.315 / 8.649 ; Policía 38.366 / 10.770.
- Écart à signaler : l'étude actuarielle (Informe de Evaluación Actuarial, janv. 2026, `corpus/mef/informe-actuarial-caja-fiscal-2026-01-30.pdf`, §3.2.2, Gráfico 7, p. 24-25) compte des **aportes, pas des personnes** (double compte si deux régimes) : 192.568 (2019), 198.922 (2020), 205.237 (2021), 219.355 (2022), 232.631 (2023). Ne pas raccorder à MTESS (222.688 en 2023). Étude basée sur les données au 31-12-2023.

### 1.3 Caja Fiscal, solde par secteur, 2021-2025 — V
- MEF IFP 2025, **Tabla 33** (p. 67), source MEF-DGJP (SICO), millions USD : Total −167 (2021), −126 (2022), −156 (2023), −294 (2024), −379 (2025) ; % PIB −0,4 / −0,3 / −0,4 / −0,7 / −0,8. Civil : −30, 12, 2, −114, −170 ; Non civil : −137, −138, −158, −179, −210. Détail par sector dans la table. Texte : déficit 2025 = 40,3 % du déficit de l'Administration Centrale.
- Reprise dans l'étude actuarielle, Tabla 34 (« Resultados por Régimen ») : 2024 −294, 2025 −380 (« ya observados », DGJP) ; 2026-2031 = projections (ne pas mélanger).
- Gráfico 64 (p. 68) : % du PIB depuis 2011 (graphique, valeurs non lues).

### 1.4 Caja Fiscal, cotisations et pensions en guaraníes, 2025-2031 — V (2025 seul observé)
- MEF IFP 2025, **Tabla 34** (p. 69), « Flujo de Caja de Jubilaciones », milliards de PYG : 2025 aportes 3.320 ; jubilaciones 6.335 ; déficit −3.015 (FF10 : 1.745 ; FF30 : 1.270). 2026E-2031E = projections MFMP.
- Série plus longue **non identique en périmètre** (Administración Central, MEFP 2001), `corpus/mef/mefp2001-ac-2003-2025-anual.xlsx`, onglet « Serie », unité « miles de millones de guaraníes », 2003-2025, lignes « Contribuciones sociales » et « Prestaciones de la seguridad social » : contributions 2022 = 3.630 ; 2023 = 3.709,6 ; 2024 = 3.240,2 ; 2025 = 3.376,8 ; prestations 2022 = 4.761,0 ; 2023 = 5.318,7 ; 2024 = 5.873,8 (*lecture de colonne par rang : 2025 = dernier chiffre non nul ; à confirmer sur la ligne d'en-tête 11 avant usage — **NV**) . La ligne couvre toute l'Administration Centrale (pas seulement la Caja Fiscal) et la rupture 2023→2024 des contributions est inexpliquée : **NV**, ne pas la présenter comme « Caja Fiscal » sans la page de définition du MEF.
- Aussi `situfin-1980-2022.xlsx` : ligne « Contribución al Fondo de Jubilación » (1980-2021) — série ancienne de l'AC, non explorée plus avant.

## 2. IPS : recettes de cotisations et dépenses de pensions
- **Inaccessible depuis ce poste** : `portal.ips.gov.py` (curl : timeout 40 s sur les PDF 1689606864 [compendio], 1513090445 [Anuario 2016], 1736963620 [rendición de cuentas 2024] ; web_fetch : « fetch failed » ; `transpariencia.php?t=38` ejecución presupuestaria : timeout). Aucune lecture.
- **Seule valeur trouvée (secondaire, presse, NV)** : Última Hora, 09-01-2026, citant l'*Informe actuarial 2024-2100 du Fondo Común de Jubilaciones y Pensiones* de l'IPS : en 2024, ingresos (aportes obrero-patronales) G. 4,491 billones ; egresos (jubilaciones et pensiones, BAA inclus, rentes du Fondo exclues) G. 4,965 billones ; déficit courant G. 474.496 millions ; ~87.000 prestations en déc. 2024 (le MTESS donne 90.280 : définitions différentes). Série 2018-2024 existe dans le rapport (graphique) — **pièce primaire à obtenir** (ips.gov.py).
- Autres indices IPS (presse sur l'Anuario Estadístico 2025 de l'IPS : cobertura 52 %) : ratioparaguay.com.py, economia.com.py, ultimahora.com — non lus ; l'Anuario 2025 est la source-cible pour cotizantes/jubilados 2025 et années antérieures.
- Cotisations IPS dans les comptes publics : MEF IFP 2025, Tabla 3 (Gobierno General, Mm PYG) donne seulement les totaux (non ventilés par IPS) ; le texte attribue le surplus de la seguridad social « principalmente » aux contributions IPS (p. 32). La ventilation IPS est dans les Anexos MEF « Entidades de Seguridad Social » (Tabla 41-42, p. 82-83, bilans, **pas** flux) : pas de flux IPS trouvé dans l'IFP.

## 3. Séries absentes (à rendre en trou honnête)
- IPS 2015-2019 et 2025 : effectifs ; IPS 2015-2023 et 2025 : recettes/dépenses. Cause : portail IPS inaccessible ; MTESS bulletins 2024-2025 ne couvrent que 2020-2024.
- Caja Fiscal effectifs 2015-2019 : les bulletins antérieurs du MTESS (2022, 2023 ?) pourraient les donner ; non cherchés sur mtess.gov.py (`documentos_dol`).
- Caja Fiscal recettes/dépenses avant 2021 et 2021-2024 en Gs : IFP 2021-2024 (déjà `ifp-2024.pdf` en local, **non lu** ici pour cette série), Informes de Finanzas Públicas des années antérieures.

## 4. Pour le backlog
1. Récupérer l'*Anuario Estadístico IPS* (2023, 2024, 2025) et l'*Informe actuarial FCJP 2024-2100* via un navigateur ou autre accès (réseau IPS) ; fiche `ips-anuario-estadistico`.
2. Lire `ifp-2024.pdf` (Caja Fiscal, effectifs et flux 2024) et chercher les IFP 2019-2023 pour Tabla « Caja de Jubilaciones » en PYG ; fiche `mef-ifp-caja-fiscal-serie`.
3. Chercher les bulletins MTESS antérieurs (2019-2023) : `mtess.gov.py` « Boletín Estadístico de Seguridad Social ».
4. Établir la nature de « Contribuciones sociales » / « Prestaciones » de la MEFP 2001 (AC) avant d'en faire une série Caja Fiscal.
5. Registre : ajouter `mtess-boletin-seguridad-social-2025` et `mef-ifp-2025` s'ils manquent ; catalog.yml à proposer : `ips.cotizantes`, `ips.jubilados_pensionados`, `cajafiscal.cotizantes`, `cajafiscal.pasivos`, `cajafiscal.saldo`.
6. Les pages imprimées ci-dessus (Cuadro 12 : ~33 ; Gráfico 7 : 24-25) sont déduites des pieds de page : à re-vérifier à l'ouverture du PDF.

## 5. Références candidates
```json
[
 {"id":"mtess-boletin-seguridad-social-2025","type":"report","title":"Boletín Estadístico de Seguridad Social 2025","author":[{"literal":"Ministerio del Trabajo, Empleo y Seguridad Social, Dirección General de Seguridad Social"}],"issued":{"date-parts":[[2026]]},"URL":"https://www.mtess.gov.py/wp-content/uploads/2025/11/documentos_dol/"},
 {"id":"mef-informe-finanzas-publicas-2025","type":"report","title":"Informe de las Finanzas Públicas de la República del Paraguay 2025","author":[{"literal":"Ministerio de Economía y Finanzas"}],"issued":{"date-parts":[[2026]]},"URL":"https://www.mef.gov.py"},
 {"id":"mef-informe-actuarial-caja-fiscal-2026","type":"report","title":"Informe de Evaluación Actuarial del Sistema de Jubilaciones y Pensiones del Sector Público","author":[{"literal":"Ministerio de Economía y Finanzas"}],"issued":{"date-parts":[[2026,1]]},"URL":"https://www.mef.gov.py"}
]
```
(URL exacte à reprendre de `sources/<source>-provenance.csv` ; clés à confronter à `references.json`.)
