# Lot A — cotisations IPS : compte rendu des fiches (passe du 2026-12-18)

Lecture seule sur le dépôt ; aucune fiche, aucun chapitre, aucune référence n'a été modifié. Tout ce qui suit est à
reporter par l'humain. **V** = page ou PDF ouvert et lu pendant cette passe ; **NV** = snippet de moteur ou presse.
Fichiers téléchargés dans `/tmp/la/` (non versionnés ; à re-télécharger si besoin).

Accès constatés (2026-12-18) : `portal.ips.gov.py` (curl) : échec réseau ; Wayback `web.archive.org/web/2025/…` :
**le PDF de l'IPS `1516730167.pdf` a été servi (HTTP 200, 867 631 octets)**, mais `contenu.php?c=466` en Wayback
→ 404, et le CDX → « Temporarily Offline » (pas de 429 cette fois). BACN, Justia, impuestospy, MTESS, grupovierci :
accessibles.

---

## ips-tabla-aportes-2025
**Statut : indécidable depuis ce poste (couverture datée ci-dessous) ; matière partielle utile.**

Résultat.
- La table officielle (base, plafond, plancher, aguinaldo, décembre 2025) n'a **pas** été lue. `c=466` : échec direct,
  404 en Wayback ; CDX hors service. Snippet de recherche (NV) : la page `c=466` décrit le passage 36 → 120 mois,
  pas une table de plafonds.
- **V** — PDF IPS « Preguntas y respuestas de los trabajadores y empleadores » (Wayback
  `https://web.archive.org/web/2025/https://portal.ips.gov.py/sistemas/ipsportal/archivos/archivos/1516730167.pdf`,
  pp. 27-41 de la brochure ; **édition ancienne**, SML cité G 2.041.123 = barème de 2017-2018, donc *pas* la table de
  2025). Extraits : « El Salario Mínimo Legal es la base mínima de cálculo del aporte. La ley también establece que
  ninguna cotización puede hacerse sobre un salario inferior al Salario Mínimo Legal » ; « El salario se define como la
  remuneración total … La única excepción es el aguinaldo y bonificación familiar que por tanto no forma parte del
  salario » (→ aguinaldo exclu de la base, plancher = SML ; **aucun plafond** lu dans ces pages). Tableau des taux :
  « Servicio doméstico 9 % / 14 % ; Trabajador ANDE 6 % / 12 % ; Magisterio Público 5,5 % / 2,5 % ; … Jubilados y
  Pensionados del IPS 6 % del Haber Jubilatorio ; Jubilados de Magisterio Público 5,5 % ; Trabajadores independientes
  13 % sobre la base imponible … no será inferior al SML vigente (Ley 4933/13) ».
- **V** — MTESS, *Guía de Seguridad Social para trabajadores asalariados del sector privado* (oct. 2025),
  https://www.mtess.gov.py/wp-content/uploads/2025/10/Guia-de-Seguridad-Social-para-trabajadores-Asalariados-del-Sector-Privado-MTESS-MODIFICADO-FINAL.pdf,
  § 3.4 p. 22-23 : « El aporte mensual que el empleador debe realizar es del 16,5 % … El aporte del trabajador es del 9 % » ;
  exemple sur le SML « G 2.899.048 … Decreto Nº 4122 del 27 de junio de 2025 » (travailleur G 260.914 ; employeur
  G 478.343). § 3.5 p. 24 : répartition « 12 % fonds retraites / 12 % fonds santé / 1 % administration » avec notes :
  « 12 % del aporte conforme a la Ley N.º 7446/2024 », « Reducción del aporte administrativo al 1 % conforme a la Ley
  N.º 7446/2024 ». Doctrine d'une administration tierce (MTESS), non table IPS ; aucun plafond ni plancher chiffré lus
  (recherche de « tope / máximo / plafon » : seulement délais et subsides). Note : 12+12+1 = 25 contre 9+16,5 = 25,5 :
  l'écart de 0,5 pt n'est pas expliqué dans le guide (phase transitoire de la Ley 7446 art. 8-9 ? NV).

Requêtes (2026-12-18) : curl portal IPS ×2 (échec) ; Wayback `web/2025/…c=466` (404) ; Wayback `…1516730167.pdf`
(200, lu) ; CDX c=466 (service hors ligne) ; web « bacn … Ley 7446 120 meses » (→ c=466 en snippet) ; web « IPS aporte
2,5 % 2026 … » (→ portail `noticia.php?cod=3483`, budget 2026 : NV, non ouvert).
Couverture : table de déc. 2025 non lue ; cherche encore : Resolución C.A. IPS sur la base/plafond (impuestospy publie
des Res. C.A. de 2026 : voir `…/resolucion-c-a-n-025-004-2026`, `046-015/2026`) ; Res. C.A. 016-013/2025 (25-03-2025, cf.
fiche reglamentacion) — non retrouvée en texte intégral.

Clé proposée : `mtess-guia-seguridad-social-2025` — *Guía de Seguridad Social para Trabajadores Asalariados del Sector
Privado*, MTESS, Dirección General de Seguridad Social, oct. 2025, URL ci-dessus. (La brochure IPS ancienne : à ne pas
citer pour 2025.)

Chapitre : la phrase « No ceiling and no floor on the base of employees are set by the texts identified here »
(`cotisations_sociales/_ips.qmd`, point 2 « Base ») peut être complétée : « The contribution base is not below the
statutory minimum wage and excludes the aguinaldo and family bonus [IPS brochure, ancienne édition — NV pour 2025] » —
**seulement** si l'on admet une brochure datée de ~2018 ; sinon laisser. Ajout sûr, de statut « doctrine » :
« The employer's rate, including the additional 2.5 %, is 16.5 % [@mtess-guia-seguridad-social-2025, § 3.4] ».

---

## ips-textos-1943-1987
**Statut : partielle (Ley 430/1973 et Ley 1286/1987 lues en entier ; DL 17.071/1943, DL 1860/50, Ley 375/56, Ley 537/58 non lus).**

Résultat (V).
- **Ley 430/1973** — PDF `https://www.portafoliocorporativo.com.py/archivos/LEY_No_430.pdf` (texte, 25 p.) ; fiche BACN
  `https://www.bacn.gov.py/leyes-paraguayas/2601/…`. Promulgation : « Asunción, 28 de Diciembre de 1.973 » (signature
  Stroessner). **Art. 4** (ressources du *Beneficio de Jubilaciones y Pensiones Complementarias*, régime à part) :
  a) « contribución mensual obligatoria de los empleadores … del dos por ciento sobre los salarios » ; b) « aporte
  mensual obligatorio de los trabajadores … del tres por ciento sobre el salario » ; c) 5 % (continuité, art. 25) ;
  d) « aporte adicional … del cinco por ciento » (reconnaissance de services) ; f) jubilé par exoneración 15 % / 10 %.
  **Art. 14** : « El monto del aporte complementario por servicios reconocidos … del cinco por ciento sobre la totalidad
  de los salarios » → c'est le **RSA**, *pas* le 2,5 % (voir ips-adicional-2-5-origen). Les taux de ce régime
  complémentaire (employeur 2 %, travailleur 3 %) sont des taux antérieurs à 1992 **du régime complémentaire** ; ils ne
  donnent pas les taux du régime de base de 1956.
- **Ley 1286/1987** — BACN `https://www.bacn.gov.py/leyes-paraguayas/8309/…` ; « Fecha de Promulgación : 14-12-1987 »
  (le titre de la Ley 98 dit « 4 de diciembre de 1987 » : date de sanction probable ; NV). **Art. 5** : « Dichos
  jubilados y pensionados están obligados a aportar mensualmente al Instituto de Previsión Social, el siete por ciento
  calculado sobre el monto de su jubilación o pensión, como recurso de los riesgos mencionados [enfermedad, maternidad y
  accidentes] … Este mismo porcentaje aportarán los pensionados en virtud de la Ley N° 375/56 y sus modificaciones. »
  Art. 6 : plafond de la jubilación Ley 430 = « doscientos cincuenta veces el salario mínimo diario » (300 fois avec la
  pension Ley 375). Art. 2 : exemption d'aportes (assuré cumulant pension de vieillesse Ley 375 et jubilación Ley 430 et
  qui travaille encore).
- Autres : Ley 537/1958 (maîtres, BACN `…/4403/…`, **non lu**) ; BACN Ley 3404/2007 (modifie l'art. 25 Ley 430, titre
  lu seulement : « Ley N° 98, de fecha 31 de diciembre de 1992 »). DL 17.071/1943, DL 1860/50 et Ley 375/56 : aucun
  texte intégral trouvé en 3 requêtes ; le **PDF IPS `archivos/1737376516.pdf`** (« Índice – Decretos y leyes », 412 p.,
  NV, snippets) semble compiler les textes institutionnels ; URL du portail IPS **injoignable** (échec curl) ; Wayback non
  essayé pour ce fichier (budget).

Requêtes : « bacn Ley 430 1973 IPS », « bacn Ley 1286 1987 IPS », « bacn Ley 537 1958 », + curl/Wayback IPS. Pas fait :
DL 1860/50 et Ley 375/56 (ne figurent pas par intitulé en BACN dans les résultats).

Clés proposées : `ley430_1973` — Ley N° 430/1973 « Que establece el derecho al beneficio de jubilaciones y pensiones
complementarias a cargo del IPS », 28-12-1973, https://www.bacn.gov.py/leyes-paraguayas/2601/establece-el-derecho-al-beneficio-de-jubilaciones-y-pensiones-complementarias-a-cargo-del-instituto-de-prevision-social ;
`ley1286_1987` — Ley N° 1286/1987 « Que modifica y amplía disposiciones de las leyes que rigen el IPS », promulg.
14-12-1987, https://www.bacn.gov.py/leyes-paraguayas/8309/ley-n-1286-modifica-y-amplia-disposiciones-de-las-leyes-que-rigen-el-instituto-de-prevision-social-ips.

Chapitre (`cotisations_sociales/_ips.qmd`, § historique, ligne ~28) : « None of these texts is identified here in its
original wording. The contribution rates that applied before 1992 … are not established … » → proposé : « Two of these
texts have been read: Ley 430/1973 (supplementary pensions, financed by 2 % of wages from employers and 3 % from
workers [@ley430_1973, art. 4 a, b]) and Ley 1286/1987, which already required pensioners to contribute 7 % of their
pension to the IPS for sickness, maternity and accident cover [@ley1286_1987, art. 5]. The general-scheme rates before
1992 remain unidentified (Decreto-Ley 1860/50 and Ley 375/56 not read). »
Et dans la section « pensioners » (ligne ~154) : « whether it existed before is not established » → « it replaced a
7 % contribution set by Ley 1286/1987, art. 5 [@ley1286_1987] » (la baisse de 7 % à 6 % est donc un fait lu).

---

## ley98-1992-gaceta
**Statut : partielle — date de promulgation tranchée (31-12-1992, deux sources), date de publication incohérente (non tranchée).**

Résultat (V).
- BACN `https://www.bacn.gov.py/leyes-paraguayas/4394/ley-n-98` : « Fecha de Promulgación : 03-12-1992 ; Fecha de
  Publicación : 22-12-1992 » ; mais le texte BACN se termine par « sancionándose la Ley, a diez días del mes de diciembre
  del año un mil novecientos noventa y dos » → promulgation **antérieure** à la sanction : champ BACN impossible.
- Justia, `https://docs.paraguay.justia.com/nacionales/leyes/ley-98-dec-22-1992.doc` (texte signé, lu via `strings`) :
  « Asunción, 31 de diciembre de 1992.- Téngase por Ley de la República, publíquese e insértese en el Registro Oficial. »
  → **promulgation = 31 décembre 1992** (le « 22 » de l'URL Justia est un autre champ, NV).
- Corroboration : titre BACN de la Ley 3404/2007 : « … ARTICULO 4° DE LA LEY N° 98, DE FECHA 31 DE DICIEMBRE DE 1992 »
  (snippet NV).
- Conséquence : une publication au Registro Oficial le **22-12-1992 est impossible** si la promulgation date du 31-12 ;
  la date de publication de BACN est donc fausse ou la date de la Gaceta est postérieure. Seul le fascicule du Registro
  Oficial (janvier 1993 ?) trancherait.

Requêtes : lecture BACN (cache) ; recherche web « Ley 98 1992 … promulgada diciembre 1992 » ; Justia ; morinigoyasociados
(page sans date en pied) ; baselegal (rendu JS : non lisible). Catalogue Gaceta non étendu (consigne).

Clé : `ley98_1992` existe déjà (ne pas changer). 

Chapitre : « Ley N° 98, published on 22 December 1992 » (ligne 32) → « Ley N° 98, sanctioned on 10 December 1992 and
promulgated on 31 December 1992 [@ley98_1992] » ; ajouter en note : « BACN gives 3 December (promulgation) and 22
December (publication) 1992, which contradict the signed text. » Garder « publication : non établie ».

---

## ips-aporte-estado-1-5
**Statut : partielle — le texte n'a pas été modifié par la Ley 7446 (lu) ; l'application réelle : presse seulement.**

Résultat.
- **V** — Gaceta Oficial N° 269, 30-12-2024 (PDF `https://grupovierci.brightspotcdn.com/e5/7e/a61a019d48309abaf0384fb0698e/ley-7446.pdf`,
  7 p., **scan lu par OCR `spa`**, 4 extraits cités ci-dessous vérifiés deux fois dans le texte) : l'**art. 7 incorpore un
  « artículo 17 (bis) »** (« Art. 17 (bis). Recursos del Instituto. El aporte adicional del empleador del 2,5 % … »), il ne
  remplace pas l'art. 17 ; l'art. 9 renvoie aussi à « el artículo 17 (bis) ». L'art. 8 (nouvel art. 24) parle des
  « artículo 17, incisos a), b), ll), y m), modificado por esta ley » : renvoi à un art. 17 que la loi ne modifie pas
  (l'incise c) n'y figure pas parmi les bases de l'art. 24). L'art. 11 : « Quedan derogadas todas las disposiciones que
  se opongan expresa o tácitamente ». **Aucune abrogation expresse de l'art. 17 c) ni de l'art. 17 i).**
  → La Resolución C.A. 025-004/2026 (impuestospy, V) cite l'art. 7 comme « Art. 17° » (sans « bis ») : c'est une
  retranscription inexacte ; le texte de la Gaceta fait foi. **Le chapitre, qui s'appuie sur « article 17 modificado »,
  doit être corrigé** (voir plus bas).
- NV (presse 2025, jamais le texte légal) : « el Estado paraguayo debe transferir al IPS un aporte obligatorio (1,5 %
  sobre los salarios) » (Última Hora, `…/alarmantes-cifras-del-ips-estado-y-sector-privado-le-deben-usd-1-751-millones`) ;
  « Deuda del Estado con IPS llega a USD 641 millones … 1,5 % de los salarios declarados … que no ha sido abonado »
  (RDN, 09-08-2025) ; « una deuda histórica que nunca fue pagada » (ABC, 07-07-2025). → Le 1,5 % est présenté, côté IPS
  et presse, comme **dû mais non payé**. Ce n'est pas un texte ; à citer comme déclaration de l'IPS (NV), et PGN non lu.
- Fonds d'imprévus (Ley 98 art. 24 : « Fondo de Imprevisto. Anualmente se destinará … la totalidad del aporte del
  Estado ») : l'art. 8 de la Ley 7446 réécrit l'art. 24 et **ne reprend pas** ce fonds dans le passage lu (OCR p. 6 :
  Fondo de Enfermedad-Maternidad et Fondo de Administración seulement). Le fonds d'imprévus n'apparaît plus dans le
  nouvel art. 24 → à vérifier : ce silence est un fait lu, la lecture « le fonds est supprimé » reste une inférence.

Requêtes : web « IPS aporte del Estado 1,5 % Ley 98/92 … » ; « IPS Estado aporte 1,5 % PGN transferencia 2025 deuda » ;
« Ley 7446/24 IPS aporte del Estado artículo 17 inciso c » (non pertinent) ; lecture OCR Ley 7446. PGN/états financiers IPS
non ouverts (IPS portail injoignable).

Clé : `ley7446_2024` existe déjà ; ajouter comme source du fait « art. 17 (bis) » la Gaceta N° 269 (cf. ci-dessous
« gaceta-269-2024 » proposée) ; presse : `ultimahora-deuda-estado-ips-2025` (NV) — à n'utiliser que citée comme
« selon l'IPS ».

Chapitre (`cotisations_sociales/_ips.qmd`, ligne 77) : « Its new article 24 refers to an article 17 "modificado por
esta ley", although no article of that law amends article 17 » → « The 2024 reform adds an article 17 *bis* (2.5 %
additional employer contribution) without amending article 17; its new article 24 nonetheless refers to "el artículo 17,
incisos a), b), ll), y m), modificado por esta ley" [@ley7446_2024, arts. 7, 8]. Neither the reform nor a later text read
here repeals the State's 1.5 % (art. 17 c); the IPS and the press describe it as owed but unpaid (not verified
against the budget law). » Le « (art. 7) new article 17 » de la ligne 7 reste correct mais s'appelle « art. 17 bis ».

---

## ips-adicional-2-5-origen
**Statut : partielle — répartition 1,5 % / 1 % et fondement du 1 % tranchés ; fondement du 1,5 % (SENEPA) non lu.**

Résultat.
- **Piste « Ley 430/73 art. 14 » : fausse** (V, Ley 430 art. 14 = aporte complementario de 5 % pour RSA, §
  ips-textos). Le PDF IPS ancien cite « RSA (Art. 14° Ley 430/73) * Aporte adicional del 2,5 % para SENEPA, SNPP y
  SINAFOCAL » : l'art. 14 se rapporte à la ligne RSA, l'astérisque est une note distincte ; mise en page confuse.
- **V** — Répartition **officielle IPS** (même brochure, Wayback, p. 38 « El aporte patronal adicional del 2,5 % »,
  « Todos los empleadores del Régimen General están obligados por ley a realizar un aporte adicional del 2,5 % sobre la
  nómina … 1,5 % se destina al Ministerio de Salud Pública y Bienestar Social, para financiar programas de prevención y
  los gastos del SENEPA ; 1 % se destina al Servicio Nacional de Promoción Profesional (SNPP) y al Sistema Nacional de
  Formación y Capacitación Laboral (SINAFOCAL) »).
- **V** — Fondement du **1 %** : Ley 1652/2000 (Sistema Nacional de Formación y Capacitación Laboral), BACN
  `https://www.bacn.gov.py/leyes-paraguayas/1733/ley-n-1652--crea-el-sistema-nacional-de-formacion-y-capacitacion-laboral`,
  ressources du système : « f) el aporte patronal del 1 % (uno por ciento) sobre las remuneraciones pagadas a los
  trabajadores de las empresas privadas » (numéro d'article non relevé dans l'extrait : à confirmer, art. 7 f selon
  l'intitulé du Decreto 5000/2005, NV). Décret 15904/2001 (BaseLegal, snippet NV) : « El recaudo de los recursos
  provenientes del 1 % de las nóminas salariales estará a cargo del Instituto de Previsión Social ». BaseLegal :
  Ley 1265/1987 (modifiant la Ley 253/71 du SNPP) « derogada por el artículo 17 de la Ley 1652/2000 » (snippet NV).
- **NV** — Fondement du **1,5 % (SENEPA)** : presse (Última Hora : « 2,5 % … Senepa 1,5 % et SNPP 1 % ») ; texte non
  trouvé en 3 requêtes (SENEPA, Ley 836/80 Código Sanitario sortie en résultat, non lue).
- **V (Gaceta)** — Ley 7446 art. 9 : le 2,5 % est transféré au Fonds maladie-maternité de l'IPS « de manera gradual … con
  un incremento anual del 0,5 p.p., a partir del ejercicio fiscal inmediato posterior a la promulgación » ; « El
  Instituto … actuará como agente recaudador y transferirá al MSPyBS y al MTESS, mensualmente, la diferencia » ;
  « El Poder Ejecutivo, a través del MEF, reglamentará los procedimientos ».

Requêtes : « IPS aporte patronal adicional 2,5 % SENEPA SNPP SINAFOCAL ley agente recaudador » ; « SNPP … Ley 1652/2000
artículo » ; « SENEPA 1,5 % … Ley 836/80 » ; « Sinafocal Ley 1652 … 1 % ». Prochaine requête : texte de la loi du SENEPA
(Ley 1.7xx ? création du SENEPA / « Servicio Nacional de Erradicación del Paludismo » BACN) ; l'art. 17 de la Ley 1652
(texte exact) ; décret MEF de l'art. 9.

Clés proposées : `ley1652_2000` — Ley N° 1652/2000 « Que crea el Sistema Nacional de Formación y Capacitación Laboral »,
26-12-2000 (date NV), BACN URL ci-dessus ; `ips-preguntas-respuestas-aporte-obrero-patronal` — IPS, *Preguntas y
respuestas de los trabajadores y empleadores*, brochure sans date (2017-2018 d'après le SML cité), Wayback URL
ci-dessus. `gaceta-269-2024` — *Gaceta Oficial* N° 269, 30-12-2024, Ley N° 7446, URL grupovierci ci-dessus.

Chapitre (ligne 138-148) : « The text that created it … are not identified here; nor is the way the 2.5 % was shared
… Its history therefore begins, in this chapter, with the reform of 2024. » → « The 2.5 % is shared as 1.5 % for the
Ministry of Health (SENEPA programmes) and 1 % for the SNPP and SINAFOCAL [IPS brochure, V]; the 1 % rests on Ley
1652/2000 (« aporte patronal del 1 % », [@ley1652_2000]); the legal basis of the 1.5 % is not identified. The 2024 law
(art. 9) shifts the 2.5 % to the IPS sickness fund in steps of 0.5 point a year from the fiscal year following
promulgation, the IPS transferring the balance monthly to the two ministries. » Retirer l'hypothèse « Ley 430/73 art. 14 ? ».

---

## ips-17i-actualidad
**Statut : tranchée dans les limites des textes lus (aucune modification de l'art. 17 i trouvée) ; une trouvaille antérieure à 1992.**

Résultat (V).
- Texte de l'art. 17 de la Ley 98 relu (BACN `…/4394/ley-n-98`) : « i) La cuota del beneficiario de Jubilaciones y
  Pensiones, que será del 6 % (seis por ciento) del monto de los respectivos beneficios ».
- Les modifications de la Ley 98 lues : **Ley 2263/2003** (BACN `…/4932/…`) ne modifie que les arts. 33, 62, 63, 64
  (texte complet lu : 2 articles) ; **Ley 7446/2024** (Gaceta, OCR) : modifie arts. 59, 60, 61 (DL 1860/50), 6 (Ley 98), 25
  (Ley 430), 24 (DL 1860/50), incorpore 17 bis ; **pas l'art. 17**. Pas d'abrogation expresse de l'incise i.
- Cohérence : le tableau de l'IPS (brochure, V) dit « Jubilados y Pensionados del IPS : 6 % del Haber Jubilatorio » ;
  la Resolución C.A. 025-004/2026 (impuestospy, V) ne le modifie pas. Mais ce n'est pas un consolidé : d'autres lois
  (Ley 4290/2011 art. 4 — modifie l'art. 59 ; Ley 5407/2015 — domestiques ; Ley 4933/13 ; Ley 7633/2026) n'ont pas été
  ouvertes pour l'art. 17 : « absence de modification » = **non trouvée dans ces textes**, pas prouvée. BaseLegal
  (« Modificado por » par article) : page rendue en JS, **non lisible** depuis curl.
- **Antécédent (V)** : Ley 1286/1987 art. 5 : 7 % sur la pension (voir ips-textos).

Requêtes : web « Ley 98/92 … 6 % jubilados art. 17 … modificado » ; lectures BACN 2263, OCR Ley 7446 ; BaseLegal ×3 (JS).

Chapitre (ligne 154) : « The contribution thus dates, in the texts identified here, from the unified scheme of 1992;
whether it existed before is not established » → « A 7 % contribution on pensions already existed under Ley 1286/1987
(art. 5); the 1992 law lowered it to 6 %; no later law read here amends this rate (the 2024 reform leaves article 17
unchanged) ». Garder une ancre « consolidé non lu ».

---

## reglamentacion-ley7446-art9
**Statut : indécidable (décret/règlement MEF de l'art. 9 non trouvé), matière nouvelle utile.**

Résultat.
- L'art. 9 (V, Gaceta 269) charge le Pouvoir exécutif, par le MEF, de réglementer.
- **V** — Resolución C.A. IPS N° 025-004/2026 (Acta 025/2026, 09-04-2026), impuestospy
  `https://impuestospy.com/impuestos/resolucion-c-a-n-025-004-2026` : cite les art. 7 et 8 de la Ley 7446 pour le régime
  MIPYMES (Ley 7444/2025) : ne règlemente pas l'art. 9.
- **V** — Resolución C.A. IPS N° 046-015/2026 (02-07-2026), `https://impuestospy.com/impuestos/resolucion-c-a-n-046-015-2026/` :
  « la Ley N° 7446/2024 … se halla reglamentada por la **Resolución C.A. N° 016-013/2025, de fecha 25 de marzo de 2025** »
  (actualisation des salaires par l'IPC, art. 6 : **hors art. 9**).
- NV : presse (Agenda Paraguay, 28-05-2025) : « en 2025 retendrá el 0,5 %, en 2026 el 1 %, en 2027 el 1,5 %, hasta
  completar el 2,5 % en 2028 » ; compte de l'art. 9 : 0,5 pt par an pendant 5 ans à partir de 2025 donnerait 2,5 % en
  2029 (2025: 0,5 ; 2026 : 1,0 ; 2027 : 1,5 ; 2028 : 2,0 ; 2029 : 2,5) : le « 2028 » de la presse est NV et incompatible.
- Aucune fiche BACN de la Ley 7446 trouvée (SILpy injoignable ; BACN ne sort pas pour 7446 dans 3 requêtes).

Requêtes (2026-12-18) : « decreto reglamenta artículo 9 Ley 7446/2024 aporte patronal 2,5 % MEF … » ; « Decreto
reglamentario Ley N° 7446/2024 … » ; « impuestospy.com Ley 7446 2024 IPS decreto » ; « bacn Ley 7446 … ». Couverture :
web jusqu'à ~juillet 2026 (les résultats les plus récents) ; Gaceta 2025-2026 non parcourue ; Res. C.A. 016-013/2025 non
retrouvée en texte. Prochaine requête : portail IPS « Resoluciones C.A. 2025 » (via Wayback quand il redémarre) ;
impuestospy « Decreto 2025 Ley 7446 » ; Decreto du PE (nº ~ 3xxx/2025).

Chapitre : phrase « The text that created it … » inchangée ; ajouter après art. 9 : « No implementing decree under
article 9 was found (search of 2026-12-18) ».

---

## Références candidates (proposition seulement)
```json
[
 {"id":"gaceta-269-2024","type":"legislation","title":"Gaceta Oficial N° 269 — Ley N° 7.446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social","issued":{"date-parts":[[2024,12,30]]},"URL":"https://grupovierci.brightspotcdn.com/e5/7e/a61a019d48309abaf0384fb0698e/ley-7446.pdf","note":"copie PDF (scan) de la Gaceta ; art. 7 = art. 17 bis"},
 {"id":"ley430_1973","type":"legislation","title":"Ley N° 430 que establece el derecho al beneficio de jubilaciones y pensiones complementarias a cargo del Instituto de Previsión Social","issued":{"date-parts":[[1973,12,28]]},"URL":"https://www.bacn.gov.py/leyes-paraguayas/2601/establece-el-derecho-al-beneficio-de-jubilaciones-y-pensiones-complementarias-a-cargo-del-instituto-de-prevision-social"},
 {"id":"ley1286_1987","type":"legislation","title":"Ley N° 1286 que modifica y amplía disposiciones de las leyes que rigen el Instituto de Previsión Social (IPS)","issued":{"date-parts":[[1987,12,14]]},"URL":"https://www.bacn.gov.py/leyes-paraguayas/8309/ley-n-1286-modifica-y-amplia-disposiciones-de-las-leyes-que-rigen-el-instituto-de-prevision-social-ips","note":"date = promulgation (BACN) ; sanction 4-12-1987 (titre Ley 98, NV)"},
 {"id":"ley1652_2000","type":"legislation","title":"Ley N° 1652 que crea el Sistema Nacional de Formación y Capacitación Laboral","URL":"https://www.bacn.gov.py/leyes-paraguayas/1733/ley-n-1652--crea-el-sistema-nacional-de-formacion-y-capacitacion-laboral","note":"date 26-12-2000 d'après URL Justia, NV"},
 {"id":"mtess-guia-seguridad-social-2025","type":"report","title":"Guía de Seguridad Social para trabajadores asalariados del sector privado","author":[{"literal":"Ministerio de Trabajo, Empleo y Seguridad Social, Dirección General de Seguridad Social"}],"issued":{"date-parts":[[2025,10]]},"URL":"https://www.mtess.gov.py/wp-content/uploads/2025/10/Guia-de-Seguridad-Social-para-trabajadores-Asalariados-del-Sector-Privado-MTESS-MODIFICADO-FINAL.pdf"},
 {"id":"ips-resolucion-ca-046-015-2026","type":"legislation","title":"Resolución C.A. N° 046-015/2026 por la que se adopta un criterio único de actualización de salarios para el cálculo del haber jubilatorio","author":[{"literal":"Instituto de Previsión Social, Consejo de Administración"}],"issued":{"date-parts":[[2026,7,2]]},"URL":"https://impuestospy.com/impuestos/resolucion-c-a-n-046-015-2026/","note":"relais impuestospy (V-secondaire) ; cite Res. C.A. 016-013/2025 du 25-03-2025"},
 {"id":"ips-preguntas-respuestas-aporte-obrero-patronal","type":"report","title":"Preguntas y respuestas de los trabajadores y empleadores (Aporte Obrero Patronal)","author":[{"literal":"Instituto de Previsión Social"}],"URL":"https://web.archive.org/web/2025/https://portal.ips.gov.py/sistemas/ipsportal/archivos/archivos/1516730167.pdf","note":"brochure non datée (SML cité G 2.041.123, ~2017-2018) ; capture Wayback ; sert la répartition 1,5 %/1 % du 2,5 %"}
]
```
Déjà présentes (à vérifier par `socle-bibliographie`) : `ley98_1992`, `ley7446_2024`, `ley5407_2015`, `ley6380_2019`, `ley7633_2026`.

## Reports et lacunes
1. **Table IPS 2025 (plafond/plancher/aguinaldo)** : toujours non lue ; plancher SML et aguinaldo exclu : seulement dans une brochure ancienne (V). Rejouer Wayback `contenu.php?c=466` quand IA est en ligne, ou demander la Res. C.A.
2. **DL 17.071/1943, DL 1860/50, Ley 375/56, Ley 537/58** : textes originaux non ouverts ; piste : PDF IPS « Índice – Decretos y leyes » (`archivos/1737376516.pdf`, 412 p.) via Wayback ; Gaceta hors catalogue pour ces années.
3. **Ley 98** : publication au Registro Oficial non établie (BACN incohérent) ; seul le fascicule de la Gaceta (déc. 1992 / janv. 1993) tranche.
4. **1,5 % SENEPA** : fondement légal non lu (3 requêtes) ; article exact de la Ley 1652 (1 %) à relever.
5. **Aporte del Estado 1,5 %** : application effective seulement par presse (NV) ; PGN et états financiers IPS non lus.
6. **Décret/règlement MEF de l'art. 9 Ley 7446** : non trouvé ; Res. C.A. 016-013/2025 (25-03-2025) à ouvrir ; couverture web ~juil. 2026.
7. **Écart 12+12+1 = 25 contre 9+16,5 = 25,5** dans la Guía MTESS : lié à la mise en œuvre progressive (Ley 7446 arts. 8-9) ? à vérifier ; le chapitre ne doit pas additionner sans lire le calendrier.
8. **Fonds d'imprévus** (Ley 98 art. 24) absent du nouvel art. 24 : inférence, à confirmer par un consolidé.
9. OCR de la Gaceta 269 : texte lu, mais OCR à relire avant citation littérale (« 17 (bis) » confirmé deux fois, art. 7 et 9).
10. Technique à ajouter au guide : Wayback sert parfois des PDF de `portal.ips.gov.py` (essayer `web/2025/<url>` pour chaque `archivos/…pdf`) ; **Gaceta N° 269 publiée aussi sur `grupovierci.brightspotcdn.com`** ; impuestospy publie les Res. C.A. de l'IPS 2026 ; Justia (`docs.paraguay.justia.com/…ley-98-dec-22-1992.doc`) donne les signatures et dates de promulgation.
