# Recherches — lot G (juriste, 2026-12-19)

Agent `juriste`, lecture seule sauf cette note et le corpus. Source unique : BACN (Biblioteca y Archivo del
Congreso de la Nación), accès le 2026-12-19 (horloge du poste). La Gaceta Oficial (502) n'a pas été tentée.
Copies et sha256 : `~/data/policy-guides-sources/paraguay/corpus/bacn/` (section « Lot G » de `PROVENANCE.md`).

Méthode utile : l'API de recherche `https://www.bacn.gov.py/buscar.php?j=si&s=<terme>` renvoie un JSON avec
`id_documento` ; l'URL `leyes-paraguayas/<id>/<slug>` ne dépend que de l'identifiant (le slug est ignoré). Les
listes « leyes por año » se chargent en JavaScript. Les PDF « Descargar archivo » renvoient une page HTML (curl).

Dates : « promulgación » et « publicación » sont celles affichées par la fiche BACN, pas celles de la Gaceta.

## 1. Ley 3728/2009 (pension alimentaire) — NON TROUVÉ (texte), indice BACN secondaire

- La fiche liée depuis les Leyes 6381, 6795 et 7322 (`https://www.bacn.gov.py/leyes-paraguayas/153/ley-n-3728-establece-el-derecho-a-la-pension-alimentaria-para-las-personas-adultas-mayores-en-situacion-de-pobreza`)
  renvoie « Ocurrio un error, lo que estas buscando no existe! ». Recherches `3728`, `3.728`, `3728/2009`,
  `ley 3728`, `pension alimentaria`, `situacion de pobreza`, `adultas mayores` : la loi n'est pas indexée.
  **Date de promulgation, art. 1-3 d'origine : à reconstituer via la Gaceta (2009).**
- Indice (résumé BACN, non normatif) : fiche « Conoce tu ley » n° 939, « Pensión alimentaria para las personas
  adultas mayores », 21-05-2013, https://www.bacn.gov.py/conoce-tu-ley/939/pension-alimentaria-para-las-personas-adultas-mayores :
  « La pensión mensual no debe ser menor a la cuarta parte del salario mínimo vigente » ; conditions : « Ser
  paraguayo natural », « Mayor de sesenta y cinco años de edad », ficha hogar / ICV « en situación de pobreza » ;
  « La institución responsable es el Ministerio de Hacienda a través de la Dirección de Pensiones no
  Contributivas » ; incorporation graduelle « a partir del mes de agosto del 2010 » (5 000 en 2010, puis 20 000 par
  an). Elle cite aussi le Decreto 4542/2010 (règlement) et le Decreto 9904/2012. Ce résumé mêle loi et règlement :
  statut **annonce**, pas un texte.
- **Règle du quart, établie par un texte lu** : seulement dans la rédaction de 2020 (Ley 6381, art. 2, nouvel
  art. 1, point 2).

Phrase pour le guide (à n'utiliser qu'avec la référence secondaire, ou à garder en TODO) :
> The pension was created in 2009 by Ley N° 3728/2009 for people over 65 living in poverty; it was paid by the
> Ministry of Finance (Dirección de Pensiones no Contributivas) and phased in from August 2010.

Clé : `ley3728_2009`. CSL proposé (texte non lu ; date à compléter) :
`{"id":"ley3728_2009","type":"legislation","title":"Ley N° 3728 que establece el derecho a la pensión alimentaria para las personas adultas mayores en situación de pobreza","authority":"Congreso de la Nación Paraguaya","number":"3728","issued":{"date-parts":[[2009]]},"language":"es","URL":"https://www.bacn.gov.py/conoce-tu-ley/939/pension-alimentaria-para-las-personas-adultas-mayores","note":"Texto no disponible en la BACN (ficha 153 rota, 2026-12-19); resumen BACN «Conoce tu ley» 939. Fecha y Gaceta por reconstituir."}`

## 2. Modifications — VÉRIFIÉ sur BACN (5371, 5483, 6381, 6795 ; plus 7232)

**Ley 5371/2014** — promulgation 27-11-2014, publication 01-12-2014. Art. 1 : nouvel art. 3 de la Ley 3728
(exclusions) : « No podrán acogerse a los beneficios de la presente ley, las personas que reciban remuneración del
sector público o privado, tales como sueldo, jubilación, pensión y/o seguro social. » Objet : **exclusions**
(ni montant, ni inscription, ni financement).

**Ley 5483/2015** — promulgation 05-10-2015, publication 07-10-2015. Art. 1 : nouvel art. 8 (autorité
d'application) : « La institución responsable de la aplicación de la presente ley es el Ministerio de Hacienda –
Dirección de Pensiones no Contributivas » ; ajoute la transmission semestrielle des décès par le Registro del Estado
Civil. Objet : **gestion / contrôle**.

**Ley 6381/2020** — promulgation 02-01-2020, publication 15-01-2020 (sanction : Diputados 16-09-2019, art. 211 de
la Constitution). Fiche jointe : « Decreto 3816 » (non lu).
- Art. 1 : l'intitulé perd « en situación de pobreza ».
- Art. 2 : réécrit les arts. 1, 3, 5, 7 et 9 de la Ley 3728. Nouvel art. 1 : « mayor de sesenta y cinco años de
  edad en situación de vulnerabilidad social, residente en el territorio nacional, recibirá una pensión mensual no
  menor a la cuarta parte del salario mínimo vigente » (paraguayen, ou étranger avec 30 ans de résidence). Nouvel
  art. 3 : exclut aussi les contribuables de l'IRP, les déclarants d'IVA « superiores a dos salarios mínimos
  mensuales » et « más de 30 (treinta) cabezas de ganado ». Nouvel art. 9 : « entrará en vigencia a partir de
  seis meses de su promulgación », intégration de 50 % des personnes âgées des départements les plus pauvres la
  1re année, 50 % la 2e.
- Art. 3 : **inscription automatique à 65 ans** : « serán inscriptos de manera automática como beneficiarios […]
  una vez que el Ministerio de Hacienda, en un plazo no mayor a treinta días, verifique el cumplimiento de los
  requisitos ».
- Art. 4 : **financement** : « ingresos genuinos del Ministerio de Hacienda, Impuesto Selectivo al Consumo de
  Bebidas Alcohólicas, y otros de tipo tributario ».
- Art. 5 : entrée conditionnelle sans domicile enregistré ; art. 6 : recours (30 jours) ; art. 7 : demi-tarif
  transports, cinémas, etc.

**Ley 6795/2021** — promulgation 29-10-2021, publication 29-10-2021. Objetée en totalité (Decreto 5873 du
20-08-2021) ; objection rejetée (Sénat 09-09-2021, Diputados 05-10-2021, art. 209 de la Constitution). Fiche jointe :
« Decreto 6578 » (non lu). Art. 1 : suspension ou exclusion **seulement** dans cinq cas (revenu public ou privé,
IRP, IVA > 2 salaires minimums, autre programme social, décès) ; art. 2 : peine jusqu'à 3 ans ; art. 3 : réintégration
avec rappel ; art. 4 : procédure de recours par le Ministerio de Hacienda sous 60 jours.

**Ley 7232/2024** (hors liste, trouvée en route) — promulgation 15-01-2024, publication 16-01-2024. Art. 1-2 :
transfert du programme au **Ministerio de Desarrollo Social** (MDS), qui devient l'autorité d'application de la
Ley 3728. (Clé `ley7232_2024` déjà au fichier de références.)

**Deux lectures de l'art. 9 nouveau (Ley 6381)** : (a) il retarde de six mois les règles de 2020 (vers le
02-07-2020) ; (b) inséré dans la Ley 3728 en vigueur depuis 2009, il ne vise que la mise en œuvre graduelle, et la
Ley 6381 entre en vigueur le lendemain de sa publication (Código Civil, art. 1 : 16-01-2020). La BACN ne tranche
pas : **indécidable ici** (lire le Decreto 3816 joint et le règlement).

Phrases pour le guide :
> In 2014 and 2015, two laws narrowed eligibility (no wage, pension or social insurance income; Ley N° 5371/2014)
> and named the Ministry of Finance's Dirección de Pensiones no Contributivas as the managing body (Ley N° 5483/2015).
> Ley N° 6381/2020 dropped "poverty" in favour of "social vulnerability", set the pension at no less than a quarter
> of the minimum wage, made registration automatic at 65 once the Ministry of Finance had checked the conditions,
> and excluded personal income tax payers, VAT filers declaring more than two minimum wages and owners of more than
> 30 head of cattle. Ley N° 6795/2021 limited suspensions and exclusions to five listed cases. Ley N° 7232/2024
> moved the programme to the Ministry of Social Development.

Clés et CSL proposés (URL = fiche BACN ; `issued` = promulgation, comme `ley2345_2003`) :
- `{"id":"ley5371_2014","type":"legislation","title":"Ley N° 5371 que modifica el artículo 3° de la Ley N° 3728/09 «Que establece el derecho a la pensión alimentaria para las personas adultas mayores en situación de pobreza»","authority":"Congreso de la Nación Paraguaya","number":"5371","issued":{"date-parts":[[2014,11,27]]},"language":"es","URL":"https://www.bacn.gov.py/leyes-paraguayas/3065/ley-n-5371-modifica-el-articulo-3-de-la-ley-n-372809-que-establece-el-derecho-a-la-pension-alimentaria-para-las-personas-adultas-mayores-en-situacion-de-pobreza","note":"Promulgación 27-11-2014, publicación 01-12-2014 (BACN)."}`
- `{"id":"ley5483_2015","type":"legislation","title":"Ley N° 5483 que modifica el artículo 8° de la Ley N° 3728/09 «Que establece el derecho a la pensión alimentaria para las personas adultas mayores en situación de pobreza»","authority":"Congreso de la Nación Paraguaya","number":"5483","issued":{"date-parts":[[2015,10,5]]},"language":"es","URL":"https://www.bacn.gov.py/leyes-paraguayas/4466/ley-n-5483-modifica-el-articulo-8-de-la-ley-n-372809-que-establece-el-derecho-a-la-pension-alimentaria-para-las-personas-adultas-mayores-en-situacion-de-pobreza","note":"Promulgación 05-10-2015, publicación 07-10-2015 (BACN)."}`
- `ley6381_2020` (existante) : corriger la note : « Promulgación 02-01-2020, publicación 15-01-2020 (BACN) ;
  sanción Diputados 16-09-2019. Texto completo leído en la BACN (ficha 9312). » La note actuelle dit « Sanción
  02-01-2020 » : **contradiction** (le 02-01-2020 est la promulgation).
- `{"id":"ley6795_2021","type":"legislation","title":"Ley N° 6795 que establece condiciones y exigencias para la suspensión o exclusión de las personas adultas mayores al régimen de la pensión alimentaria establecido en la Ley N° 3728/2009","authority":"Congreso de la Nación Paraguaya","number":"6795","issued":{"date-parts":[[2021,10,29]]},"language":"es","URL":"https://www.bacn.gov.py/leyes-paraguayas/11290/ley-n-6795-establece-condiciones-y-exigencias-para-la-suspension-o-exclusion-de-las-personas-adultas-mayores-al-regimen-de-la-pension-alimentaria-establecido-en-la-ley-n-37282009-que-establece-el-derecho-a-la-pension-alimentaria-para-las-personas-adultas-mayores-en-situacion-de-pobreza","note":"Promulgación y publicación 29-10-2021 (BACN); objeción total (Decreto 5873/2021) rechazada."}`

## 3. Ley 7322/2024 et Decreto 2519/2024 — trace VÉRIFIÉE ; partie objetée INDÉCIDABLE ICI

Fiche BACN 12625 (promulgation et publication 28-10-2024), formule finale : « Aceptada la objeción parcial
formulada por el Poder Ejecutivo en el Decreto Nº 2519, de fecha 12 de setiembre de 2024 y se sanciona nuevamente
la parte no objetada, según Resolución Honorable Camara de Senadores Nº 816, de fecha veinticinco de setiembre de
dos mil veinticuatro y la Resolución Honorable Cámara de Diputados Nº 2351, de fecha quince de octubre de dos mil
veinticuatro, de conformidad con lo establecido en el artículo 208 de la Constitución. »

La BACN ne publie ni le décret ni le texte d'août 2024 : **quelle partie a été objetée est indécidable ici**. Comme
l'objection a été acceptée, le texte publié est la seule partie non objetée. Pistes : SILpy (expédient de la loi),
Gaceta (Decreto 2519/2024), Resoluciones HCS 816/2024 et HCD 2351/2024.

Contenu utile du texte publié (pour mémoire) : art. 3 (65 ans ; paraguayen avec 5 ans de résidence ou étranger avec
30 ans ; « no menor al 25% […] del salario mínimo legal vigente », réajusté automatiquement ; 60 ans pour handicap
sévère ; 55 ans pour les communautés indigènes) ; art. 5 (incorporation automatique « como potenciales
beneficiarios » après vérification par le MDS sous 60 jours) ; art. 6 (intégration graduelle selon le budget, des
plus âgés aux plus jeunes) ; art. 9 (30 000 nouveaux bénéficiaires par an au minimum) ; art. 12 (exclusions) ;
art. 19 (abroge la Ley 3728/2009 et les Leyes 5483, 5371, 6381, 6795 et 7232).

Phrase pour le guide :
> The Executive partially vetoed the bill (Decreto N° 2519 of 12 September 2024); Congress accepted the veto and
> re-enacted the part that was not vetoed, which became Ley N° 7322/2024.

Clé : `ley7322_2024` (existante). Corriger sa note : « Aprobada Diputados 07-08-2024, sancionada Senado 14-08-2024;
objeción parcial (Decreto 2519 del 12-09-2024) aceptada: Res. HCS 816 (25-09-2024) y Res. HCD 2351 (15-10-2024);
parte objetada no indicada por la BACN. » Ajouter `decreto2519_2024` seulement après lecture du décret.

## 4. Ley 4290/2011 (IPS, art. 59 du Decreto-Ley 1860/50) — VÉRIFIÉ sur BACN

Fiche BACN 3670 : promulgation 01-04-2011, publication 06-04-2011 (sanction : Sénat 17-03-2011, art. 204).
https://www.bacn.gov.py/leyes-paraguayas/3670/ley-n-4290-establece-el-derecho-a-solicitar-reconocimiento-de-servicios-anteriores-en-el-instituto-de-prevision-social

Art. 4 : nouvel art. 59 du Decreto-Ley 1860/1950 : quatre jubilaciones (ordinaria ; invalidez por enfermedad común ;
invalidez por accidente del trabajo o enfermedad profesional ; proporcional). Conditions de la retraite
proportionnelle : « el asegurado que se encuentre retirado de la actividad laboral, haya cumplido sesenta y cinco
años de edad y tenga setecientos cincuenta semanas de cuotas como mínimo. Esta Jubilación será proporcional al
tiempo de aportes efectivamente realizados; será financiada por el Fondo Común de Jubilaciones y Pensiones, y los
aspectos financieros y operativos vinculados a ella, serán establecidos reglamentariamente por el Instituto de
Previsión Social. »

**La loi ne donne pas de taux** : le calcul est renvoyé au règlement de l'IPS (à trouver). Autres articles :
art. 1-3, reconnaissance des services antérieurs à février 1974 (Ley 430/1973) ; art. 5, la cotisation de la
Ley 3404/2007 compte pour l'âge et l'ancienneté de toutes les retraites, sauf invalidité.

Phrase pour le guide :
> Since Ley N° 4290/2011 (art. 4, amending art. 59 of Decreto-Ley N° 1860/1950), an insured person who has stopped
> working, is at least 65 and has at least 750 weeks of contributions can claim a proportional pension. It is
> proportional to the contributions actually paid; the Instituto de Previsión Social sets its calculation by
> regulation.

Clé : `ley4290_2011` (existante). Corriger : `issued` 2011-04-01 (promulgation BACN ; l'actuel 2011-04-06 est la
date de publication) ; note : « Promulgación 01-04-2011, publicación 06-04-2011 (BACN, ficha 3670); texto leído en
la BACN. » Garder l'URL Gaceta (n° 67) ou ajouter l'URL BACN dans la note.

## Lacunes à verser au backlog

- Ley 3728/2009 : texte, date de promulgation et Gaceta (fiche BACN 153 rompue). Gaceta 2009 quand elle répondra.
- Decreto 2519/2024 : partie objetée de la Ley 7322 (SILpy, Gaceta, Res. HCS 816/2024, HCD 2351/2024).
- Decreto 3816 (joint à la Ley 6381) et Decreto 6578 (joint à la Ley 6795) : non lus (PDF inaccessibles par curl).
- Date d'effet de la Ley 6381/2020 : deux lectures de l'art. 9 nouveau, non tranchées.
- Règlement IPS du calcul de la jubilación proporcional (taux) : non trouvé ici.
- `ley6381_2020` : note erronée (« Sanción 02-01-2020 ») ; `ley4290_2011` : `issued` = date de publication.
