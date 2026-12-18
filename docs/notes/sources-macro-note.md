# Sources macro, fiscales et de sécurité sociale — passe de repérage (18-12-2026)

Passe ponctuelle (recherche + téléchargement) : comptes nationaux (BCP), statistiques fiscales
(MEF, DNIT, OCDE), sécurité sociale (IPS, Caja Fiscal, MTESS, Superintendencia). Fichiers dans
`~/data/policy-guides-sources/paraguay/corpus/<organisme>/`. Aucun calcul maison, sauf mention
« recoupement » (division de deux chiffres publiés, signalée). Statuts : *vérifié* = ouvert et lu ;
*annoncé* = repéré (moteur de recherche, instantané) mais non ouvert ; *bloqué* = injoignable.

## 0. Résultat principal : quelle base de PIB pour les % du PIB des IFP ?

- Les ratios « % du PIB » du MEF (IFP 2024, IFP 2025, MEFP 2001 Administración Central) reposent sur
  le **PIB nominal du BCP, base 2014** (cuentas nacionales, valeur courante). Pièce : le tableur MEF
  `situfin-2025-12.xlsx`, onglet `Aux`, colonne « PIB nominal » (miles de millones de PYG) :
  2022 = 292 166,751 ; 2023 = 314 445,334 ; 2024 = 338 236,551 ; 2025 = 371 032,852 (2019 = 236 681,497 ;
  2020 = 239 914,729 ; 2021 = 270 542,156). Les valeurs 2019-2020 coïncident avec la série « PIB nominal »
  du FMI (rapport pays 24/367, extrait de recherche : 236 681 ; 239 915) — recoupement, non ouvert.
- Les IFP disent seulement que la série Gobierno General est « elaborada con base en las revisiones del
  PIB realizadas por el BCP » (IFP 2025, § 1.2.2, avant Tabla 3) ; **l'année de base n'y est pas écrite**.
  La mention « Año Base : 2014 » figure dans le document DNIT « Presión tributaria 2009-2020 » (voir §2).
- IVA, Administración Central, `mefp2001-ac-2003-2025-anual.xlsx`, onglet `% PIB`, ligne « Impuestos sobre el
  valor agregado » : 2021 5,039 ; 2022 5,186 ; 2023 5,395 ; 2024 5,731 ; 2025 5,760 (% du PIB). Onglet `Serie`
  (même ligne, milliards de PYG) : 2022 = 15 151,1 ; 2023 = 16 963,5 ; 2024 = 19 384,8 ; 2025 = 21 417,6.
- IFP 2025 Tabla 2 (classification DNIT, déclarations des contribuables (declaraciones juradas)) : IVA 2024 = 19 598 Mm PYG, 5,8 % du PIB ;
  2025 = 21 587, 5,8 %. IFP 2024 Tabla 2 : IVA 2022 = 15 178, 5,2 % ; 2023 = 17 077, 5,4 %.
  **Les suites 5,2 ; 5,4 ; 5,8 ; 5,8 sont donc celles de la Tabla 2 (famille DNIT)**, alors que la série
  SICO/MEFP 2001 donne 5,19 ; 5,40 ; 5,73 ; 5,76. Recoupement (division de deux chiffres publiés) :
  19 598 / 338 236,6 = 5,79 % ; 21 587 / 371 032,9 = 5,82 % ; 15 178 / 292 166,8 = 5,19 % ;
  17 077 / 314 445,3 = 5,43 % — cohérent avec une seule base de PIB. L'écart 5,7 / 5,8 en 2024 vient de la
  source de la recette (SICO vs DNIT), pas du PIB. IFP 2025 le dit en note de Tabla 2 : « Los datos de la
  DNIT provienen de declaraciones juradas… el SITUFIN… del SICO ».
- Hypothèse du PGN 2026 (IFP 2025, Tabla 17) : PIB nominal 392 375 (PGN) puis 402 068 (« Actual ») miles de
  millions PYG pour **2026** ; croissance nominale 8,4 %/an 2026-2031 (Tabla 26). Ne pas confondre avec 2025.
- Réserve : **la série BCP elle-même n'a pas pu être ouverte** (Cloudflare, §A). Le PIB ci-dessus est
  *relayé par le MEF* (V-secondaire pour le niveau du PIB, V pour la définition des ratios MEF).

## A. Comptes nationaux — Banco Central del Paraguay (BCP)

| Point | Constat | Statut |
|---|---|---|
| Site | www.bcp.gov.py : **HTTP 403, défi Cloudflare « Just a moment… »** pour curl (UA navigateur, Accept-Language) et pour `web_fetch` (18-12-2026), y compris les fichiers `/documents/…` et `/userfiles/…` | **bloqué** |
| Pages repérées (par moteur de recherche et instantanés Wayback) | `…/cuentas-nacionales-anuales-i631` ; `…/serie-historica-del-pib-base-2014-i643` ; `…/anexo-estadistico-` ; `…/proyeccion-del-pib` | annoncé |
| Base de référence | **Année de base 2014** (« Nuevo Año Base 2014 », « Serie histórica del PIB Base 2014 »). Extrait du document « Sistema de Cuentas Nacionales de Paraguay – Año Base 2014 » (BCP, extrait de recherche) : « incremento de 30 % en el nivel del PIB corriente, la menor volatilidad en las tasas de variación del PIB… ». Document non ouvert. | annoncé |
| Fichiers de la page « Serie histórica du PIB base 2014 » (instantané Wayback du 29-03-2025, chemin relatif `userfiles/files/`) | `PIB total, PIB per cápita desde 1950(2).xlsx` ; `PIB por tipo de gasto desde 1962(3).xlsx` ; `PIB a 14 actividades económicas desde 1962(2).xlsx` ; `PIB a 33 actividades económicas desde 1991(2).xlsx` ; `Informe Cuentas Nacionales Anuales 2023(1).pdf` ; `Presentación Cuentas Nacionales Anuales 2023(1).pdf` | annoncé ; **téléchargement échoué** (Wayback 404 pour ces fichiers, BCP 403) |
| Anexo Estadístico del Informe Económico | Fichier daté **03-11-2026** (`Anexo_Estadístico_del_Informe_Económico_03_11_2026uv.xlsx`, `…/documents/20117/2777369/…`), lien relevé sur l'instantané Wayback de `/anexo-estadistico-` du 04-11-2026 ; contenu non lu (téléchargement 404 sur Wayback, 403 en direct) | annoncé |
| Comptes par secteur institutionnel, administrations publiques | **non repérés** au BCP ; les comptes du Gobierno General sont produits par le MEF (IFP, Tabla 3) « con base en las revisiones del PIB del BCP » | lacune |
| Révisions | IFP 2025 : séries Gobierno General « actualizada… con base en las revisiones del PIB realizadas por el BCP ». Les PIB 2019-2020 du MEF (236 681 ; 239 915) diffèrent de ceux, préliminaires, du document DNIT de 2021 (236 566,7 ; 239 048,4) : **le PIB est révisé** d'un millésime à l'autre. | vérifié (deux pièces) |

Pas de copie BCP déposée dans le corpus.

## B. Statistiques fiscales

### B1. MEF (www.mef.gov.py — joignable ; economia.gov.py injoignable, voir lacunes)

Page `https://www.mef.gov.py/es/situfin` (vérifiée 18-12-2026) : liste des Informes SITUFIN mensuels (janvier 2025
→ novembre 2026, tableurs `.xlsx`), le fichier de série longue et le manuel MEFP 2001.

| Fichier (corpus/mef/) | URL | Contenu relevé | sha256 |
|---|---|---|---|
| `situfin-1980-2022.xlsx` | https://www.mef.gov.py/sites/default/files/2024-12/Situacion%20Financiera%201980-2022%281%29.xlsx | Onglet `1980_2021` : « Situación financiera – Ejercicio fiscal 1980_2022 », Administración Central, **millions de PYG**, une colonne par année 1980…2022. IVA (ligne 22) : 2020 = 11 680 549,4 ; 2021 = 13 616 434,0 ; 2022 = 15 142 031,9. Ingresos tributarios 2022 = 29 963 039,1. En-tête « Ministerio de Hacienda, Subsecretaría de Estado de Economía e Integración » (ancienne dénomination) ; IVA détaillé seulement depuis 2003 (« ===> » avant). | `3c4dea60956cc527ef8571f35e3c1a242e6856230b92356c6eb432ac6171b313` |
| `mefp2001-ac-2003-2025-anual.xlsx` | https://www.mef.gov.py/sites/default/files/2026-05/MEFP%202001%20ADMINISTRACI%C3%93N%20CENTRAL%202003-2025%20serie%20anual.xlsx | Onglets `Serie` (milliards PYG), `% PIB`, `% Var.` ; « Estado de operaciones del Gobierno – Administración Central », exécution 2003-2025\*. 2025 : ingreso total 53 219,99 ; ingresos tributarios 41 501,26 ; IVA 21 417,58 ; impôts sur le revenu 11 318,81 ; cotisations sociales 3 376,78 ; gasto total obligado 54 890,17. Ingresos tributarios, % PIB : 10,255 (2022) ; 10,097 (2023) ; 11,297 (2024) ; 11,161 (2025). | `20156867473d5ea7a0df459681a5bf19c7caad59d666059e8867c25e4967c8c9` |
| `situfin-2025-12.xlsx` | https://www.mef.gov.py/sites/default/files/2026-02/Informe%20SITUFIN%20diciembre%202025_v1.xlsx | Informe SITUFIN décembre 2025 (feuilles `Informe`, `CA Informe`, `Situfin serie mensual`, `Aux`…). **`Aux` : PIB nominal 2003-2025 et taux de change annuel** (voir §0). | `2dd8a3712a03f820e543fcca4d10d297f2d78fffbbc4ba2490637689f589853d` |
| `situfin-2026-11.pdf` | https://www.mef.gov.py/sites/default/files/2026-12/situfin_nov_2026.pdf | Synthèse SITUFIN novembre 2026 (24 p.) ; non exploitée au-delà de l'ouverture. | `6775e66425112f03612cadbd72bc711f5be154c23c150b8b61556c00eb3c8c30` |
| `panorama-macro-2024-12.pdf` | https://www.mef.gov.py/sites/default/files/2025-07/Panorama_Macroeconomico_de_Paraguay_-_Diciembre_-_2024.pdf | « Panorama Macroeconómico del Paraguay 2024 » (MEF, Viceministerio de Economía y Planificación, 197 p., un numéro par mois). Mentionne « guaraníes constantes al año 2014 ; datos del BCP » (extrait de recherche). Texte peu extractible : à lire à l'écran. | `6e78654dc31ba2db4c7e8fb38c3cb455c9a3a77c1019c2b925ee25a54c10c201` |

Distinction à retenir : SITUFIN/MEFP = recette **comptable (SICO)**, IFP Tabla 2 = recette **DNIT
(déclarations)** ; elles « difieren levemente » (IFP 2025, note de Tabla 2). Exemple IVA 2022 : 15 142 032
(SITUFIN 1980-2022) ; 15 151 118 (MEFP 2001, mai 2026) ; 15 178 (DNIT, IFP 2024). Trois valeurs, trois
millésimes ou trois sources : à ne pas mélanger dans une série.

Pistes non téléchargées : les Informes SITUFIN mensuels (jan. 2025 → nov. 2026) sur la même page ;
`MEFP2001_0.pdf`, `MH_MEFP_2001 v6_0.pdf` (manuel), `estadistica_finananzas_publicas_0.pdf` (2024-09) ;
portail de données ouvertes `https://datos.hacienda.gov.py/` (HTTP 403 depuis ce poste).

### B2. DNIT (ex-SET) — www.dnit.gov.py injoignable en direct, lisible par Wayback

- En direct : curl et `web_fetch` échouent (code 000, 18-12-2026) ; `www.set.gov.py` idem.
- **Wayback** : `http://web.archive.org/web/20261215200504/https://www.dnit.gov.py/web/portal-institucional/estadisticas`
  (instantané du 15-12-2026, 234 ko, lu). La page donne les fichiers suivants (liens `…/documents/20123/<dossier>/<nom>`) :
  - **Recaudación mensual GGII 2010-2025** (PDF), « Recaudación por Direcciones 2010 – oct. 2026 » (PDF),
    « Recaudación en concepto de ISC 2010 – oct. 2026 » (PDF), « Recaudación por Impuestos – Departamento –
    Distrito – Actividad Económica » **annuel 2016-2026** (xlsx, 11 fichiers) ;
  - **Cantidad de contribuyentes** : par département 2010-oct. 2026 (PDF), par obligation et état 2010-oct. 2026 (PDF),
    détail au 31-10-2026 (xlsx) ; par impôt sur le revenu 2003-2019 (PDF annuels) et par impôt à la consommation 2003-2019 ;
  - « 500 mayores contribuyentes » 2004-2024 ; « Presión tributaria 2009-2020 » ; « Informes de gestión » 2003-2012 ;
  - Mention d'accueil (résultat de recherche) : « al 30 de noviembre de 2026, un total de 176.262 contribuyentes del IVA ».
  - **Téléchargement par Wayback (`id_`)** : réussi pour 2 fichiers anciens ; **404 pour les fichiers 2010-2026 les plus récents**
    (non archivés comme fichiers, seule la page l'est).
- Fichiers obtenus (corpus/dnit/) :

| Fichier | Contenu | sha256 |
|---|---|---|
| `presion-tributaria-2009-2020.pdf` | « Presión tributaria » (millions PYG) : ingresos tributarios (SET + DNA) ; **PIB « Año Base : 2014 »** ; presión. 2009 : 9 139 382 / 111 030 934 / 8,2 % ; 2019 : 23 555 234 / 236 566 704 / 10,0 % ; 2020 : 22 770 457 / 239 048 436 / 9,5 % (« Monto del PIB al 22/01/2021 (preliminar) »). Source indiquée : « BCP, SET y DNA. Cifras preliminares sujetas a revisión ». Asesoría Económica/Staff. | `20b356c0c737862128d72464e464d051bfd4e90ad8a591ad7a3262e21c718173` |
| `contribuyentes-renta-2019.pdf` | « Impuestos a la renta empresarial al 31/12/2019 – cantidad de contribuyentes por impuestos y departamentos » (1 p.) : TOTAL IRACIS 193 140 ; IRAGRO 51 152 ; IRPC 266 258 ; Tributo único maquila 262 ; « un contribuyente podría registrar más de una obligación ». Source : Sistema Marangatu. **Renta empresarial, pas IRP.** | `9e93787986ed910fdec917c80118a9fea761ce96f774ff00a4af7c36f9c81963` |

- **IRP en particulier** : pas de fichier IRP par impôt obtenu. Presse (annoncé, à recouper avec la DNIT) : 346 519
  contribuyentes à déclarer l'IRP en mars 2026 (Revista PLUS, 05-03-2026) ; 265 865 obligés « IRP servicio personal » en 2025
  (ABC Color, 27-03-2025). Pour les montants : IFP 2025 Tabla 2, IRP 2024 = 504 Mm PYG (0,1 % du PIB) ; 2025 = 555.
- Autres pages DNIT repérées (annoncé) : `…/portal-institucional/irp`, `…/informes-económicos`, `…/resultados1`
  (« Informe sobre evolución de la recaudación tributaria au 31/07/2026 »), communiqué « La DNIT cierra el ejercicio 2025
  con 8,5 % de crecimiento en la recaudación acumulada ».

### B3. OCDE — recoupement (famille « comparaison internationale »)

`corpus/ocde/rev-stats-lac-2026-paraguay.pdf` (4 p.), *Revenue Statistics in Latin America and the Caribbean 2026 : Paraguay*,
https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/04/revenue-statistics-in-latin-america-and-the-caribbean-2026-country-notes_968b866c/paraguay_9144026c/c1011fb7-en.pdf
— sha256 `b8b5814ebeccad3e3671c9c64a6eb36b9d159b853d60ec187552ce367a822226`. Lu : « tax-to-GDP ratio in 2024 (15.8 %) »,
moyenne ALC 21,7 %, OCDE 34,1 % ; 14,5 % en 2023 ; 11,6 % en 2000 ; 9,5 % en 2002 (minimum) ; TVA 37,0 % des recettes fiscales,
cotisations sociales 25,0 % (2024). **Périmètre différent** des IFP (inclut les cotisations sociales : 15,8 % OCDE contre
11,3 % IFP 2024, famille « DNIT ») ; ne jamais comparer sans cette réserve. Édition 2025 (14,5 % pour 2023) : annoncé.
CEPALSTAT et FMI-GFS : **non consultés** (hors budget).

## C. Sécurité sociale

### C1. Source consolidée : MTESS, *Boletín Estadístico de Seguridad Social* (BESS) — vérifié, meilleure source du lot

Ministerio de Trabajo, Empleo y Seguridad Social, Dirección General de Seguridad Social. Registres administratifs de
**sept des huit caisses publiques** (IPS, Caja Fiscal, ANDE, Bancaria, Ferroviaria, CAJUBI, Municipal), période 2020-2024.
Données harmonisées : « podrían observarse diferencias respecto de las estadísticas publicadas por las propias instituciones »
(Presentación, p. 1).

| Fichier (corpus/mtess/) | URL | sha256 |
|---|---|---|
| `boletin-seguridad-social-2025.pdf` (7e édition, 129 p., annoncée par le MTESS le 16-04-2026, https://www.mtess.gov.py/?p=35598) | https://www.mtess.gov.py/wp-content/uploads/2025/11/documentos_dol/BOLETIN_ESTADISTICO_SEGURIDAD_SOCIAL_2025.pdf | `c1aabd33fa9e45c7842bdd41923a4a2b73ba041283f1c56e4a5bd1151e1b3911` |
| `boletin-seguridad-social-2024.pdf` (123 p.) | https://www.mtess.gov.py/wp-content/uploads/2025/11/documentos_dol/BOLET%C3%8DNESTAD%C3%8DSTICOSEGURIDADSOCIAL2024..pdf | `d21761d2d939b4bb7eefd27d6852eb91994bd053eb5db1b8b3d750ee187c41f9` |

Chiffres clés (BESS 2025, décembre de chaque année ; les totaux « difieren del boletín 2024 debido a la actualización de las cajas »,
Cuadro 67, note 3) :

| Grandeur | 2020 | 2021 | 2022 | 2023 | 2024 | Cuadro |
|---|---|---|---|---|---|---|
| IPS, cotizantes activos | 557 564 | 608 074 | 699 728 | 726 972 | 799 664 | 2 (p. 14) |
| IPS, jubilados/pensionados | 61 962 | 64 236 | 69 669 | 76 105 | 90 280 | 1-2 (p. 13-14) |
| dont vejez / sobrevivencia / invalidez / otros (2024) | | | | | 64 845 / 19 602 / 4 949 / 884 | 1 |
| Caja Fiscal, cotizantes activos | 215 465 | 217 420 | 219 043 | 222 688 | 222 795 | 12 |
| Caja Fiscal, jubilados/pensionados | 67 339 | 67 797 | 70 619 | 74 330 | 78 967 (78 913 au Cuadro 11 : « casos no clasificados » exclus) | 11-12 |
| Total 7 caisses, cotizantes | 798 606 | 852 986 | 944 802 | 977 666 | 1 050 347 | 67 (p. 122) |
| Total 7 caisses, jubilados/pensionados | 138 886 | 141 979 | 148 159 | 161 123 | 180 211 | 68 (p. 122) |
| Ratio actifs / retraités, IPS | 9,00 | 9,47 | 10,04 | 9,55 | 8,86 | 69 |
| id., Caja Fiscal | 3,20 | 3,21 | 3,10 | 3,00 | 2,82 | 69 |

Le Boletín contient aussi, par caisse : cotizantes par sexe et tranche d'âge, salaire moyen des cotisants (Caja Fiscal, Cuadro 14 ;
ANDE, Bancaria…), nombre et montant moyen des pensions de vieillesse, d'invalidité et de survie (IPS Cuadros 3-10 ; Caja Fiscal 13-20).
Pas de recettes ni de dépenses (ce n'est pas un état financier).
Les pages sont celles du pied de page imprimé ; les cuadros sont repérables par leur numéro.

### C2. Caja Fiscal (MEF, Dirección General de Jubilaciones y Pensiones) — vérifié

- `corpus/mef/informe-actuarial-caja-fiscal-2026-01-30.pdf` (≈ 9 Mo) : *Informe de Evaluación Actuarial del Sistema de Jubilaciones
  y Pensiones del Sector Público de la República del Paraguay* (janvier 2026) ; fondé sur l'étude actuarielle au 31-12-2023.
  URL : https://www.mef.gov.py/sites/default/files/2026-01/Informe_Actuarial_Caja_Fiscal_30_01_2026.pdf ;
  sha256 `941e7d584a45bb6fcbb591977dbd12b63f0dfa3b4e2c598870ef89692e7f52c4`. Chiffres lus (résumé exécutif, texte avant § 1) : fin 2023,
  « 232.631 aportantes activos y 74.339 beneficiarios pasivos », soit 23,6 % des cotisants et 46,1 % des retraités/pensionnés de tout le
  système (données MTESS) ; déficit actuariel du Programme Civil **USD 13 313 millions** (réserves mathématiques 16 713 ; cotisations futures
  2 658 ; excédents accumulés à 2024 : 741) ; avec les forces publiques, **USD 18 663 millions** ; déficit annuel moyen 2027-2031 :
  « USD 796 » (millions, formulation à relire page par page avant citation). Note : 232 631 actifs (rapport actuariel) ≠ 222 688 (BESS 2023) :
  définitions différentes (cotisants de décembre vs. cotisants au cours de l'année) — à éclaircir avant tout rapprochement.
- Page de la DGJP : https://www.mef.gov.py/dependencias/viceministerio-de-administracion-financiera/gerencia-de-gestion-financiera-del-estado/direccion-general-de-jubilaciones-pensiones
  (lue : 3 fiches PDF *Jubilación Obligatoria / Ordinaria / por Invalidez*, 2024-12, non téléchargées) ; « Censo digital de Jubilados » : https://www.mef.gov.py/censo-digital-de-Jubilados (annoncé).
- Flux financiers de la Caja Fiscal : IFP 2025, Tabla 3 (Gobierno General) ; MEFP 2001 : cotisations sociales de l'Administración Central
  (3 376,8 milliards PYG en 2025).

### C3. IPS — site injoignable en direct ; seulement des instantanés partiels

- `ips.gov.py`, `www.ips.gov.py`, `portal.ips.gov.py` : code 000 depuis ce poste (18-12-2026) → **bloqué**.
- Wayback lisible : https://portal.ips.gov.py/sistemas/ipsportal/contenido.php?e=35 (04-09-2026) décrit l'*Observatorio Institucional*
  (données historiques, mensuelles, d'assurés, prestations) ; l'observatoire est un outil interactif, pas un fichier : non repéré.
  Page `transpariencia.php?t=89` (instantané du 18-04-2026) : « Memoria anual rendición de cuentas al ciudadano 2025 »,
  « Cuarto informe 2025 » ; PDF/xls listés sous `…/archivos/archivos/17xxxxxxx.pdf|xls` mais **non archivés** (404) sauf une « matrice
  d'information minimale » sans intérêt (10 p., retirée).
- **Estudio actuarial IPS** (`https://portal.ips.gov.py/sistemas/ipsportal/archivos/archivos/1644341208.pdf`, « Estudios y Proyecciones
  Actuariales del régimen de Jubilaciones y Pensiones », horizon 2021-2036 ; autre version `…/1507818875.pdf`, base DGEEC 2012) : annoncé ;
  la copie Wayback est **tronquée à 5 Mo** (fichier illisible, supprimé). Autre PDF IPS repéré : `…/1689606864.pdf` (signé du président Bataglia).
- Chiffres IPS faisables à partir du MTESS (C1) ; la couverture 2025 « 52 % de la PEA occupée » est une dépêche de presse (Última Hora)
  — annoncé, à sourcer au document IPS.

### C4. Superintendencia de Jubilaciones y Pensiones (SJP)

- Base légale : **Ley N° 7235/2023** « que reglamenta el rol supervisor del Estado a las entidades de jubilaciones y pensiones, en cumplimiento
  del Artículo 95 de la Constitución Nacional ». Lu : art. 4 « Créase la Superintendencia de Jubilaciones y Pensiones **dependiente del Consejo
  de Seguridad Social**… órgano técnico, regulador y supervisor del Sistema Nacional de Jubilaciones y Pensiones, con autonomía funcional y
  administrativa » ; sancionée le 13-12-2023 (Sénat 12-12, Députés 13-12) ; Gaceta Oficial N° 245 du 14-12-2023 (extrait de recherche : csj.gov.py/…/G-245-14122023-L-7235.pdf) ;
  texte BACN : https://www.bacn.gov.py/archivos/12162/LEY7235.pdf (lu ; non versé au corpus). Date de promulgation à relever dans la Gaceta.
- Mise en place : première superintendante désignée, **Griselda Figueredo**, en fonction **à partir du 01-01-2026** (BCP, communiqué ; Paraguay TV 09-12-2025) ;
  priorités 2026 définies par le Consejo de Seguridad Social (communiqué BCP). Annoncé (non ouvert, bcp.gov.py bloqué).
- **Pas de site propre trouvé** (`sjp.gov.py`, `superjubilaciones.gov.py`, `superintendenciajp.gov.py` : injoignables). Ses communications passent par le site du BCP.
- **Statistiques consolidées publiées par la SJP : aucune repérée.** Le seul consolidé est le BESS du MTESS (C1).

## Fiche de recherche proposée (pour le backlog durable)

- **id** : `recherche-sources-macro-2026-12-18`. **Objet** : séries BCP PIB base 2014 ; recaudación DNIT par impôt ; stats IPS ; stats SJP.
- **Requêtes lancées** (18-12-2026) : curl/`web_fetch` sur bcp.gov.py (3 pages + fichiers) → 403 Cloudflare ; Wayback `available` + CDX sur
  `bcp.gov.py/userfiles/files/PIB*` (CDX indisponible : « Temporarily Offline ») ; fichiers `id_` → 404 ; dnit.gov.py, ips.gov.py, ine.gov.py, economia.gov.py,
  sjp.gov.py (code 000) ; api.worldbank.org (000) ; imf.org (403) ; recherches web : « bcp.gov.py cuentas nacionales PIB base 2014 », « DNIT estadísticas
  recaudación », « IPS anuario estadístico », « Superintendencia de Jubilaciones y Pensiones ».
- **Couverture** : MEF jusqu'à novembre 2026 ; DNIT page au 15-12-2026 ; MTESS 2024 ; OCDE 2024.
- **À rejouer** : (i) depuis un poste ou un navigateur passant le défi Cloudflare, télécharger les 4 xlsx « Serie histórica PIB base 2014 », l'Anexo
  Estadístico du 03-11-2026 et l'Informe CNA 2023 ; (ii) depuis un autre réseau, les fichiers DNIT récents (Recaudación mensual GGII 2010-2025 ;
  contribuyentes par obligation) ; (iii) IPS : `Memoria anual 2025`, Observatorio, estados financieros ; (iv) INE (`ine.gov.py`, code 000).

## Reports et lacunes

1. **BCP** : aucune série n'a pu être téléchargée (Cloudflare). Le PIB base 2014 est vérifié par relais MEF/DNIT uniquement. Année de base 2014, +30 % de niveau : extrait de moteur seulement. Absents : comptes par secteur institutionnel ; comptes des APU du BCP.
2. **DNIT** : recaudación par impôt, mensuelle/annuelle, et contribuyentes par impôt (hors renta empresarial 2019) : listés, non obtenus. **Nombre de contribuables IRP** : à sourcer sur le fichier « Cantidad de contribuyentes por obligación y estado ». Pas de série IRP avant 2022 obtenue.
3. **Séries longues** : MEF 1980-2022 (SITUFIN) et 2003-2025 (MEFP 2001) obtenues ; **IFP 2015-2021** (Tabla 2 DNIT) non collectés ; la rupture entre SITUFIN 1980-2022 et MEFP 2003-2025 (valeurs IVA 2022 différentes, §B1) n'est pas expliquée.
4. **IPS** : pas de memoria anual, pas de données financières (recaudación, aportes, dépenses), pas d'étude actuarielle exploitable. Seuls les effectifs via MTESS.
5. **Caja Fiscal** : rapport actuariel ouvert mais seulement son résumé exécutif lu ; aportes, déficit annuel en % du PIB, définition des « aportantes activos » (232 631 vs 222 688) à vérifier page par page.
6. **SJP** : aucune publication statistique repérée ; promulgation et n° de Gaceta (245, 14-12-2023) à vérifier dans la Gaceta (lecture de l'extrait seulement).
7. **FMI (GFS, rapports pays), CEPALSTAT, Banque mondiale** : non consultés / inaccessibles (403, 000).
8. **Le fichier Panorama Macroeconómico 2024** (197 p.) : texte peu extractible, non lu.

## Références candidates

```json
[
 {"id":"mef-situfin-1980-2022","type":"dataset","title":"Situación financiera de la Administración Central, ejercicio fiscal 1980-2022","author":[{"literal":"Ministerio de Hacienda / Ministerio de Economía y Finanzas"}],"issued":{"date-parts":[[2024,12]]},"URL":"https://www.mef.gov.py/sites/default/files/2024-12/Situacion%20Financiera%201980-2022%281%29.xlsx"},
 {"id":"mef-mefp2001-administracion-central-2003-2025","type":"dataset","title":"MEFP 2001 Administración Central 2003-2025, serie anual (Serie, % PIB, % Var.)","author":[{"literal":"Ministerio de Economía y Finanzas"}],"issued":{"date-parts":[[2026,5]]},"URL":"https://www.mef.gov.py/sites/default/files/2026-05/MEFP%202001%20ADMINISTRACI%C3%93N%20CENTRAL%202003-2025%20serie%20anual.xlsx"},
 {"id":"mef-situfin-2025-12","type":"dataset","title":"Informe SITUFIN diciembre 2025","author":[{"literal":"Ministerio de Economía y Finanzas"}],"issued":{"date-parts":[[2026,2]]},"URL":"https://www.mef.gov.py/sites/default/files/2026-02/Informe%20SITUFIN%20diciembre%202025_v1.xlsx"},
 {"id":"mef-informe-actuarial-caja-fiscal-2026","type":"report","title":"Informe de Evaluación Actuarial del Sistema de Jubilaciones y Pensiones del Sector Público de la República del Paraguay","author":[{"literal":"Ministerio de Economía y Finanzas"}],"issued":{"date-parts":[[2026,1,30]]},"URL":"https://www.mef.gov.py/sites/default/files/2026-01/Informe_Actuarial_Caja_Fiscal_30_01_2026.pdf"},
 {"id":"mtess-bess-2025","type":"report","title":"Boletín Estadístico de Seguridad Social 2025 (7.ª edición, período 2020-2024)","author":[{"literal":"Ministerio de Trabajo, Empleo y Seguridad Social, Dirección General de Seguridad Social"}],"issued":{"date-parts":[[2026,4]]},"URL":"https://www.mtess.gov.py/wp-content/uploads/2025/11/documentos_dol/BOLETIN_ESTADISTICO_SEGURIDAD_SOCIAL_2025.pdf"},
 {"id":"mtess-bess-2024","type":"report","title":"Boletín Estadístico de Seguridad Social 2024","author":[{"literal":"Ministerio de Trabajo, Empleo y Seguridad Social, Dirección General de Seguridad Social"}],"issued":{"date-parts":[[2025]]},"URL":"https://www.mtess.gov.py/wp-content/uploads/2025/11/documentos_dol/BOLET%C3%8DNESTAD%C3%8DSTICOSEGURIDADSOCIAL2024..pdf"},
 {"id":"dnit-presion-tributaria-2009-2020","type":"report","title":"Presión tributaria 2009-2020 (PIB año base 2014)","author":[{"literal":"Dirección Nacional de Ingresos Tributarios, Asesoría Económica"}],"issued":{"date-parts":[[2021]]},"note":"Copie Wayback 15-12-2026 de dnit.gov.py/documents/20123/286831/Presíón+Tributaria+2009-2020.pdf ; cifras preliminares"},
 {"id":"dnit-contribuyentes-renta-2019","type":"report","title":"Impuestos a la renta empresarial al 31/12/2019 : cantidad de contribuyentes por impuestos y departamentos","author":[{"literal":"Dirección Nacional de Ingresos Tributarios"}],"issued":{"date-parts":[[2019]]},"note":"Source : Sistema Marangatu ; copie Wayback"},
 {"id":"ocde-revenue-statistics-lac-2026-paraguay","type":"report","title":"Revenue Statistics in Latin America and the Caribbean 2026: Paraguay","author":[{"literal":"OECD"}],"issued":{"date-parts":[[2026,4]]},"URL":"https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/04/revenue-statistics-in-latin-america-and-the-caribbean-2026-country-notes_968b866c/paraguay_9144026c/c1011fb7-en.pdf"},
 {"id":"py-ley-7235-2023","type":"legislation","title":"Ley N° 7235/2023 que reglamenta el rol supervisor del Estado a las entidades de jubilaciones y pensiones, en cumplimiento del artículo 95 de la Constitución Nacional","author":[{"literal":"Congreso de la Nación Paraguaya"}],"issued":{"date-parts":[[2023,12,13]]},"container-title":"Gaceta Oficial de la República del Paraguay","number":"245","URL":"https://www.bacn.gov.py/archivos/12162/LEY7235.pdf","note":"Date = sanction ; publication Gaceta N° 245 du 14-12-2023 (à vérifier). Clé à confronter à references.json avant versement."},
 {"id":"bcp-pib-serie-historica-base-2014","type":"dataset","title":"Serie histórica del PIB, base 2014 (PIB total y per cápita desde 1950 ; por gasto desde 1962 ; por actividad desde 1962/1991)","author":[{"literal":"Banco Central del Paraguay"}],"URL":"https://www.bcp.gov.py/serie-historica-del-pib-base-2014-i643","note":"Non ouvert (Cloudflare 403) ; instantané Wayback 29-03-2025. Ne pas citer avant lecture."}
]
```

Déjà présentes au dépôt (à ne pas rajouter) : IFP 2024 et 2025 (corpus/mef/ifp-2024.pdf, ifp-2025.pdf). Vérifier dans `references.json` la clé d'IFP avant d'utiliser ces id.

## Notions à glossaire

- *Presión tributaria* / *carga tributaria* (DNIT : recaudación SET + DNA ÷ PIB) ≠ *tax-to-GDP ratio* OCDE (avec cotisations sociales).
- *SITUFIN* (Informe de Situación Financiera de la Administración Central, MEF, source SICO) ; *SICO* (Sistema Integrado de Contabilidad) ; *MEFP 2001* (Manual de Estadísticas de Finanzas Públicas, FMI 2001).
- *Administración Central*, *Gobierno General*, *Sector Público* (IFP 2025, § 1.2) ; *Gobierno Central Presupuestario*.
- *Caja Fiscal* (DGJP-MEF) ; *Programa Civil / No Civil* ; *aportante activo* ; *beneficiario pasivo* ; *déficit actuarial*.
- *Cotizante activo* (BESS : au moins un salaire déclaré en décembre, à défaut octobre/novembre) ; *jubilado/pensionado* (BESS : mois de décembre).
- *Superintendencia de Jubilaciones y Pensiones* (Ley 7235/2023, art. 4) ; *Consejo de Seguridad Social*.
- *Marangatu* (système de la DNIT) ; *DNA* (Dirección Nacional de Aduanas).

## Propositions d'entrées de registre (à verser par le gardien du registre ; registre.yml non modifié)

```yaml
  - nom: BCP — Banco Central del Paraguay, cuentas nacionales anuales (PIB base 2014), Anexo Estadístico
    pilier: statistiques
    url: https://www.bcp.gov.py/cuentas-nacionales-anuales-i631
    exploitant: Banco Central del Paraguay
    couverture: >
      PIB total et per cápita depuis 1950, par dépense depuis 1962, par activité depuis 1962 (14) et 1991 (33),
      base 2014 ; Anexo Estadístico du Informe Económico (fichier daté 03-11-2026) ; informe CNA 2023
    format: xlsx (séries), pdf (informe, présentation) ; pages /serie-historica-del-pib-base-2014-i643 et /anexo-estadistico-
    acces: bloqué par défi Cloudflare (HTTP 403) depuis ce poste ; liens lisibles sur instantanés Wayback, fichiers non archivés
    statut: bloque
    verifie_le: 2026-12-18
    notes: >
      PIB nominal relayé par MEF (situfin-2025-12.xlsx, onglet Aux : 2022 292 166,8 ; 2023 314 445,3 ; 2024 338 236,6 ;
      2025 371 032,9, miles de millions PYG). Rejouer depuis un navigateur. Voir docs/notes/sources-macro-note.md.
  - nom: MEF — SITUFIN et MEFP 2001 (situación financiera de la Administración Central)
    pilier: finances
    url: https://www.mef.gov.py/es/situfin
    exploitant: Ministerio de Economía y Finanzas (Viceministerio de Administración Financiera ; DGPMF)
    couverture: 1980-2022 (série longue, millions PYG) ; 2003-2025 (MEFP 2001, annuel, Serie/% PIB/% Var.) ; SITUFIN mensuel jan. 2025 → nov. 2026
    format: xlsx, pdf
    acces: libre
    statut: verifie
    verifie_le: 2026-12-18
    copies:
      - fichier: corpus/mef/situfin-1980-2022.xlsx
        sha256: 3c4dea60956cc527ef8571f35e3c1a242e6856230b92356c6eb432ac6171b313
      - fichier: corpus/mef/mefp2001-ac-2003-2025-anual.xlsx
        sha256: 20156867473d5ea7a0df459681a5bf19c7caad59d666059e8867c25e4967c8c9
      - fichier: corpus/mef/situfin-2025-12.xlsx
        sha256: 2dd8a3712a03f820e543fcca4d10d297f2d78fffbbc4ba2490637689f589853d
      - fichier: corpus/mef/situfin-2026-11.pdf
        sha256: 6775e66425112f03612cadbd72bc711f5be154c23c150b8b61556c00eb3c8c30
    notes: >
      Recette comptable (SICO), distincte de la recette DNIT des IFP (Tabla 2) ; valeurs IVA 2022 différentes d'un
      fichier à l'autre (15 142 032 ; 15 151 118 ; 15 178). economia.gov.py injoignable.
  - nom: MEF — Panorama Macroeconómico del Paraguay 2024 et Informe actuarial Caja Fiscal (janvier 2026)
    pilier: securite_sociale
    url: https://www.mef.gov.py/dependencias/viceministerio-de-administracion-financiera/gerencia-de-gestion-financiera-del-estado/direccion-general-de-jubilaciones-pensiones
    exploitant: MEF, Dirección General de Jubilaciones y Pensiones
    couverture: Caja Fiscal (étude actuarielle au 31-12-2023, horizon 2024-2060)
    format: pdf
    acces: libre
    statut: verifie
    verifie_le: 2026-12-18
    copies:
      - fichier: corpus/mef/informe-actuarial-caja-fiscal-2026-01-30.pdf
        url: https://www.mef.gov.py/sites/default/files/2026-01/Informe_Actuarial_Caja_Fiscal_30_01_2026.pdf
        sha256: 941e7d584a45bb6fcbb591977dbd12b63f0dfa3b4e2c598870ef89692e7f52c4
      - fichier: corpus/mef/panorama-macro-2024-12.pdf
        url: https://www.mef.gov.py/sites/default/files/2025-07/Panorama_Macroeconomico_de_Paraguay_-_Diciembre_-_2024.pdf
        sha256: 6e78654dc31ba2db4c7e8fb38c3cb455c9a3a77c1019c2b925ee25a54c10c201
    notes: Résumé exécutif lu seulement (déficit actuariel Programa Civil USD 13 313 M ; total USD 18 663 M). Panorama : texte peu extractible, non lu.
  - nom: DNIT — estadísticas (recaudación, contribuyentes, presión tributaria)
    pilier: finances
    url: https://www.dnit.gov.py/web/portal-institucional/estadisticas
    exploitant: Dirección Nacional de Ingresos Tributarios (ex-SET), Asesoría Económica
    couverture: >
      recaudación mensuelle 2010-2025/oct. 2026 ; recaudación par impôt-département-district-activité 2016-2026 ;
      contribuyentes 2003-oct. 2026 ; presión tributaria 2009-2020 ; 500 mayores 2004-2024
    format: pdf, xlsx (liens /documents/20123/<dossier>/…)
    acces: site injoignable depuis ce poste ; page lisible via Wayback (instantané 15-12-2026) ; fichiers récents non archivés
    statut: bloque
    verifie_le: 2026-12-18
    copies:
      - fichier: corpus/dnit/presion-tributaria-2009-2020.pdf
        sha256: 20b356c0c737862128d72464e464d051bfd4e90ad8a591ad7a3262e21c718173
      - fichier: corpus/dnit/contribuyentes-renta-2019.pdf
        sha256: 9e93787986ed910fdec917c80118a9fea761ce96f774ff00a4af7c36f9c81963
    notes: >
      Remplace/complète l'entrée DNIT existante. Source des tableaux : Sistema Marangatu. PIB « Año Base 2014 » (BCP).
      IRP par impôt : fichier « Cantidad de contribuyentes por obligación y estado » à récupérer.
  - nom: MTESS — Boletín Estadístico de Seguridad Social (BESS)
    pilier: securite_sociale
    url: https://www.mtess.gov.py/?p=35598
    exploitant: Ministerio de Trabajo, Empleo y Seguridad Social, Dirección General de Seguridad Social / Dirección de Observatorio Laboral
    couverture: 2020-2024 (éditions 2024 et 2025), 7 des 8 caisses publiques
    format: pdf (123-129 p., cuadros numérotés)
    acces: libre
    statut: verifie
    verifie_le: 2026-12-18
    copies:
      - fichier: corpus/mtess/boletin-seguridad-social-2025.pdf
        sha256: c1aabd33fa9e45c7842bdd41923a4a2b73ba041283f1c56e4a5bd1151e1b3911
      - fichier: corpus/mtess/boletin-seguridad-social-2024.pdf
        sha256: d21761d2d939b4bb7eefd27d6852eb91994bd053eb5db1b8b3d750ee187c41f9
    notes: >
      Seule source consolidée des caisses (actifs, pasivos, salaires, pensions moyennes) ; registres administratifs
      harmonisés par le MTESS (écarts possibles avec les publications des caisses). Effectifs seulement, pas de flux financiers.
      Intégration prévue au SIMELpy.
  - nom: IPS — Instituto de Previsión Social (portal, Observatorio institucional, memoria anual)
    pilier: securite_sociale
    url: https://portal.ips.gov.py/sistemas/ipsportal/
    exploitant: Instituto de Previsión Social
    couverture: observatorio (séries mensuelles/historiques) ; memoria anual 2025 ; estudio actuarial 2021-2036
    format: portail PHP, pdf, xls
    acces: injoignable depuis ce poste (code 000) ; pages lisibles via Wayback, PDF de l'estudio actuarial tronqué à 5 Mo
    statut: bloque
    verifie_le: 2026-12-18
    notes: Effectifs IPS via MTESS (BESS). Rejouer : memoria 2025, observatoire, estados financieros, estudio actuarial.
  - nom: OCDE — Revenue Statistics in Latin America and the Caribbean (notes pays)
    pilier: finances
    url: https://www.oecd.org/en/publications/2025/05/revenue-statistics-in-latin-america-and-the-caribbean-2025-country-notes_29961c77/paraguay_ba8c3116.html
    exploitant: OCDE (avec CEPAL, CIAT, BID)
    couverture: 2000-2024 (édition 2026), 1990-2023 (édition 2025)
    format: pdf (4 p.)
    acces: libre
    statut: verifie
    verifie_le: 2026-12-18
    copies:
      - fichier: corpus/ocde/rev-stats-lac-2026-paraguay.pdf
        url: https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/04/revenue-statistics-in-latin-america-and-the-caribbean-2026-country-notes_968b866c/paraguay_9144026c/c1011fb7-en.pdf
        sha256: b8b5814ebeccad3e3671c9c64a6eb36b9d159b853d60ec187552ce367a822226
    notes: Source non nationale (recoupement). 15,8 % du PIB en 2024 (cotisations sociales incluses) ; périmètre ≠ IFP (11,3 %).
  - nom: Superintendencia de Jubilaciones y Pensiones (Ley 7235/2023)
    pilier: securite_sociale
    url: https://www.bcp.gov.py/web/institucional/w/el-poder-ejecutivo-designo-al-primer-superintendente-de-jubilaciones-y-pensiones
    exploitant: SJP, dépendant du Consejo de Seguridad Social (communication via le BCP)
    couverture: en fonction depuis le 01-01-2026
    format: communiqués ; aucune statistique consolidée repérée
    acces: pas de site propre trouvé ; bcp.gov.py bloqué (403)
    statut: annonce
    verifie_le: 2026-12-18
    notes: Loi lue sur BACN (art. 4). Extraits de recherche seulement pour les nominations.
```
