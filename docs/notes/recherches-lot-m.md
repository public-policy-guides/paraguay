# Recherches — lot M (juriste, 2026-12-26) : Caja Fiscal, pension alimentaire, IPS, autres caisses (Gaceta Oficial)

Cadre : TODO « documentaliste » de `site/en/retraites/_caja_fiscal.qmd` (l. 34, 74, 187), `retraites/_ips.qmd` (l. 38), `retraites/index.qmd`, `cotisations_sociales/_ips.qmd` (l. 44, 118) ; backlog « 35e/36e/37e session » RESTE. Non refaits : lots H, I, K (et G § 3 pour la Ley 7322). Lecture seule + web, budget 40 min.

Accès : **Gaceta Oficial en ligne** (HTTP 200 ; texte indexé depuis 1993, certains décrets de 1997). BACN (522), SILpy, portal.ips, digestolegislativo : non réessayés. Outils : `reperes-py-gaceta trouver` ; requête directe `buscarContenidos?tipoPublicacion=1218|1219|1220&contenidoPublicacion=<mot>` (recherche plein texte dans l'**intitulé** seulement, capricieuse : une absence ne prouve rien). `catalogue --tipo decreto --anho 2024` : HTTP 500 (non réessayé) ; celui de 2026 ne liste que 51 décrets (index incomplet). Copies dans `/tmp/lM/` (volatiles) ; OCR `tesseract -l spa` (`OMP_THREAD_LIMIT=1`, 200 dpi).

Légende : **V-primaire** = texte lu dans la Gaceta (ou BACN) ; **V-secondaire** = relais ; **NV** = non vérifié. Verdicts : **établi / non trouvé / indécidable d'ici**. Dates de promulgation = signature du PE lue dans la Gaceta ; « publication » = n° et date du numéro de Gaceta.

---

## Q1. Caja Fiscal

### 1a. Ley 2527/2004 — **établi ; ne traite NI taux NI âge**
- Gaceta **n° 112, 30-12-2004** (`detalle_publicacion/22119`, `getDocumento/22135`, PDF 11 p., texte natif, V-primaire). Sanción : Diputados 26-08-2004, Senado 25-11-2004 (art. 204 Const.) ; promulgation **06-12-2004** (Nicanor Duarte Frutos ; ministre Hacienda Dionisio Borda) ; publication 30-12-2004. Concorde avec la fiche BACN déjà en `references.json`.
- **Art. 1** (seul article de fond) : réécrit l'**art. 2 de la Ley 2345/2003** : jubilación, pensión et haberes de retiro = **12 mensualités par an** (exception : art. 12 b) de la loi) ; **interdiction du paiement de l'aguinaldo** à tout jubilado, pensionado, retirado ou héritier du système de la DGJP/MEF, sauf les **lisiados et veteranos de la guerre du Chaco** (rémunération extraordinaire annuelle). Art. 2 : comuníquese. Aucune disposition sur le taux de cotisation, l'âge ni l'entrée en vigueur → **règle générale** (publication ; Código Civil art. 1, cf. TODO l. 34).
- **À corriger dans le TODO** : l'espoir « articles sur taux/âge » est vain pour la Ley 2527 ; elle sert uniquement pour le **13e haber** (cf. TODO l. 242).
- Utile au passage : **Ley 2345/2003** = Gaceta **n° 250, 30-12-2003** (promulgation 24-12-2003 ; `detalle_publicacion/22718`, `getDocumento/22721` ; **non téléchargée**). La date de publication (30-12) est donc établie par l'index ; l'effet « 31-12-2003 » (TODO l. 34) reste la lecture du Código Civil. Décret réglementaire de la Ley 2345 : Gaceta **30-01-2004** (`detalle_publicacion/21823`, intitulé lu dans l'index, texte non lu).
- Phrase : « Since Law 2527/2004, retirement and survivor pensions of the Fiscal Fund are paid in twelve instalments a year; the aguinaldo is prohibited, except for Chaco War veterans [@ley2527_2004, art. 1]. » Lieu : `_caja_fiscal.qmd` l. 34 (note de date) et l. 242 (13e haber). Clé : `ley2527_2004` (existe) ; **proposer** `gaceta112_2004`? non nécessaire : ajouter l'URL Gaceta au champ `note`.

### 1b. Décrets de la Ley 7280/2024 sur les taux de cotisation des policiers (juin 2024 – 17-03-2026) — **non trouvé ; indécidable d'ici**
- Ley 7280 : Gaceta **n° 113, 11-06-2024** (`detalle_publicacion/88894`, `getDocumento/88896` ; non téléchargée, lue au lot H sur BACN).
- Recherche plein texte « 7280 » (décrets) : seulement **Decreto 4061/2025** (17-06-2025, Interior ; arts. 6-10 et 235-5, personnes disparues) et **Decreto 4904/2025** (10-11-2025, Interior ; promotions et évaluation). **Aucun décret sur cotisations/haber de retiro.** « Fuerza Pública », « Ley de Salario », « aporte Policía » : 0 résultat dans les intitulés. Le renvoi de l'art. 80 à la « Ley de Salario de la Fuerza Pública » est la **Ley 4493/2011** (lot H, 2.4), qui n'a pas de barème de retraite : **l'absence de décret dans l'index n'établit pas qu'il n'existe pas** ; l'effet pratique (taux appliqués) viendrait de la DGJP/MEF.
- Rien à insérer ; garder le TODO (l. 187) mais le reformuler : « aucun décret d'application sur les taux dans l'index de la Gaceta (2026-12-26) ».

### 1c. Décret réglementaire de la Ley 7633/2026 (art. 23) et liste des secteurs déficitaires 2026 — **non trouvé ; indécidable d'ici**
- Recherche « 7633 » (décrets) : « NO SE ENCONTRARON COINCIDENCIAS ». Pas de résolution MEF sur « déficitaires » trouvée (index limité aux intitulés ; catalogue 2026 incomplet). Aucune pièce nouvelle depuis le lot B.
- Pistes non suivies : site MEF (`mef.gov.py`) pour la liste ; relire la Gaceta 2026 numéro par numéro (sommaires) pour mars-décembre 2026.

### 1d. Ley 3728/2009 (texte, date) — **non trouvé dans la Gaceta (index) ; date par les lois modificatrices**
- `trouver --tipo ley --numero 3728` (avec ou sans année) : « aucun ». Les intitulés des Leyes 5371 (Gaceta, publication ≈ 27-11-2014 d'après l'index), 5483 (05-10-2015), 6381, 6795 la citent « Ley 3728/2009 » et « 3.728/09 » : l'année 2009 est établie ; le **jour** ne l'est pas ici. Texte de base : voir lot D / G (BACN). Statut : à reconstituer via les Gaceta de 2009 (hors couverture de l'index).

---

## Q3. IPS (traité avant Q2)

### 3a. Décret ou règlement MEF prévu par l'art. 9 de la Ley 7446/2024 — **non trouvé ; indécidable d'ici**
- Ley 7446 : Gaceta **n° 269, 30-12-2024** (`detalle_publicacion/90194`, `getDocumento/90196` ; déjà lue, non refaite).
- Recherche plein texte « 7446 » (décrets) : un seul résultat, **sans rapport** (Decreto 7446/2022, Santé, rectification). « PREVISIÓN SOCIAL / PREVISION SOCIAL » (décrets 1998-2017, nominations et exonérations de droits ; résolutions : rien). **Aucun décret réglementaire de la Ley 7446 trouvé dans l'index** (2026-12-26). L'intitulé des décrets ne reprend pas toujours le numéro de la loi ; non concluant.
- Phrase (inchangée, état des lieux) : « No implementing decree or Ministry of Economy rule under article 9 of Law 7446/2024 was found in the Gaceta Oficial index (searched 26 Dec 2026). » Lieu : `cotisations_sociales/_ips.qmd` l. 118. Clé : `ley7446_2024`.

### 3b. Ley 98/1992 — publication — **indécidable d'ici (Gaceta de 1992 non en ligne) ; deux indices en faveur du 31-12-1992 pour la date de la loi**
- `trouver --tipo ley --numero 98` : « aucun » (index depuis 1993).
- Les **intitulés** (V-primaire, Gaceta) de la **Ley 3404/2007** (Gaceta n° 84, 30-04-2008 ; `detalle_publicacion/15821`) : « …MODIFICADO POR EL ARTÍCULO 4º DE LA LEY Nº 98, **DE FECHA 31 DE DICIEMBRE DE 1992** » ; **Ley 4290/2011** idem selon le lot K. Donc **« 31-12-1992 » est la date de la loi dans les textes officiels de 2008/2011**, contre 03-12-1992 (promulgation BACN) ; la publication au Registro Oficial n'est pas lue. Lecture proposée : la date de la **loi = 31-12-1992** (cf. TODO `_ips.qmd` l. 38 : « texte signé du 31-12-1992 »), la fiche BACN (03-12 / 22-12) est à tenir pour suspecte ; publication « à reconstituer via le Registro Oficial 1992/1993 ».
- Phrase : « Law 98/1992 is dated 31 December 1992 in the titles of later laws [@ley3404_2007]; its Official Gazette issue has not been located. » Lieu : `_ips.qmd` (retraites) l. 38 et `cotisations_sociales/_ips.qmd` l. 44. Clé : `ley98_1992` (existe) ; **proposer** `ley3404_2007` (si absente : vérifier ; format `legislation`, number 3404, issued 2007-12-07, URL Gaceta ci-dessus).

---

## Q2. Pension alimentaire / adultos mayores

### 2a. Date d'effet de la Ley 6381/2020 — **établi**
- Ley 6381 : Gaceta **n° 10, 15-01-2020** (`detalle_publicacion/61953`, `getDocumento/61955`, PDF 110 p., pp. 3-5 lues par OCR ; V-primaire). Sanción : Senado 06-06-2019 puis Diputados 16-09-2019 (art. 211 Const.) ; objection partielle **Decreto 2599/2019 du 01-10-2019** ; objection rejetée par le Senado 21-11-2019 et Diputados 11-12-2019 (art. 208) ; promulgation **02-01-2020** (manuscrit, lu avec l'index : 2020-01-02) ; publication 15-01-2020.
- **Art. 2 (nouvel art. 9 de la Ley 3728)** : « la presente Ley entrará en vigencia **a partir de seis meses de su promulgación** » ; mise en œuvre **graduelle** : 50 % des adultes mayores des départements les plus pauvres la 1re année, 50 % restants la 2e. → **entrée en vigueur : 02-07-2020** (calcul : 02-01-2020 + 6 mois). Nouvel art. 1 : 65 ans, 5 ans de résidence (étranger 30 ans), pension « no menor a la cuarta parte del salario mínimo vigente » ; art. 3 : exclus = revenus du secteur public/privé (sueldo, jubilación, pensión, seguro social), contribuables IRP, déclarants TVA > 2 SMM, > 30 têtes de bétail ; art. 3 de la loi : inscription automatique à 65 ans après vérification MEF sous 30 jours.
- Phrase : « Law 6381/2020, promulgated on 2 January 2020 and published on 15 January 2020, came into force six months after promulgation (2 July 2020), with a two-stage phase-in over two years [@ley6381_2020, art. 2 (new art. 9 of Law 3728/2009)]. » Lieu : fiche pension des adultes âgés (`retraites` ou `prestations`, TODO date d'effet). Clé : `ley6381_2020` (existe) ; ajouter l'URL Gaceta.

### 2b. Decreto 3816/2020 (réglemente la Ley 6381) — **établi**
- **Decreto 3816 du 13-07-2020**, Ministerio de Hacienda ; Gaceta **n° 138, 21-07-2020** (`detalle_publicacion/63400`, `getDocumento/63402`, PDF 29 p., décret pp. 12-24 lu par OCR, V-primaire).
- Art. 4 : 65 ans, nationalité/résidence (5 / 30 ans) ; art. 5-8 : exclusions (revenus publics/privés, IRP, TVA > 2 SMM, > 30 têtes de bétail) et contrôles ; art. 9-10 : **ciblage par l'« Índice de Calidad de Vida – Adultos Mayores » (ICV-AM)** issu de la **Ficha Hogar** (critères de vulnérabilité économique et non économique, art. 2 h-i) ; **art. 13 : montant = ¼ du salaire minimum** des « actividades diversas no especificadas » ; si le salaire minimum change, **ajustement à l'exercice fiscal suivant** ; art. 14 : incessible, insaisissable, non cumulable ; **art. 37 : abroge le Decreto 4542/2010** ; art. 39 : publication. Pas d'article de date d'effet propre (vigueur dès publication, sous réserve de la Ley 6381).
- Phrase : « The 2020 regulation sets the pension at one quarter of the minimum wage, adjusted from the next fiscal year after a minimum-wage change, and targets beneficiaries through a household quality-of-life index [@decreto3816_2020, arts. 9-10 and 13]. » Clé **proposée** : `decreto3816_2020` (format existant, type `legislation`, authority « Poder Ejecutivo », issued 2020-07-13, URL `…/getDocumento/63402`).

### 2c. Decreto 6578/2022 (Ley 6795) — **établi (procédure uniquement)**
- **Decreto 6578 du 18-01-2022**, Hacienda ; Gaceta **n° 14, 20-01-2022** (`detalle_publicacion/72931`, `getDocumento/72933`, PDF 60 p., décret pp. 48-53 lu par OCR) ; 14 articles. Art. 1-2 : objet et définitions (suspension temporaire, exclusion, bloc de sécurité…) ; art. 3 : suspension/exclusion **seulement** pour les causes de l'art. 1 de la Ley 6795 ; art. 5 : révocation possible pour « ilegitimidad » ; art. 6 : blocage de sécurité des comptes sans suspension du paiement ; art. 10-12 : réexamen (réclamation). **Ni montant, ni ciblage, ni date d'effet.**
- Phrase : « Decree 6578/2022 only sets the procedure for suspension and exclusion (temporary suspension, security block, reconsideration) [@decreto6578_2022, arts. 3-12]. » Clé **proposée** : `decreto6578_2022`.

### 2d. Decreto 2519/2024 (partie objetée de la Ley 7322) — **non trouvé : indécidable d'ici**
- `trouver --tipo decreto --numero 2519` : seule occurrence = **Decreto 2519/2014** (retraite d'un policier), **autre texte**. Aucun décret de 2024 indexé (catalogue 2024 : HTTP 500 ; 10 lignes). Recherche plein texte « Ley N° 7322 » : 0. La partie objetée reste non indiquée (conclusion du lot G inchangée).

---

## Q4. Autres caisses

- **Ley 122/1993** (Caja Municipal) : `trouver` « aucun » ; **non trouvé**. Date de la loi établie par l'intitulé de la **Ley 2102/2003** (Gaceta ; index 13-05-2003) : « LEY Nº 122, **DEL 5 DE ENERO DE 1993** “QUE UNIFICA Y ACTUALIZA LAS LEYES Nos 740/78, 958/82 Y 1266/86, RELATIVAS AL RÉGIMEN DE JUBILACIONES Y PENSIONES DEL PERSONAL MUNICIPAL” » (Ley 2102 modifie ses arts. 5, 17 et 27). L'art. 43 (55 ans / 15 ans, extrait NV) : **non vérifié** ; la Gaceta de janvier 1993 n'est pas en ligne (index depuis 1993, mais pas ce texte).
- **CAJUBI** : recherche « ITAIPU » (lois) : 0 loi de création d'une caisse ; la Gaceta ne sort que des conventions de don. **Non trouvé** ; ne pas affirmer qu'il s'agit d'une caisse de l'Itaipú Binacional (non vérifié ; autre piste : « Caja de Jubilaciones y Pensiones de Empleados Bancarios », Ley 2856/2006 art. 41, vue dans l'index).
- **Ley 238/1954** : non indexée (`trouver` « aucun »). **ANDE** : Ley 71/1968 non indexée ; Leyes 1042/1983 et 1300/1987 : `trouver` renvoie **Ley 1042/1997** et **Ley 1300/1998** (autres objets : la numérotation a recommencé après 1989, les numéros se répètent ; ne pas confondre) — les lois de 1983 et 1987 ne sont pas indexées ; **Ley 6196/2019** (Gaceta ≈ 25-03-2019 d'après l'index, `detalle_publicacion/58861`) cite expressément « Ley 71/1968 … modificada por las Leyes 1042/1983 y 1300/1987 » : **cette citation est la seule trace officielle**. Verdict : **non trouvé** (arrêt).
- **Ley 7714/2026** (Fondo de Jubilaciones para miembros del Poder Legislativo) — **établi** : Gaceta **n° 269, 09-10-2026** (publication **incomplète**, pp. 8 et 9 omises), **republiée intégralement Gaceta n° 275, 15-10-2026** (fe de erratas ; `detalle_publicacion/97638`, `getDocumento/97640`, PDF 11 p., OCR). Sanción : Senado 06-05-2026, Diputados 25-08-2026 (art. 211 Const.) ; promulgation **08-10-2026** (index). **Aucun article de vigueur** (art. 39 = comuníquese) → règle générale (publication). Contenu : art. 6 a) **aporte du parlementaire 24 %** de la dieta et des gastos de representación ; b) jubilado **16 %** ; art. 14 : ordinaire **60 ans, 180 mois** d'aportes ; art. 15 : extraordinaire **60 ans, 120 mois** ; art. 17 : 80 % de la moyenne des 180 derniers mois (ordinaire) / 60 % des 120 derniers mois (extraordinaire) ; invalidez = 1 salaire minimum ; **art. 38 abroge** Leyes **6112/2018, 6496/2020, 7118/2023** ; art. 36-37 : dispositions transitoires (députés/sénateurs 2023-2028). Chiffres lus à l'œil sur OCR : à recontrôler sur le PDF avant publication.
- Phrase : « Law 7714/2026, promulgated on 8 October 2026 and republished in full on 15 October 2026 after an incomplete first publication, replaces the 2018 scheme: members pay 24 % of their allowance, retired members 16 %; the ordinary pension requires age 60 and 180 months of contributions [@ley7714_2026, arts. 6, 14, 38]. » Lieu : section caisse parlementaire (TODO « vigueur »). Clé : `ley7714_2026` (existe) ; ajouter le n° de Gaceta 269/275 au champ `note`.

---

## Copies à verser (section « Lot M ») — `/tmp/lM/`, téléchargées le 2026-12-26

| Fichier | URL getDocumento | sha256 | Gaceta | Pages lues |
|---|---|---|---|---|
| `2527.pdf` (PDF direct, pas un ZIP) | …/index/getDocumento/22135 | `6ffe4532422244b39f70ca93f73d4745e9fcb60a40561ff79982fb60597fe651` | n° 112, 30-12-2004 | 1-3 (texte natif) |
| `3816.pdf` (PDF direct) | …/getDocumento/63402 | `40458dc17872be8e57c8c9e510b1078e9b6a8360c7a4caa1702fb9ce227fa112` | n° 138, 21-07-2020 | 1, 12-24 (OCR) |
| `6578.pdf` (PDF direct) | …/getDocumento/72933 | `dd1e83be9bab7adedb11e476f462097a09cd615e3e165614ef7eda968b8f9d6c` | n° 14, 20-01-2022 | 1, 43-53 (OCR) |
| `6381.zip` → `6381/Gaceta.15.enero.pdf` | …/getDocumento/61955 | zip `2b6ecd4d1733fc09608cff1a39f4f8b4a8636d356ad9cd9d13a17099d8d1b0f6` ; pdf `9a5a154d0e8d1c0039f7c8d08b576066945ec40b18f8b4baaf25013ab79b6c3b` | n° 10, 15-01-2020 | 1, 3-5 (OCR) |
| `7714.zip` → `7714/GO-275_15-10-26.pdf` | …/getDocumento/97640 | zip `821ad369dc095748a96c4d35372d767f59dd645fb37962c49ad1dd4b61566c10` ; pdf `64d98738ab8d72861f390161cf3c6aee297da056d8a2303c2a9d55bed78f889b` | n° 275, 15-10-2026 | 1-11 (OCR) |

Sorties d'OCR : `*-p-NN.png.o.txt`, `3816-all.txt`, `6578-all.txt`, `7714-all.txt`, `g10-*.txt` (non versées). Préfixe URL : `https://www.gacetaoficial.gov.py/index`. Remarque : plusieurs « zip » de la Gaceta sont des PDF bruts (`file` avant `unzip`).

## Reports et lacunes (à verser au backlog)
- **Non fait** : lecture des textes de Ley 7280 (Gaceta 113), Ley 2345 (Gaceta 250 ; art. 12 et date de vigueur), Decreto de 30-01-2004 (réglementation de la Ley 2345) ; Ley 7446 art. 9 (décret) ; parcours des sommaires de la Gaceta 2024-2026 (décrets sur taux des policiers ; décret de la Ley 7633 ; liste des secteurs déficitaires).
- **Lacunes** : Ley 3728/2009, Ley 98/1992, Ley 122/1993, Ley 238/1954, Ley 71/1968, 1042/1983, 1300/1987, création de la CAJUBI (Registro Oficial antérieur à l'index) ; Decreto 2519/2024 (index 2024 en erreur 500) ; date de publication de la Ley 98 (31-12-1992 = date de la loi par Leyes 3404/4290 ; publication non lue).
- **Pistes** : SILpy/MEF pour le décret 2519/2024 ; DGJP/MEF pour la liste des secteurs déficitaires 2026 ; contrôle visuel des pourcentages de la Ley 7714 ; clés à proposer : `decreto3816_2020`, `decreto6578_2022`, `ley3404_2007`.
