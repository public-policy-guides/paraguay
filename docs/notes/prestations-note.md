# Note documentaire — Prestations sociales non contributives et pauvreté monétaire

Volume *prestations sociales* (`site/en/prestations_sociales`) et chiffres de pauvreté (cadre / marché du travail). Passe du 2026-12-18 (budget 45 min). Statuts : **V** = texte ouvert et lu ; **V-off** = page officielle lue en ligne (pas un texte de loi) ; **NV** = extrait de recherche, presse ou texte non ouvert. Aucun fichier du dépôt modifié hors cette note. Fichiers de travail dans `/tmp/prest/` (volatil, non versionné). Point de départ MICROPAR (document de projet, **non citable**) : chaque écart est signalé « Écart MICROPAR ».

Accès : BACN et Gaceta OK ; MDS OK (`mds.gov.py`, `adultosmayores.mds.gov.py`) ; CEPAL OK ; **INE : `ine.gov.py` injoignable (timeout) — le PDF officiel a été lu via la copie Wayback** (`web.archive.org/web/2026/https://www.ine.gov.py/Publicaciones/Biblioteca/documento/308/…`), identique à l'URL officielle citée par la recherche ; MEF non interrogé (voir lacunes).

## 0. Résultats clés

1. **Pension universelle (Ley 7322/2024)** : texte lu en entier. La loi dit « pensión mensual **no menor al 25 %** du salaire minimum légal en vigueur, réajusté automatiquement » (art. 3). **Ni la loi ni le Decreto 3139/2024 ne contiennent la règle « SML de juillet de l'année précédente »** (écart MICROPAR). Elle n'est attestée que par la pratique : Paraguay TV (chaîne publique, 27-07-2026) écrit « 25 % du salaire minimum en vigueur **jusqu'au 30 juin**, soit G. 724 762 ». À présenter comme pratique administrative, pas comme norme.
2. **Exclusions (art. 12)** : rémunération publique/privée *y compris* retraite, pension, cotisant à la sécurité sociale ; contribuables à l'impôt sur le revenu « sous toutes ses modalités » ; plus de 30 têtes de bétail. Conforme à MICROPAR.
3. **L'âge de 65 ans n'est pas un « âge d'éligibilité de fait »** : la loi garantit le droit à 65 ans mais l'incorporation est **graduelle, du plus âgé au plus jeune, selon la disponibilité budgétaire** (art. 6) ; minimum légal d'**au moins 30 000 nouveaux bénéficiaires par an** (art. 9). Exceptions à l'ordre par âge : handicap sévère (60 ans, certifié SENADIS) et communautés indigènes (55 ans) (art. 3 et 6).
4. **Tekoporã Mbarete — montants vérifiés sur la page officielle MDS** (V-off, consultée le 2026-12-18) : bono alimentario 112 500 ; par participant 50 000 (enfants 0-18 ans jusqu'à 4, 1 femme enceinte, 1 adulte âgé, 1 handicap léger) ; handicap sévère 187 500 (**jusqu'à 2 personnes**) ; familles indigènes 281 250 (montant unique). Écarts MICROPAR : handicap sévère « un par famille » → MDS « jusqu'à 2 personnes » ; handicap léger (50 000) absent de MICROPAR ; « tope 500 000 » non trouvé sur la page MDS (provient d'un article de presse du 28-10-2026).
5. **Pauvreté INE 2025 : 16,0 % ; extrême 2,4 %** (V, publication INE, tableau n° 2, p. 15) ; **2024 : 19,6 % (série révisée) ; extrême 3,7 %** (V, graphiques n° 16-17). Les valeurs 2022-2025 sont une **nouvelle série (pondérations révision 2025 du Censo 2022, almuerzo escolar revalorisé)** : ne pas la mélanger avec les publications antérieures (20,1 % pour 2024).
6. **Le contrefactuel « sans Tekoporã, Hambre Cero, PAM : 19,9 % / 4,8 % » (MICROPAR) n'a pas été retrouvé dans la publication INE lue** (NV) ; MICROPAR dit l'avoir recalculé sur les microdonnées. Ne pas l'attribuer à l'INE sans le communiqué ou la présentation correspondants.
7. Le « Ley 4962/2013 = pension d'invalidité » du rapport de projet est faux selon MICROPAR §18 ; **non vérifié de mon côté** (voir Lacunes) ; la Ley 7453/2025 est introuvable dans le catalogue Gaceta (cohérent avec un veto, NV).

## 1. Pension universelle pour adultes âgés (PAM)

### 1.1 Lignée des textes

| Étape | Texte | Contenu | Statut |
|---|---|---|---|
| 2009 | **Ley 3728/2009** « que establece el derecho a la pensión alimentaria para las personas adultas mayores en situación de pobreza » | Pension mensuelle « no inférieure au quart du salaire minimum » pour les personnes âgées pauvres (extrait vLex). Date de promulgation non établie ; absente du catalogue Gaceta (`aucun ley n°3728/2009`). Texte : MEF `mef.gov.py/sites/default/files/2024-10/2da-ley-nro-3728-2009-de-pension-de-adultos-mayores.pdf`, non ouvert. | NV |
| 2014-2015 | Leyes 5371/2014 (art. 3), 5483/2015 (art. 8) | Modifications de la Ley 3728 (listées à l'art. 19 de la Ley 7322) | V (existence) ; contenu NV |
| 2020 | **Ley 6381/2020** (Gaceta n° 10, 15-01-2020 ; sanction 02-01-2020 selon le catalogue) | « Modifie et amplifie » la Ley 3728 ; art. 3 : inscription automatique à 65 ans (extrait BACN) | V (catalogue) / NV (texte) |
| 2021 | Ley 6795/2021 | Conditions de suspension/exclusion | V (existence, art. 19) |
| 2024-01-15 | **Ley 7232/2024** (Gaceta n° 11, 16-01-2024) | Transfère le programme de la Dirección de Pensiones No Contributivas du MEF au MDS | V (catalogue + intitulé) |
| 2024-05-13 | Decreto 1675/2024 (Gaceta n° 92) | Règlement de la Ley 7232 ; **abrogé** par le Decreto 3139 (art. 16) | V (catalogue + art. 16 du 3139) |
| **2024-10-28** | **Ley 7322/2024** (Gaceta n° 215, 28-10-2024 ; promulgation et publication 28-10-2024 selon BACN) | Pension universelle ; abroge Leyes 3728, 5483, 5371, 6381, 6795, 7232 (art. 19) ; les reliquats du Fondo de Pensión Alimentaria passent au nouveau Fonds (art. 17) | **V** |
| 2024-12-23 | **Decreto 3139/2024** (Gaceta n° 265, 26-12-2024) | Règlement ; abroge le Decreto 1675/2024 | V (copie MDS `adultosmayores.mds.gov.py/normativas/decreto.pdf`, OCR ; Gaceta n° 265 : fascicule de 146 p., page du décret non repérée, scan sans couche texte) |

Procédure législative de la Ley 7322 (V, formule de sanction BACN) : approuvée par Diputados le 07-08-2024, sanctionnée par le Sénat le 14-08-2024 ; **objection partielle de l'Exécutif** (Decreto 2519 du 12-09-2024) acceptée ; la partie non objetée est sanctionnée à nouveau (Résolutions Sénat n° 816 du 25-09-2024, Diputados n° 2351 du 15-10-2024). *Quelle partie a été objetée : non établie* (Decreto 2519/2024 non ouvert).

### 1.2 Paramètres en vigueur (Ley 7322/2024, texte BACN, V)

| Paramètre | Valeur | Article |
|---|---|---|
| Autorité | Ministerio de Desarrollo Social (MDS) | art. 2 |
| Âge général | « mayor de sesenta y cinco años » (le décret 3139 art. 2 dit « mayor de 65 ») | art. 3 ; Decreto 3139 art. 2 |
| Nationalité/résidence | Paraguayen naturel ou naturalisé avec ≥ 5 ans de résidence ; étranger avec ≥ 30 ans de résidence permanente | art. 3 |
| Handicap sévère | à partir de 60 ans, constaté et certifié par la SENADIS | art. 3 |
| Communautés indigènes | « universelle » à partir de 55 ans (décret 3139 art. 2 c : communauté enregistrée à l'INDI) | art. 3 |
| Montant | « no menor al 25 % del salario mínimo legal vigente », réajusté automatiquement selon sa variation | art. 3 |
| Nature | non remboursable, incessible, insaisissable, soumise à la réglementation | art. 4 |
| Incorporation | automatique sur liste de bénéficiaires potentiels après vérification MDS sous 60 jours ; le décret précise que cela n'entraîne **pas** paiement automatique | art. 5 ; Decreto 3139 art. 6 |
| Gradualité | selon la disponibilité budgétaire, du plus âgé vers le plus jeune ; exceptions handicap et indigènes ; vérification trimestrielle | art. 6 |
| Fonds | Fondo de Pensión Universal ; financement « ingresos genuinos de la DNIT » ; objet de dépense dédié ; non réductible | art. 7-8 |
| Plancher d'incorporation | ≥ 30 000 nouveaux bénéficiaires par an | art. 9 |
| Exclusions | rémunération publique/privée (salaire, retraite, pension, cotisant de la sécurité sociale) ; contribuable à l'impôt sur le revenu (toutes modalités) ; > 30 têtes de bétail | art. 12 (Decreto 3139 art. 3) |
| Suspension/exclusion | seulement pour les causes de l'art. 12 ou décès ; sanction pénale (jusqu'à 3 ans) du fonctionnaire fautif ; réintégration avec rétroactif | art. 13-15 |
| Autres avantages (65 ans) | demi-tarif transports publics ; accès préférentiel culture, loisirs | art. 16 |

Terminologie officielle : « personas adultas mayores », « pensión universal », « destinatarios » (décret), « asignación mensual ».

### 1.3 Montants et bénéficiaires (chiffres)

| Chiffre | Valeur | Source / statut |
|---|---|---|
| Montant 2026 | **G. 724 762 par mois** | Paraguay TV (média public), 27-07-2026 : « 25 % du salaire minimum en vigueur jusqu'au 30 juin » ; La Nación 05-01-2026 et 28-02-2026 ; ABC 23-04-2026. **V-secondaire** : pas de résolution MDS fixant le montant trouvée. Cohérence arithmétique : 724 762 = 25 % × 2 899 048 (SML en vigueur de juillet 2025) — le SML en cause n'a **pas** été revérifié sur texte (voir Lacunes). |
| Montants 2024, 2025 (670 093 ; 699 577) | MICROPAR seul | **NV** |
| Montant 2027 (≈ 761 000) | MICROPAR seul ; presse 760 000 / 764 000 | **NV**, à confirmer en janvier 2027 |
| Bénéficiaires | 356 203 (février 2026, La Nación 28-02-2026) ; 4 432 nouveaux en juillet 2026 dont 352 indigènes, 109 handicapés, 34 étrangers, 436 réincorporations (Paraguay TV 27-07-2026, V-secondaire d'un média public) ; **378 204** en octobre 2026 (« total atteindra », selon le ministre T. Rojas ; La Nación 22-10-2026, RDN, El Nacional) | **NV/V-secondaire** : cohorte 68 ans (nés en 1958) ; chiffres administratifs MDS, source primaire (listados `listadoam.mds.gov.py`) non consultée |
| Ligne de crédit 2026 | « ≈ 408 M USD », 2027 « ≈ 564 M USD » | MICROPAR seul : **NV** |

Écart MICROPAR : le document donne « 350 000 » bénéficiaires dans le Progress Report ; les chiffres de presse du MDS vont de 356 203 (fév.) à 378 204 (oct. 2026). Fixer la date de l'instantané avant de publier.

## 2. Tekoporã Mbarete (transferts monétaires conditionnés)

### 2.1 Textes

| Texte | Contenu | Statut |
|---|---|---|
| **Ley 4087/2011** « De regulación de transferencias monetarias condicionadas » (Gaceta n° 97, 23-05-2011 ; promulgation 20-05-2011, publication 23-05-2011) | Cadre légal des TMC (arts. 1-7+) ; art. 1 : subsides directs en argent aux pauvres et extrêmement pauvres ; art. 4 : conditions (scolarité, vaccination des enfants < 15 ans, contrôle prénatal, examens annuels, acte d'engagement) ; art. 6 : transferts destinés à l'alimentation et à l'habillement ; art. 7 : registre des bénéficiaires | **V** (texte BACN, art. 1-7 lus ; reste non lu) |
| Decreto 1928/2009 | Programme Tekoporã ; cité par CEPAL et MICROPAR | NV (non ouvert) |
| **Ley 6137/2018** (Gaceta n° 153, 14-08-2018 ; promulgation 10-08-2018) | Élève la SAS au rang de ministère → MDS | V (catalogue Gaceta, intitulé) |
| Res. MDS n° 433/2024 | Abroge la Res. 563/2016 ; approuve le **Manual Operativo** Tekoporã (PDF, 14 p., scan) | V (intitulé de fichier sur `biblioteca.mds.gov.py/…/2177/`) ; contenu NON lu (OCR trop lent) |
| 2023 | Relance « Tekoporã Mbarete », hausse de 25 % des montants (annonce de l'Exécutif, août 2023 ; paiements à partir de septembre 2023) | NV (presse officielle IP : `ip.gov.py/ip/2023/08/30/…`, extrait) ; pas de décret trouvé |

La page officielle MDS (`mds.gov.py/index.php/programas/tekopora`) liste en « normativa » : Ley 5189/2014, Ley 5282/2014 et **Ley 7089/2023** (objets non ouverts ; à lire, voir Lacunes). Elle indique un paiement **bimestriel** (« forma bimensual »). Écart MICROPAR : le tableau du document est mensuel ; CEPAL dit « bimestriel ».

Remarque CEPAL : `dds.cepal.org/bpsnc/programa?id=27` cite « Ley N° 4.078/11 » (coquille pour 4087) ; montants 2020 : bono 90 000, participant ≥ 40 000, handicap sévère ≥ 150 000, indigènes 225 000 ; limite de permanence 6 ans (extensible à 10) ; 4 participants/foyer. V-off (consulté 2026-12-18).

### 2.2 Montants (page MDS, V-off, 2026-12-18) comparés à CEPAL 2020

| Composante | CEPAL 2020 | MDS (actuel) | Rapport |
|---|---|---|---|
| Bono alimentario (par famille) | 90 000 | **112 500** | ×1,25 |
| Enfant/adolescent 0-18 (≤ 4), femme enceinte (≤ 1), adulte âgé (≤ 1), handicap léger (≤ 1) | 40 000 | **50 000** | ×1,25 |
| Handicap sévère (≤ 2) | 150 000 | **187 500** | ×1,25 |
| Famille indigène (montant unique) | 225 000 | **281 250** | ×1,25 |

Plafond : 112 500 + 4×50 000 + 50 000 + 50 000 + 50 000 + 2×187 500 = 887 500 sur le papier ; MICROPAR et la viceministre citent un « tope 500 000 » ; l'ancien plafond de 430 000 → 537 500 (Hoy 06-01-2026 écrit « 537 000 ») est celui annoncé en 2023. **Non vérifié sur texte** : le Manual Operativo ou la résolution de 2023 sont à lire. Aucun ajustement en 2026 (viceministre R. Ramírez, Hoy, 06-01-2026, NV-presse).

### 2.3 Couverture

| Chiffre | Source | Statut |
|---|---|---|
| ≈ 197 000 familles, > 567 000 personnes (mars 2025) | Agencia IP, 25-03-2025, « selon données officielles du MDS » | V-secondaire (média public) |
| > 191 000 familles (clôture 2025) | La Nación 26-12-2025 | NV |
| 196 000-198 000 familles ; budget Gs 553 891 M (oct. 2026) | ABC 28-10-2026 (viceministre M. E. Jiménez) ; budget : MICROPAR | NV |
| Ingreso Tekoporã déclaré par les ménages bénéficiaires : G. 226 000/mois en moyenne ; part de 1,9 % du revenu du quintile le plus pauvre | INE, EPHC 2025, cuadros 4-5 (p. 20-21), V | **V** : pas de confusion avec les montants administratifs |

Écart MICROPAR : « 197 000 familles » vaut mars 2025 ; octobre 2026 : 196-198 000 (stable).

## 3. Pauvreté monétaire INE (EPHC annuelle 2025)

Source : INE, *Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025*, PDF 35 p. (`ine.gov.py/Publicaciones/Biblioteca/documento/308/Pobreza%20Monetaria_%20EPHC_2025_INE.pdf`), communiqué du 27-03-2026 (`ine.gov.py/noticias/2806/…`, extrait de recherche) ; lu via Wayback, consulté le 2026-12-18. **Famille : étude statistique officielle (enquête de ménages) — pas budgétaire, pas comptabilité nationale** (règle 10).

| Indicateur | 2022 | 2023 | 2024 (révisé) | 2025 | Page |
|---|---|---|---|---|---|
| Pauvreté totale, % population | 24,5 | 21,6 | 19,6 | **16,0** | p. 15-17 (cuadro 2, graphique 16) |
| dont urbain / rural 2025 | | | 16,9 / 26,3 | 13,6 / 22,1 | idem |
| Pauvreté extrême | 5,4 | n.l. | 3,7 | **2,4** (urbain 1,2 ; rural 5,5) | p. 15, 17 (graphique 17) |
| Personnes pauvres 2025 | | | | 985 126 sur 6 156 095 ; extrêmes 146 938 | cuadro 2 |

n.l. = non lu. **Méthode** : ligne de pauvreté (canasta básica de consumo) ; extrême = canasta de aliments. Population de référence **hors Boquerón et Alto Paraguay, hors communautés indigènes, hors collectifs et hors employés domestiques sans retrait** (note du graphique 16) → **la population couverte (6,16 M) est inférieure à la population totale**. Lignes (Gs/personne/mois, cuadro 1, p. 6) : 2025 extrême urbain 412 618, rural 376 816 ; totale urbain 933 108, rural 681 839 ; 2024 : 391 894 / 357 891 ; 897 168 / 654 657 ; 2023 : 359 480 / 328 289 ; 853 778 / 618 789 ; 2022 : 338 225 / 308 878 ; 816 163 / 589 563. Toutes **V** et conformes à MICROPAR §21.8.

**Ruptures méthodologiques (page 3-5)** : (i) série annuelle 2022-2025 seulement (première publication annuelle ; avant, séries distinctes) ; (ii) pondérations réajustées aux projections de population « révision 2025 » issues du Censo 2022 (août 2025) ; (iii) le **déjeuner scolaire (Hambre Cero) est inclus dans le revenu** et revalorisé ; effet du nouveau facteur d'expansion sans Hambre Cero : −0,8 pt (2022-2023), −1,2 pt (2024), −1,7 pt (2025) (p. 9-10). Le « 20,1 % » pour 2024 de la première publication est remplacé par 19,6 % (communiqué ABC 27-03-2026 : « 19,6 % ya con el ajuste », NV presse ; revision confirmée par le graphique 16 de l'INE, V).

**Poids des transferts** (cuadro 4, p. 20) : revenu de l'État (Tekoporã) 0,2 % du revenu total des ménages, 1,9 % pour le quintile le plus pauvre ; « Adulto Mayor » 1,5 % du total, 5,6 % du quintile le plus pauvre ; déjeuner scolaire 5,2 % du quintile le plus pauvre.

## 4. Autres prestations (pistes, non vérifiées sauf mention)

| Dispositif | Ce qui est établi | Statut |
|---|---|---|
| **Hambre Cero** — Ley 7264/2024 (Gaceta n° 66, 05-04-2024) ; Decreto 1584/2024 (Gaceta n° 80, 25-04-2024, daté 24-04-2024) | Intitulé : crée le Fonds national d'alimentation scolaire (FONAE) pour la universalisation de l'alimentation scolaire, modifie et amplifie la Ley 5210/2014 | V (catalogue Gaceta) ; textes non ouverts |
| **Tarifa social ANDE** — Ley 3480/2008 (27-05-2008 ; Gaceta n° 142, 24-07-2008) | Intitulé : « amplía la tarifa social de energía eléctrica » (elle élargit un régime antérieur : ce régime fondateur reste à identifier) | V (intitulé) ; contenu NV |
| Pension handicap — Ley 7453/2025 | Absente du catalogue Gaceta (`aucun ley n°7453/2025`) ; MICROPAR : « vetada » ; aucune pension d'invalidité non contributive en vigueur | NV |
| Pensions graciables, vétérans du Chaco | Hors périmètre de cette passe | NV |

## 5. Écarts avec MICROPAR (récapitulatif)

1. « Montant = 25 % du SML de juillet de l'année précédente » : **absent de la loi et du décret** ; la loi dit « no menor al 25 % » et « réajusté automatiquement ». Pratique observée seulement.
2. Tekoporã handicap sévère : « un par famille » (MICROPAR) vs **jusqu'à 2 personnes** (MDS).
3. Tekoporã handicap léger 50 000 : absent de MICROPAR, présent chez MDS.
4. « Tope 500 000 » : non présent sur la page MDS ; viceministre (presse). Plafond théorique du barème MDS : 887 500.
5. Fréquence de paiement : MDS et CEPAL = **bimestriel**.
6. Permanence : MICROPAR « 72 cuotas mensuelles » ; CEPAL « 6 ans prorogeables jusqu'à 10 ans ». Non tranché.
7. Contrefactuel INE (19,9 % / 4,8 %) non retrouvé dans la publication.
8. Pas de pension d'invalidité : consistant avec la recherche Gaceta, mais Ley 7453 non vérifiable.

## Reports et lacunes

- **MEF** (IFP, présupuesto, cronograma de pagos) non interrogé : fiche à ouvrir `PREST-MEF-1` — objet : dépenses PAM et Tekoporã dans le PGN 2024-2026 (famille budgétaire). Requêtes à lancer : « Presupuesto MDS pensión adultos mayores 2026 », « Informe de Finanzas Públicas gasto social ».
- **Montant de la PAM** : pas de résolution MDS ni de SML en texte primaire. Piste : Decreto portant ajustement du salaire minimum (juillet 2024 : G. 2 798 309 ; juillet 2025 : G. 2 899 048 ; à vérifier dans la Gaceta, MTESS) ; fiche `PREST-PAM-MONTANT`.
- **Decreto 2519/2024** (objection partielle de la Ley 7322) : non ouvert ; dire quelle partie a été objetée. Gaceta : `reperes-py-gaceta trouver --tipo decreto --numero 2519 --anho 2024`.
- **Gaceta n° 265** : fascicule scanné ; OCR spa de la page du Decreto 3139 non fait (la copie MDS en OCR a suffi pour les articles 2-3, 9-10, 13, 15-16 ; articles 4-8, 11-12, 14 non relus).
- **Ley 3728/2009** (date de promulgation, art. 3) : texte du MEF/BACN non ouvert ; antécédent de 2009 à dater ; lignes 2014-2021 à lire.
- **Tekoporã** : Manual Operativo (Res. MDS 433/2024) en scan (OCR non terminé) pour le plafond, les cuotas, la bimestralité ; Ley 7089/2023, Leyes 5189 et 5282/2014 (objets à lire) ; Decreto 1928/2009 ; texte de la hausse de 25 % (2023) ; lecture des art. 8+ de la Ley 4087.
- **INE** : communiqué du 27-03-2026 lu seulement en extrait ; contrefactuel sans programmes (19,9 %/4,8 %) à chercher (présentation INE, anexo) ; années 2023 de la pauvreté extrême non lues ; séries antérieures à 2022 (non comparables) à sourcer séparément (EPHC trimestrielle, EPH 2019 et antérieures). `ine.gov.py` injoignable depuis ce poste (timeout, décembre 2026) : Wayback utilisé.
- **Bénéficiaires** : chiffres seulement de presse (MDS cité) ; le portail `listadoam.mds.gov.py` et la transparence MDS (`mds.gov.py/index.php/transparencia`) sont à interroger pour une série administrative homogène (famille administrative).
- **Hambre Cero, ANDE, Ley 4962/2013, Ley 7453/2025** : textes non ouverts.
- **CEPAL** : consulter l'Excel de la base `bpsnc` pour les séries de dépenses et de couverture de Tekoporã (non téléchargé).

### Fiches de recherche proposées (à verser au backlog, non écrites ici)

- `PREST-INE-CONTREF` — Contrefactuel pauvreté sans transferts (19,9/4,8) ; où : ine.gov.py (Wayback), notes de presse INE 27-03-2026 ; requêtes lancées : lecture complète du PDF 35 p. par motifs « sin Tekoporã », « 19,9 », « contrafactual » → rien ; couverture : seule la publication principale.
- `PREST-PAM-MONTANT`, `PREST-MEF-1`, `PREST-TEK-MANUAL` (voir ci-dessus).

## Références candidates

```json
[
 {"id":"py-ley-7322-2024","type":"legislation","title":"Ley N° 7322/2024 que establece la pensión universal para las personas adultas mayores y dispone beneficios de acceso e inclusión","issued":{"date-parts":[[2024,10,28]]},"URL":"https://www.bacn.gov.py/leyes-paraguayas/12625/ley-n-73222024-que-establece-la-pension-universal-para-las-personas-adultas-mayores-y-dispone-beneficios-de-acceso-e-inclusion","container-title":"Gaceta Oficial n° 215"},
 {"id":"py-decreto-3139-2024","type":"legislation","title":"Decreto N° 3139/2024 por el cual se reglamenta la Ley N° 7322/2024","issued":{"date-parts":[[2024,12,23]]},"URL":"https://www.gacetaoficial.gov.py/index/detalle_publicacion/90167","container-title":"Gaceta Oficial n° 265 (26-12-2024)"},
 {"id":"py-ley-4087-2011","type":"legislation","title":"Ley N° 4087/2011 de regulación de transferencias monetarias condicionadas","issued":{"date-parts":[[2011,5,20]]},"URL":"https://www.bacn.gov.py/leyes-paraguayas/8395/ley-n-4087-regulaci-n-de-transferencias-monetarias-condicionadas","container-title":"Gaceta Oficial n° 97 (23-05-2011)"},
 {"id":"py-ley-7232-2024","type":"legislation","title":"Ley N° 7232/2024 que transfiere el programa de pensión alimentaria para adultos mayores al Ministerio de Desarrollo Social","issued":{"date-parts":[[2024,1,15]]},"URL":"https://www.gacetaoficial.gov.py/index/detalle_publicacion/86357","container-title":"Gaceta Oficial n° 11 (16-01-2024)"},
 {"id":"py-ley-6137-2018","type":"legislation","title":"Ley N° 6137/2018 que eleva al rango de Ministerio a la Secretaría de Acción Social y pasa a denominarse Ministerio de Desarrollo Social","issued":{"date-parts":[[2018,8,10]]},"URL":"https://www.gacetaoficial.gov.py/index/detalle_publicacion/55946","container-title":"Gaceta Oficial n° 153 (14-08-2018)"},
 {"id":"py-ley-6381-2020","type":"legislation","title":"Ley N° 6381/2020 que modifica y amplía la Ley N° 3728/2009","issued":{"date-parts":[[2020,1,2]]},"URL":"https://www.gacetaoficial.gov.py/index/detalle_publicacion/61953","container-title":"Gaceta Oficial n° 10 (15-01-2020)"},
 {"id":"py-ley-7264-2024","type":"legislation","title":"Ley N° 7264/2024 que crea el Fondo Nacional de Alimentación Escolar (Hambre Cero en nuestras escuelas)","issued":{"date-parts":[[2024,4,5]]},"URL":"https://www.gacetaoficial.gov.py/index/detalle_publicacion/87420","container-title":"Gaceta Oficial n° 66"},
 {"id":"py-decreto-1584-2024","type":"legislation","title":"Decreto N° 1584/2024 por el cual se reglamenta la Ley N° 7264/2024","issued":{"date-parts":[[2024,4,24]]},"URL":"https://www.gacetaoficial.gov.py/index/detalle_publicacion/88317","container-title":"Gaceta Oficial n° 80 (25-04-2024)"},
 {"id":"py-ley-3480-2008","type":"legislation","title":"Ley N° 3480/2008 que amplía la tarifa social de energía eléctrica","issued":{"date-parts":[[2008,5,27]]},"URL":"https://www.gacetaoficial.gov.py/index/detalle_publicacion/15532","container-title":"Gaceta Oficial n° 142 (24-07-2008)"},
 {"id":"ine-pobreza-monetaria-2025","type":"report","title":"Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025 (EPHC anual 2022-2025)","author":[{"literal":"Instituto Nacional de Estadística (INE)"}],"issued":{"date-parts":[[2026,3,27]]},"URL":"https://www.ine.gov.py/Publicaciones/Biblioteca/documento/308/Pobreza%20Monetaria_%20EPHC_2025_INE.pdf","note":"Lu via Wayback le 2026-12-18 ; ine.gov.py injoignable."},
 {"id":"mds-tekopora-programa","type":"webpage","title":"Tekoporã – Programas","author":[{"literal":"Ministerio de Desarrollo Social"}],"URL":"https://www.mds.gov.py/index.php/programas/tekopora","accessed":{"date-parts":[[2026,12,18]]}},
 {"id":"mds-pension-adultos-mayores-decreto","type":"legislation","title":"Decreto N° 3139/2024 (copie MDS)","author":[{"literal":"Ministerio de Desarrollo Social"}],"URL":"https://adultosmayores.mds.gov.py/normativas/decreto.pdf","accessed":{"date-parts":[[2026,12,18]]}},
 {"id":"cepal-bpsnc-tekopora","type":"webpage","title":"Tekoporã (2005-) – Programas de transferencias condicionadas","author":[{"literal":"CEPAL"}],"container-title":"Base de datos de programas de protección social no contributiva en América Latina y el Caribe","URL":"https://dds.cepal.org/bpsnc/programa?id=27","accessed":{"date-parts":[[2026,12,18]]}},
 {"id":"mds-res-433-2024-manual-tekopora","type":"legislation","title":"Resolución MDS N° 433/2024 que abroga la Res. 563/2016 y aprueba el Manual Operativo del Programa Tekoporã","author":[{"literal":"Ministerio de Desarrollo Social"}],"issued":{"date-parts":[[2024]]},"URL":"https://biblioteca.mds.gov.py/bitstream/handle/123456789/2177/433-24-SE-ABROGA-LA-RES.-N%c2%b0-563-2016-Y-SE-APRUEBA-EL-MANUAL-OPERATIVO-DEL-PROGRAMA-TEKOPORA.pdf"}
]
```

Aucune de ces clés n'a été comparée à `references.json` dans cette passe : à dédoublonner par `socle-bibliographie` (clés de lois à aligner sur le motif existant).

## Notions à glossaire

- *Pensión universal para las personas adultas mayores* / universal pension for older persons (Ley 7322/2024 art. 3).
- *Pensión alimentaria* (appellation d'avant 2024, Ley 3728/2009).
- *Transferencias monetarias condicionadas (TMC)* ; *corresponsabilidades* (Ley 4087/2011 art. 4-6) ; *Bono alimentario*, *Bono familiar*, *Índice de Calidad de Vida (ICV)* (MDS).
- *Pobreza monetaria total / extrema* ; *canasta básica de consumo / de alimentos* ; *línea de pobreza* (INE).
- *Incorporación gradual*, *destinatarios*, *planilla de pagos* (Decreto 3139).
- *Hambre Cero* / *Fondo Nacional de Alimentación Escolar (FONAE)* (Ley 7264/2024).
