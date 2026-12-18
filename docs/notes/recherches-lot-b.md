# Recherches — lot B (Caja Fiscal, IRP) — passe du 2026-12-18

Compte rendu des fiches `reglamentacion-ley7633`, `csj-inconstitucionalidad-ley7633`, `FR-IRP-01`, `FR-IRP-02`,
`FR-IRP-03` (voir `docs/notes/recherches.md`). Aucun fichier existant n'a été modifié.

Convention : **V** = page ou PDF ouvert et lu (HTML récupéré et lu en entier ou en extrait ciblé) ; **NV** = extrait de
moteur de recherche, presse non recoupée, ou page non ouverte. « Poste » = ce poste de travail (dnit.gov.py,
silpy.congreso.gov.py, csj.gov.py injoignables en direct).

Technique nouvelle utile : **Wayback fonctionne pour dnit.gov.py** (pages HTML, un seul essai chacune, HTTP 200) :
`https://web.archive.org/web/2026/https://www.dnit.gov.py/en/web/portal-institucional/decretos` (capture du
2026-06-15), `…/portal-institucional/irp` (capture du 2026-05-21), `…/portal-institucional/leyes` (capture du
2026-10-12). Aucun HTTP 429 rencontré sur ces trois appels. La page DNIT « Decretos » liste ~280 textes avec intitulé
complet ; c'est le moyen le plus rapide de dénombrer les décrets modificatifs.

---

## FR-IRP-01 — décrets modifiant le Decreto 3184/2019 — **TRANCHÉE** (pour ce que publie la DNIT)

**Résultat.** Deux décrets modifient l'Anexo du Decreto 3184/2019 ; ils sont maintenant identifiés, datés et lus.

| Décret | Date | Articles de l'Anexo modifiés | Statut | Source |
|---|---|---|---|---|
| **Decreto N° 4661/2020** « por el cual se reglamenta la retención del IRP sobre los premios en dinero provenientes de los juegos de azar … y se modifican los artículos 16 y 50 del anexo al Decreto N.° 3184/2019 » | Asunción, **31-12-2020** (Expediente SIME M.H. N° 100.040/2020) | art. 16 (administradoras de inmuebles et sociétés de mandat = agents de retenue de l'IRP) et art. 50 (jeux de hasard : agent de retenue pour tout prix en espèces ≥ G 500 000) ; crée en outre la retenue de 8 % sur les prix (art. 3) | V | impuestospy.com/impuestos/decreto-n-4-661-2020/ ; intitulé confirmé sur la page DNIT « Decretos » (Wayback 2026-06-15) |
| **Decreto N° 7047/2022** « por el cual se modifican los artículos 9°, 31, 40 y 54 del Anexo al Decreto N.° 3184/2019 » | Asunción, **10-05-2022** (Expediente M.H. SIME N.° 37.068/2022 ; Dictamen Abogacía del Tesoro N.° 210/2022) ; signé Mario Abdo Benítez / Oscar Llamosas | art. 9 (indemnités : seul l'excédent sur la limite légale est imposable), 31 (base imposable des ventes de meubles : le moindre de 30 % du prix de vente ou plus-value), 40 (inscription RUC dans les 30 jours ouvrables), 54 (autres revenus de services personnels) | V | impuestospy.com/impuestos/decreto-n-7-047-2022 ; aussi digestolegislativo.gov.py/detalles&id=12019 (NV, snippet) |

Extraits (V). Decreto 4661/2020, art. 11 : « Las disposiciones establecidas en el presente decreto entrarán en vigencia
a partir del 1 de enero de 2021, con excepción de lo dispuesto en el artículo 9º del presente decreto [= art. 16 de
l'Anexo], que entrará en vigencia a partir del día siguiente de su publicación. » Art. 10 (nouvel art. 50) : « …se
constituirá en Agente de Retención del IRP por cada premio en dinero que en forma individual sea igual o superior a
quinientos mil guaraníes (G. 500.000.-) ». Decreto 7047/2022, art. 1 (nouvel art. 9) : « Formará parte de la base
imponible del presente impuesto el monto que excediera el límite legal establecido en la legislación laboral, en
concepto de indemnización por falta de preaviso y por despido. »

**Décret associé (déjà dans le chapitre).** Decreto 3667/2020, **Asunción 5-06-2020** (Expediente M.H. N° 38.637/2020,
COVID-19), postpose au 1-01-2021 la retenue de l'IRP sur les prix de jeux (art. 1 : « Establécese la postergación de la
entrada en vigencia, hasta el 1 de enero de 2021, de la retención del Impuesto a la Renta Personal (IRP) … »). Lu sur
impuestospy.com/impuestos/decreto-n-3-667-2020/ (V) ; intitulé confirmé page DNIT (V). Date 5-06-2020 : nouvelle (la
note IRP ne la donnait pas).

**Autres décrets IRP vus sur la page DNIT « Decretos » (intitulés V ; textes non ouverts, donc effet sur l'Anexo non
vérifié)** : Decreto 3457/2020 (régime exceptionnel de facilités de paiement de l'IRP et période de régularisation —
COVID) ; Decreto 5193/2021 (objecte totalement le projet de loi 6726/2021 « que exonera el pago de intereses par le
fractionnement de l'IRP » : veto, **pas** une modification) ; Decreto 10701/13 (agent de retenue du ministère des
Affaires étrangères ; antérieur) ; Decreto 6560/16 et 6910/17 (modifs de l'ancien Decreto 9371/12 ; relèvent de
l'ancien IRP).

**Requêtes lancées (2026-12-18).** (1) web : « impuestospy decreto modifica artículos 9 31 40 54 Anexo Decreto
3184/2019 » → Decreto 7047/2022 ; (2) « POR EL CUAL SE MODIFICAN LOS ARTÍCULOS 16 y 50 DEL ANEXO AL DECRETO N° 3184/2019
IRP » → Decreto 4661/2020 ; (3) « Decreto 3667/2020 retención premios juegos IRP » ; (4) Wayback dnit.gov.py
`/decretos` et `/irp` (200) ; (5) fetch impuestospy des trois décrets.
**Couverture.** Liste DNIT « Decretos » telle qu'archivée au 2026-06-15 ; page IRP au 2026-05-21. Un décret postérieur
à juin 2026 ne serait pas vu. Gaceta Oficial non ouverte (n° de Gaceta des deux décrets non relevés).

**Clés proposées** : `decreto4661_2020`, `decreto7047_2022`, `decreto3667_2020` (cette dernière déjà utilisée dans le
chapitre : conserver). Entrées CSL-JSON à verser par `socle-bibliographie` : voir « Références candidates ».

**Changement proposé pour `site/en/fiscalite/_irp.qmd`.**
- Ligne ~115, phrase actuelle : « **Between 2020 and 2026**, the tax has been adjusted by regulation only: Decreto 3184/2019 … Resolución General N° 69/2020 … ; Decreto 3667/2020 postponed the withholding on game winnings from 30 June 2020 to 1 January 2021 [@decreto3667_2020, art. 1]. »
  → proposée : « … ; Decreto 3667/2020 of 5 June 2020 postponed the withholding on game winnings from 30 June 2020 to 1 January 2021 [@decreto3667_2020, art. 1]; Decreto 4661/2020 of 31 December 2020 regulated that withholding (8 % on prizes of G 500,000 or more, single and final) and rewrote articles 16 and 50 of the Annex to Decreto 3184/2019 [@decreto4661_2020, arts. 3, 9-11]; and Decreto 7047/2022 of 10 May 2022 rewrote articles 9, 31, 40 and 54 of the Annex (severance pay, sale of movable goods, registration, other income) [@decreto7047_2022, art. 1]. »
- Retirer les ancres `<!-- RECHERCHE FR-IRP-01 … -->` (ligne ~118) et le TODO « numéros et dates des décrets modifiant l'Anexo … » (ligne ~124) ; mettre à jour le registre `_gen/irp-reformes-registre.md` (source de données à ajouter côté `dispositifs/irp.yml`).
- Attention : le texte de l'Anexo cité dans le chapitre (arts. 9, 54, 31, 40, 16, 50) doit être celui **modifié** : le chapitre cite l'art. 9 (« severance pay up to the legal minimum, the excess … remaining taxable ») et l'art. 54 (vouchers, food cards) de l'Anexo ; vérifier qu'ils renvoient au texte consolidé 2022 et non au texte de 2019 [@decreto3184_2019, Anexo arts. 9, 54] → ajouter « as amended by [@decreto7047_2022] ». Idem l'art. 40 (le chapitre dit « register within 30 working days » via art. 60 ; l'art. 40 nouveau fixe aussi 30 jours ouvrables).

---

## FR-IRP-02 — lois 2020-2025 modifiant les arts. 47-70 de la Ley 6380/2019 — **PARTIELLE (aucune loi trouvée ; indécidable depuis ce poste en l'absence de SILpy)**

**Résultat.** Aucune loi modifiant les arts. 47-70 n'apparaît dans les sources lisibles ; deux indices convergents vont
dans ce sens, sans prouver l'absence.
1. **DNIT, page « Leyes » (Wayback 2026-10-12, V)** : la liste des lois fiscales comporte, côté Ley 6380, seulement
   la Ley 7067/23 « que modifica art. [100] numeral 3) inciso h) de la Ley 6.380/2019 » (**IVA**, hors IRP) ; elle ne
   contient pas de loi touchant le Título III. Autres lois de la liste hors IRP (6524/20 urgence COVID, 6656/20,
   6657/20, 6925/22, 6965/22, 7143/23 DNIT, 7271/24, 7467/25).
2. **BaseLegal, fiche Ley 6380/2019 (docs/9973f38c-e77c-11e9-aeeb-525400c761ca, extrait de moteur NV)** : « Modificado
   por : Artículo 1 de LEY N° 7067/23 … QUE MODIFICA EL ARTÍCULO 100 NUMERAL 3) INCISO H) ». La fiche principale
   `996f6c27-…` (V) est tronquée (mur d'inscription) : pas de liste « Modificado par » exploitable ; mais ses dates de
   versions (2019-09-26 … 2023-07-14) ne dépassent pas juillet 2023.
3. **DNIT, communiqué du 8-02-2023 (Wayback, V)** : « el citado rango permanece invariable desde la vigencia de la
   citada Ley Tributaria, es decir se encuentra vigente para los años 2020 al 2023 y siguientes » (seuil de G 80 M).
4. Texte BACN de la Ley 6380 (fiche 9332, V) : le texte lu est celui de 2019 ; la fiche ne signale pas de modification
   des arts. 47-70.
5. Presse 2026 (NV) : La Nación/Foco 10-08-2026 et Cambios Paraguay 11-08-2026 (« El umbral del IRP sin actualización
   desde 2020 … continúa fijado en G. 80 millones ») : cohérent, secondaire.
6. Un projet de loi sur le IRE (taux, ABC 17-10-2026, NV, snippet) et un projet SILpy « modifíquense los artículos 14,
   15 … » (expediente 144416, NV, snippet) existent : projets, pas des lois ; non lus.

**Pourquoi pas « tranchée ».** Le catalogue qui trancherait (SILpy, base législative du Congrès ; ou Gaceta 2020-2026
en recherche plein texte) est injoignable ou non indexé ; BaseLegal est tronqué. Une absence de loi dans une liste de
la DNIT et dans un moteur ne prouve pas qu'il n'y en a pas.

**Requêtes lancées (2026-12-18).** « "modifica" artículo "Ley N° 6380/2019" ley sancionada Congreso IRP… » ; « Ley que
modifica artículos de la Ley 6380/2019 impuesto a la renta personal Paraguay promulgada » ; « Ley 6380/2019 modificada
por Ley impuestospy "Modificado por" » ; « SILpy Ley 6380 modifica IRP sancionada 2024 2025… » ; « Ley 7143/2023
modifica Ley 6380/2019 artículo » ; fetch BACN 9332, BaseLegal 996f6c27, DNIT /leyes (Wayback).
**Couverture.** DNIT « Leyes » au 2026-10-12 ; BaseLegal versions jusqu'au 2023-07-14 ; BACN consulté le 2026-12-18
(texte non annoté). Non couvert : SILpy, Gaceta 2024-2026 plein texte, Digesto legislativo (digestolegislativo.gov.py,
vu dans les résultats mais non exploré : **piste à essayer** — rubrique « leyes modificadas »).
**Prochaine requête (rejouable).** digestolegislativo.gov.py (recherche « 6380 » + « modifica ») ; BACN : fiches des
lois 7067/2023 puis recherche web « bacn Ley 6380 artículo 56|62|63|64|69 modifica » ; Wayback SILpy.

**Changement proposé.** Aucun changement de fond : la phrase actuelle (« No law amending articles 47 to 70 … is
identified here ») reste exacte. Option : préciser « The DNIT's list of tax laws, as archived on 12 October 2026,
shows only one law amending Ley 6380 (Ley 7067/2023, article 100, VAT) [@ley7067_2023] » (clé proposée `ley7067_2023`,
fiche BACN non ouverte → à relever avant de citer).

---

## FR-IRP-03 — décret d'actualisation des montants (art. 139) — **PARTIELLE : aucun décret trouvé (absence très probable, non prouvée) ; et correction du chapitre sur le périmètre de l'art. 139**

**Résultat 1 (V) — le texte de l'art. 139.** BACN fiche 9332 (Ley 6380) : « Artículo 139. Los montos consignados o
estipulados en guaraníes en los **artículos 27, 39, 62 y 69** podrán ser actualizados por el Poder Ejecutivo tomando
como base el porcentaje de variación del Índice de Precios al Consumo (IPC) que se produzca en el periodo de doce meses
anteriores al 31 de diciembre de cada año … No obstante, la aplicación de dichos ajustes quedará suspendida hasta que la
variación acumulada no supere el 10 % (diez por ciento), calculado a partir de la vigencia de la presente ley o desde el
último ajuste. Los montos actualizados deberán ser publicados antes de finalizar el mes de enero del ejercicio en el
cual será aplicado. »
→ Les articles visés sont **27** (RESIMPLE, plafond G 80 M de l'IRE), **39** (estudio técnico, plafonds de précios de
transfert, ex. G 10 000 000 000), **62** (seuil G 80 M de l'IRP) et **69** (barème 50 M / 150 M). **L'art. 65 (plafond
G 30 M de revenus des familiares a cargo, n° 3) n'est pas dans la liste** : l'art. 139 ne permet pas d'actualiser ce
montant. La fiche (« G 80 M, 50 M, 150 M, 30 M ») et le chapitre (ligne ~89 : « the income limit for dependants may be
updated … [art. 139] ») sont donc inexacts sur ce point (vérifié sur le texte BACN, art. 65 n° 3 : « siempre que los
ingresos de cada uno de ellos no superen G. 30.000.000 (treinta millones de guaraníes) en el año »).

**Résultat 2 — pas de décret d'actualisation.** 
- DNIT, page « Decretos » (Wayback 2026-06-15, V) : aucun décret d'actualisation des montants des arts. 27/39/62/69 dans
  la liste (~280 textes) ; les seuls décrets IRP sont ceux listés sous FR-IRP-01.
- DNIT, communiqué 8-02-2023 (Wayback, V) : le seuil est « invariable depuis la vigencia de la Ley » (déjà cité).
- Presse d'août 2026 (NV) : seuil « sin actualización desde 2020 » ; La Nación 27-03-2026 ; blueliftai.tech (secondaire,
  « no encontramos un decreto »).
- **Raisonnement sur le seuil des 10 %** (calcul, non source) : l'art. 139 suspend l'ajustement tant que l'IPC cumulé
  depuis 2020 ne dépasse pas 10 % ; l'IPC cumulé de fin 2019 à fin 2025 dépasse très probablement 10 % (inflation
  annuelle de 2 % à 10 % sur la période), de sorte que la condition de l'ajustement est remplie, mais le texte dit
  « podrán » : l'actualisation est **facultative**. L'absence de décret relève donc d'un choix de l'Exécutif, pas d'une
  suspension légale. **IPC non relevé ici** (BCP bloqué) : à ne pas écrire dans le chapitre sans source.
**Statut.** « Aucun décret d'actualisation identifié » : V pour la liste DNIT au 2026-06-15, NV au-delà.

**Requêtes lancées (2026-12-18).** « decreto actualiza montos artículo 139 Ley 6380 IRP IPC » ; « IRP Paraguay
actualización montos 80.000.000 decreto IPC 2025 2026 Poder Ejecutivo » ; « Paraguay IRP umbral 80 millones
actualización IPC artículo 139 Ejecutivo no actualizó » ; DNIT /decretos et /irp (Wayback).
**Couverture.** DNIT jusqu'au 2026-06-15 ; presse jusqu'au 2026-08-11. Pas de lecture de la Gaceta de janvier 2020-2026
(les montants actualisés devraient y être publiés avant fin janvier de chaque exercice).
**Prochaine requête.** Gaceta Oficial de janvier 2021-2026 (recherche « 139 » + « 6380 » + « montos » ; OCR), ou
impuestospy « Decreto … actualiza montos » ; IPC BCP (Wayback) pour le seuil 10 %.

**Changement proposé pour `_irp.qmd`.**
- Ligne ~89, actuelle : « The threshold, the brackets and the income limit for dependants may be updated by the Executive on the consumer price index once the cumulative change exceeds 10 % … [@ley6380_2019, art. 139]. »
  → proposée : « The threshold (art. 62) and the brackets (art. 69), like the amounts of articles 27 and 39, may be updated by the Executive on the consumer price index, the adjustment being suspended until the cumulative change since the law exceeds 10 %; updated amounts must be published before the end of January [@ley6380_2019, art. 139]. The G 30,000,000 income limit for dependants (art. 65) is not on that list. »
- Lignes ~115 et ~128 (« no decree updating the amounts under article 139 is identified here ») : conserver, en précisant la couverture : « … in the list of the tax administration's decrees archived on 15 June 2026 ».
- Ligne ~151 (TODO) et ancre `FR-IRP-03` : peuvent être retirées en remplaçant par une fiche de reprise (Gaceta de janvier).

---

## reglamentacion-ley7633 — décret réglementaire de la Ley 7633 (art. 23) — **INDÉCIDABLE depuis ce poste (aucun décret réglementaire général trouvé) ; deux faits utiles établis**

**Résultat.**
1. **Art. 23 (V, BACN fiche 12960)** : « Artículo 23. Reglamentación. El Poder Ejecutivo tendrá a su cargo la
   reglamentación de la presente ley. » **Art. 24** : « La entrada en vigencia de la presente ley se hará efectiva desde
   la promulgación y publicación … en la Gaceta Oficial. » (le chapitre cite déjà ces articles).
2. **Pas de décret de règlement trouvé.** MEF, page « Reforma de la Caja Fiscal » (V, ouverte) : présente la loi, les
   présentations, les FAQ ; aucun décret réglementaire. MEF, page DGJP « Decretos » (V) : ne liste que Decreto 4.041
   du 9-09-2020 (régime des magistrats), Decreto 2.982/2004 et Decreto 1.579/2004 (règlement de la Ley 2345) —
   **aucun décret de 2026** ; page à jour au 2026-12-18 (compteur de visites 2026). Presse (ABC 5-04-2026, NV) :
   application « automatique » de l'essentiel (19 %, aporte del Estado, âge minimum) dès l'entrée en vigueur.
3. **Décret voisin, hors sujet direct** : **Decreto N° 5919 du 27-04-2026** (Peña) « por el cual se reglamenta el
   artículo 84 de la Ley N° 7445/2025 “De la Función Pública y del Servicio Civil” » : incorpore les agents contractuels
   au Sistema de Jubilaciones y Pensiones del Sector Público (Caja Fiscal), effectif au second semestre 2026. Source :
   ABC 29-04-2026 (NV pour le texte du décret, lu seulement via la presse). Il élargit l'assiette des affiliés mais ne
   règlemente pas la Ley 7633.
4. **Projet de modification de l'art. 14 de la Ley 7633** (magistrats, jubilación ordinaria transitoria) : dictamen
   favorable de la commission du budget de la Chambre des députés le 7-04-2026 (La Nación 7-04-2026 ; diputados.gov.py
   noticias/1733 ; ABC 10-04-2026, V pour ABC). **Sanction non établie** (ABC 22-09-2026 parle de « ajustes
   recientes » sans préciser : NV).

**Sur « date d'application des taux » (TODO du chapitre).** ABC 5-04-2026 (V, page ouverte) : « el incremento del aporte
para sectores deficitarios que pasarán de aportar 16 % a 19 % **desde este mes** [abril] » ; ABC 26-05-2026 (V) : les
enseignants « denuncian tener descuentos salariales de más de G. 500.000, **desde abril** ». Presse, pas un texte
officiel : **NV pour le droit**, mais bon indice d'une application en paie dès avril 2026. La circulaire DGJP / résolution
MEF qui l'aurait fixé n'est pas trouvée.

**Sur « liste officielle des secteurs déficitaires 2026 ».** Non trouvée. Indices de presse (NV) : sectors en déficit =
magistère, magistrats, enseignants universitaires, forces armées, forces de police (ABC 5-04-2026 ; marketdata.com.py ;
Última Hora) ; seul le programme civil est excédentaire (MEF janvier 2026, déjà cité). Le Senado.gov.py (11-03-2026, NV)
dit « 19 % para sectores deficitarios, 16 % para superavitarios ».

**Requêtes lancées (2026-12-18).** « Ley 7633 Caja Fiscal reglamenta decreto 2026 » ; « decreto reglamenta Ley N° 7633
reforma Caja Fiscal Poder Ejecutivo » ; « Decreto reglamenta Ley 7633/2026 Caja Fiscal Peña firma decreto
reglamentario » ; « Caja Fiscal decreto reglamentario ley 7633 MEF Dirección General de Jubilaciones reglamentación » ;
« sectores deficitarios Caja Fiscal 2026 lista 19% aporte » ; fetch MEF « Reforma de la Caja Fiscal », MEF DGJP
« Decretos », BACN 12960, ABC 5-04, 10-04, 29-04-2026.
**Couverture.** MEF/DGJP au 2026-12-18 ; moteur web jusqu'à décembre 2026 ; Gaceta non parcourue (aucune recherche
plein texte après le 18-03-2026) ; SILpy injoignable.
**Prochaine requête (si poste autre).** Gaceta Oficial, recherche « reglamenta la Ley N° 7633 » (tipo Decreto, 2026) ;
`reperes-py-gaceta trouver --tipo decreto` n'indexe que 2019 : étendre le catalogue ; MEF/DGJP « Resoluciones » (non
ouvert).

**Changement proposé pour `site/en/retraites/_caja_fiscal.qmd`.**
- Ligne ~69, actuelle : « The month from which the new rates were applied in payroll is not established by the texts identified here. »
  → proposée : « The law itself fixes no later date; the press reported that the 19 % rate was deducted from April 2026 (@abc_caja_fiscal_2026-04-05; teachers' unions complained of deductions "since April"), but no text of the administration setting that month has been found. »
- Ligne ~73 (ancre) : mettre à jour la fiche (« no regulatory decree for Ley 7633 listed by the MEF's pensions directorate as of 18 Dec 2026 »), ne pas la retirer.
- Ligne ~45 : « The official list of deficit sectors for 2026 is not identified here » → inchangée ; on peut ajouter « the press names the teaching staff, magistrates, university teachers, armed forces and police (@abc_…) ».
- Ligne ~85 (TODO exposé des motifs) : inchangé (SILpy).

---

## csj-inconstitucionalidad-ley7633 — issue de l'action devant la CSJ — **INDÉCIDABLE depuis ce poste (dernier état documenté : action déposée le 26-05-2026)**

**Résultat.** Aucun arrêt (Acuerdo y Sentencia), rejet in limine, mesure conservatoire ni admission trouvé.
Faits établis par la presse (V pour ABC 26-05-2026 ; NV pour les autres, snippets) :
- Action déposée **le 26-05-2026** devant la Cour suprême par les syndicats d'enseignants (OTEP-Auténtica ; Gabriel
  Espínola, secrétaire général) avec le patronage de la Defensoría del Pueblo (Rafael Ávila) ; demande de **mesure
  conservatoire** (suspension des effets de la loi, « podría frenar el reajuste del 19 % ») (ABC 26-05-2026, V ; La
  Tribuna 27-05-2026, NV ; Última Hora, RCC, El Nacional, NV).
- Griefs (ABC, V) : hausse de l'aporte à 19 %, âge minimum (53 ans, 25 ans d'aporte) ; norme « regresiva » ; (Radio Fe y
  Alegría, NV : violation de conventions internationales).
- Aucun article postérieur à juin 2026 sur le sort de l'action. ABC 22-09-2026 (V) rapporte que le déficit
  janvier-août 2026 est de G 1,67 billion (~US$ 280 M) sans mentionner de suspension de la loi : indice négatif
  seulement (la presse aurait en principe signalé une cautelar), non une preuve.

**Requêtes lancées (2026-12-18).** « Corte Suprema inconstitucionalidad Ley 7633 Caja Fiscal docentes sentencia » ;
« acción inconstitucionalidad Caja Fiscal Corte Suprema rechaza docentes 2026 » ; « Corte Suprema Caja Fiscal medida
cautelar suspender ley 7633 docentes » ; « Corte resuelve inconstitucionalidad reforma Caja Fiscal gremios docentes
Defensoría del Pueblo resultado » ; « csj.gov.py Caja Fiscal Ley 7633 acción de inconstitucionalidad Sala
Constitucional » ; « Defensoría del Pueblo acción inconstitucionalidad Caja Fiscal novedades Corte » ; « Caja Fiscal
reforma Corte Suprema "inconstitucional" diciembre 2026 » ; « docentes Caja Fiscal Corte inconstitucionalidad … septiembre ».
Résultats parasites (Argentine, Costa Rica, Colombie, Mexique) écartés. csj.gov.py/jurisprudencia **non ouvert** (pas
retesté ; injoignable selon la fiche) ; pj.gov.py/notas non parcouru.
**Couverture.** Moteur web jusqu'au ~2026-12-18 ; aucun article sur la décision ; CSJ non lu.
**Déclaration.** « Indécidable depuis ce poste » : 8 requêtes sans résultat sur l'issue. Un silence de la presse ne
prouve pas qu'il n'y a pas eu de décision.
**Prochaine requête.** Wayback de `https://www.pj.gov.py/notas` et `https://www.csj.gov.py/jurisprudencia/` ; recherche
par le nom de la cause : « Acción de inconstitucionalidad "Defensoría del Pueblo … c/ Ley N° 7633/2026" » ; plein texte
Acuerdo y Sentencia 2026 sur digestolegislativo.gov.py/archivos ; numéro d'expediente non connu.

**Changement proposé.** Si le chapitre mentionne l'action (dans la section « Caja Fiscal », non relevé par la
recherche dans les lignes lues), ajouter : « An action of unconstitutionality against the law, with a request for an
injunction, was filed with the Supreme Court on 26 May 2026 by teachers' unions with the Defensoría del Pueblo
[@abc_accion_inconstitucionalidad_2026-05-26]; no decision has been found as of 18 December 2026. » Sinon, ne rien
ajouter (l'info n'est pas dans le chapitre en/ lu : grep « inconstitucional » dans `_caja_fiscal.qmd` donne néant).

---

## Références candidates

Liste CSL-JSON à verser (clés proposées ; vérifier l'absence de doublon dans `references.json` : `decreto3667_2020` existe déjà).

```json
[
  {"id":"decreto4661_2020","type":"legislation","title":"Decreto N° 4661/2020 por el cual se reglamenta la retención del Impuesto a la Renta Personal sobre los premios en dinero provenientes de los juegos de azar establecida en la Ley N° 6380/2019, y se modifican los artículos 16 y 50 del anexo al Decreto N° 3184/2019","authority":"Poder Ejecutivo","number":"4661","issued":{"date-parts":[[2020,12,31]]},"URL":"https://impuestospy.com/impuestos/decreto-n-4-661-2020/","note":"Texte lu sur impuestospy.com (relais, V-secondaire) ; intitulé confirmé sur dnit.gov.py/…/decretos (Wayback 2026-06-15) ; Gaceta non identifiée","language":"es"},
  {"id":"decreto7047_2022","type":"legislation","title":"Decreto N° 7047/2022 por el cual se modifican los artículos 9°, 31, 40 y 54 del Anexo al Decreto N° 3184/2019","authority":"Poder Ejecutivo","number":"7047","issued":{"date-parts":[[2022,5,10]]},"URL":"https://impuestospy.com/impuestos/decreto-n-7-047-2022","note":"Texte lu sur impuestospy.com (relais) ; Expediente M.H. SIME 37.068/2022 ; Dictamen AT 210/2022 ; Gaceta non identifiée","language":"es"},
  {"id":"decreto3667_2020","type":"legislation","title":"Decreto N° 3667/2020 por el cual se posterga la entrada en vigencia de la retención del IRP al momento del pago de los premios en dinero de juegos establecidos en la Ley N° 1016/1997 …","authority":"Poder Ejecutivo","number":"3667","issued":{"date-parts":[[2020,6,5]]},"URL":"https://impuestospy.com/impuestos/decreto-n-3-667-2020/","note":"Clé déjà utilisée dans le chapitre ; date 5-06-2020 relevée sur le texte (impuestospy)","language":"es"},
  {"id":"decreto5919_2026","type":"legislation","title":"Decreto N° 5919/2026 por el cual se reglamenta el artículo 84 de la Ley N° 7445/2025 De la Función Pública y del Servicio Civil","authority":"Poder Ejecutivo","number":"5919","issued":{"date-parts":[[2026,4,27]]},"URL":"https://www.abc.com.py/politica/2026/04/29/reglamentan-incorporacion-de-funcionarios-contratados-a-la-caja-fiscal/","note":"NV : connu par la presse (ABC 29-04-2026) ; texte à ouvrir dans la Gaceta","language":"es"},
  {"id":"abc-caja-fiscal-aportes-2026-04-05","type":"article-newspaper","title":"Caja Fiscal: nuevo porcentaje de aportes y otros parámetros que rigen desde este mes","container-title":"ABC Color","issued":{"date-parts":[[2026,4,5]]},"URL":"https://www.abc.com.py/economia/2026/04/05/caja-fiscal-nuevo-porcentaje-de-aportes-y-otros-parametros-que-rigen-desde-este-mes/","note":"Presse ; indice, pas source de droit","language":"es"},
  {"id":"abc-inconstitucionalidad-caja-fiscal-2026-05-26","type":"article-newspaper","title":"Jubilación docente: plantean acción de inconstitucionalidad contra reforma de caja fiscal","container-title":"ABC Color","author":[{"literal":"Rene Ramos"}],"issued":{"date-parts":[[2026,5,26]]},"URL":"https://www.abc.com.py/nacionales/2026/05/26/jubilacion-docente-plantean-accion-de-inconstitucionalidad-contra-reforma-de-caja-fiscal/","language":"es"},
  {"id":"dnit-decretos-wayback-2026-06-15","type":"webpage","title":"Decretos — Portal Institucional, Dirección Nacional de Ingresos Tributarios (capture Wayback du 15-06-2026)","container-title":"DNIT","issued":{"date-parts":[[2026,6,15]]},"URL":"https://web.archive.org/web/20260615013043/https://www.dnit.gov.py/en/web/portal-institucional/decretos","note":"Liste des décrets fiscaux ; sert à dénombrer les décrets modificatifs ; source officielle via archive","language":"es"}
]
```

Déjà présentes (non reproposées) : `ley6380_2019`, `decreto3184_2019`, `decreto3667_2020`, `ley7633_2026`, `ley2345_2003`,
`rg69_2020`. À ouvrir avant de proposer : fiche BACN de la **Ley 7067/2023** (clé `ley7067_2023`).

## Notions à glossaire

- *Agente de retención* ; *premios en dinero (juegos de azar)* ; *pago único y definitivo* (déjà au glossaire).
- *Actualización de montos por IPC* (Ley 6380, art. 139) ; *variación acumulada* ; *Índice de Precios al Consumo (IPC)*.
- *Acción de inconstitucionalidad* ; *medida cautelar* ; *Sala Constitucional* de la CSJ.
- *Jubilación ordinaria transitoria* (Ley 7633, art. 14, magistrats).

## Reports et lacunes

Pour le backlog (`docs/notes/backlog.md` : à y reporter par l'agent qui édite) :

1. **FR-IRP-01 — fermer la fiche** (tranchée), retirer l'ancre et le TODO ; verser les clés `decreto4661_2020`,
   `decreto7047_2022` ; ouvrir la **Gaceta** pour ces deux décrets (n° de Gaceta, date de publication) — NV.
2. **Vérifier la citation de l'Anexo** dans `_irp.qmd` : arts. 9, 54, 31, 40 de l'Anexo cités par le chapitre doivent
   renvoyer au texte modifié en 2022 ; art. 16 et 50 modifiés en 2020 (le chapitre ne cite pas l'art. 16/50 dans les
   lignes lues). Contrôler le texte consolidé (impuestospy.com/impuestos/decreto-n-3-184-2019 ne montre pas toujours la
   version modifiée).
3. **FR-IRP-03 — corriger le périmètre de l'art. 139** (arts. 27, 39, 62, 69 ; pas l'art. 65, G 30 M). Reprise : Gaceta
   de janvier 2021-2026, IPC cumulé (BCP, Wayback) pour documenter le seuil de 10 %.
4. **FR-IRP-02 — rester ouverte** : essayer digestolegislativo.gov.py, fiche BACN de la Ley 7067/2023, SILpy via
   Wayback ; garder la phrase « No law amending arts. 47-70 is identified here ».
5. **reglamentacion-ley7633 — rester ouverte** : Gaceta 2026 plein texte (décret réglementaire, DGJP) ; résolutions MEF
   (`mef.gov.py/…/direccion-general-de-jubilaciones-pensiones/resoluciones`, non ouvert) ; liste officielle des
   secteurs déficitaires ; sanction éventuelle de la modification de l'art. 14 (dictamen du 7-04-2026).
6. **csj-inconstitucionalidad-ley7633 — rester ouverte** ; couverture : presse jusqu'au 26-05-2026 pour le dépôt,
   ABC 22-09-2026 pour l'absence de mention de suspension ; CSJ non lue.
7. **Technique à ajouter au guide de recherche (`recherches.md`, section Techniques)** : Wayback `web/2026/` sur
   `dnit.gov.py/en/web/portal-institucional/{decretos,irp,leyes}` renvoie la liste complète des textes (HTTP 200, pas de
   429 le 2026-12-18) ; `digestolegislativo.gov.py/detalles&id=<n>` (décrets 7047/2022 = id 12019, 3184/2019 = id 11054)
   et `abitapp.com/legal/decreto/<n>-<année>-…`, `lexparaguaya.com/docs/decreto-n-<n>` sont d'autres relais à tester ;
   MEF DGJP « Decretos » est une liste courte et à jour.
8. **Piste de contexte (Caja Fiscal)** : MEF, « Reforma de la Caja Fiscal », « Informe de Evaluación Actuarial »
   (PDF non téléchargé) ; PDF de la loi sur mef.gov.py (`/sites/default/files/2026-03/LEY%207633.pdf`) : utile pour
   recouper la Gaceta N° 67.
9. **Non lu mais cité** : Decreto 3457/2020 (facilités de paiement IRP), Decreto 5193/2021 (veto), Ley 7067/2023,
   Decreto 5919/2026 (via presse seulement).
10. **PDF à archiver** (règle du catalogue) : aucun PDF téléchargé dans cette passe (HTML seulement) ; copies HTML dans
    `/tmp/lb/` (volatiles). À faire : récupérer `corpus/` + `sources/*-provenance.csv` pour les deux décrets et la page DNIT.
