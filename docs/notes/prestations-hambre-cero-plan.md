# Plan — « School meals: Hambre Cero » (prestations_sociales/_hambre_cero.qmd)

Architecte, 26-12-2026. Plan structuré : `docs/notes/prestations-hambre-cero-plan.yml` (contrôle
`ppg-scaffold --plan … --dispositif <maquette> --sortie /tmp/…` passé sans avertissement : 11 sections,
7 blocs engendrés). Matière : `recherches-lot-x.md` (1a-1c), `recherches-lot-y.md` (points 1-2).
Aucun fait ajouté ; aucun `.qmd`, manifeste, glossaire ni `references.json` touché.

## 1. Type de chapitre, frontière, domicile

- **Type** : chapitre de dispositif (prestation en nature), volume `prestations_sociales`, à côté
  de Tekoporã et de la pension universelle. Une seule rupture lue → tableau « loi fondatrice et
  principales étapes » (r. 15), pas de tableau des ruptures à quatre colonnes.
- **Cœur** (ce sans quoi le dispositif n'existe pas) : le FONAE et sa ressource (Ley 7264 arts. 1-2),
  la gouvernance (CONAE, MDS órgano rector, arts. 3-4, 9), le programme et son public (Decreto 1584
  arts. 3-5), la répartition (art. 16), la ration et son prix plafond (Res. CONAE 053/2024,
  001/2025).
- **Secondaire** : la part municipale de 20 % de la Nota Reversal N° 4 (art. 13). Elle n'aménage pas
  l'alimentation scolaire, mais elle naît du même article de financement et remplace le FONACIDE :
  section brève ici (domicile provisoire), faute de chapitre de finances locales.
- **FONACIDE (Ley 4758/2012)** : n'est **pas** une section. C'est l'**antécédent** de la ressource,
  traité dans « Origins », avec ses abrogations au registre.
- **Pauvreté INE** (valorisation du repas, effet des trois programmes) : domicile = `cadre/_pauvrete.qmd`.
  Ici, une phrase de renvoi et rien d'autre (r. 17).

## 2. Sections (ordre r. 16)

| # | Section (type) | Établit | Premier plan | Replié |
|---|---|---|---|---|
| 1 | Overview (en_bref) | fonds affecté, public, rations, 2025 : 977 262 élèves | tableau « loi fondatrice et étapes » (`reformes`) | — |
| 2 | Origins 2014-2024 (mise_en_place) | Ley 5210/2014 et FONACIDE, antécédents ; ce que reprend la loi de 2024 | prose | — |
| 3 | Who is served… (calcul) | public, jours, ration (VCT), prix plafonds, art. 16 | **tbl-hc-topes** (`tableau_valeurs`, 17 départements + desayuno) | « Recipients, school days, rations and ceiling prices… 2024-2025 » |
| 4 | The 2024 law and its first steps (reformes) | ce que la loi cherche, avant → après, naissances groupées | prose | « Hambre Cero and the FONAE: texts date by date… 2014-2025 » (ancres #r-) |
| 5 | On 1 January 2026 (etat_du_droit) | droit en vigueur ; couverture 2025 | état du droit | — |
| 6 | The other 20 % (secondaire) | art. 13 : municipalités, ≥ 70 % éducatif | prose | « Municipal share of the Itaipú resources… 2012-2024 » |
| 7 | Appropriations, pupils and rations (rendement) | budgétaire puis administratif | tableau des dotations (après travail de données) | — |

Pas de section « longue période » propre : la série MEF des trois programmes (% PIB 2006-2025) est
déjà à l'introduction du volume. On y renvoie.

## 3. Grande réforme et étapes

**Ley 7264/2024** (promulguée et publiée le 05-04-2024, Gaceta n° 66 ; en vigueur à la publication,
art. 11). Rupture : nouveau dispositif (FONAE, art. 1), nouveau financeur (80 % de la Nota Reversal N° 4,
art. 2 b), nouvel organe (CONAE, art. 3). Objet dans ses mots : intitulé « para la Universalización
Equitativa de la Alimentación Escolar ». Contexte : non réuni. Avant : Ley 5210/2014 (non relue) et
FONACIDE. Après : un fonds affecté, avec un MDS órgano rector. Naissances groupées : FONAE, CONAE, part
municipale (art. 13).

## 4. Classement des textes

| Texte | Classement | Lu ? |
|---|---|---|
| Ley 3923/2009 (Nota Reversal N° 4) | contexte de la ressource | cité par la Ley 7264, non relu |
| Ley 4758/2012 FONACIDE | antécédent de la ressource ; abrogé (arts. 1-8) | **intitulé seul** |
| Ley 5210/2014 | antécédent du dispositif ; réécrit (art. 5, 9), arts. 4 et 8 abrogés | **intitulé seul** (contenu d'origine) |
| Ley 5404/2015 | abrogée par l'art. 14 | **intitulé inconnu** |
| Ley 6628/2020 | modifiée par la Ley 7264 | **intitulé seul** |
| Decretos 2366/2014, 1820/2019 | abrogés (Decreto 1584 art. 35) | **numéro seul** |
| **Ley 7264/2024** | **rupture** (`hc-2024-ley`) ; art. 13 = rupture du secondaire (`hc-2024-municipios`) | lue |
| Decreto 1584/2024 | **étape** de `hc-2024-ley` (crée le programme, art. 3 ; public art. 4) | lu (art. 22 à relire) |
| Res. CONAE 053/2024 | **étape** (ration, prix plafonds) | lue (pp. 5-6 à relire) |
| Res. CONAE 054/2024 | ligne signalée | intitulé seul |
| Res. CONAE 001/2025 | **ajustement** (marge d'adjudication ≤ 5 %) | lue (OCR) |
| Res. CONAE 022/2025 | hors registre : chiffre budgétaire (section 7) | lue |
| Res. MDS 289/2025 ; Decretos 3899, 4365, 5601, 6414 | hors chapitre jusqu'à lecture | intitulé / numéro seul |
| Ley 7408/2024 (PGN 2025), Ley 7609 (PGN 2026, art. 271) | budgétaire (section 7) | 7609 lue, sans chiffre |

**Désaccord possible** : le Decreto 1584 art. 4 peut se lire comme une **rupture de public** (loi :
« escasos recursos », focalisation ; décret : « estudiantes matriculados »). Je retiens **étape** : c'est
un décret d'application, et l'intitulé de la loi annonce déjà l'« universalización ». La revue tranche.
Dans les deux cas, le plan cite les deux formulations.

## 5. Dispositif `dispositifs/hambre-cero.yml` : **oui**

Modèle `tekopora.yml`, `langue_origine: en`, régimes `general` et `municipios`. Étapes : antécédent
Ley 5210/2014 (`a_reconstituer`, sans paramètre) ; `hc-2024-ley` (rupture, 2024-04-05, `ce_que_cherche`
= intitulé) ; `hc-2024-municipios` (rupture, régime municipios, art. 13) ; `hc-2024-decreto` (étape,
date du décret 24-04-2024, publié le 25-04 : date d'effet non lue) ; `hc-2024-conae053` (étape,
2024-10-23) ; `hc-2025-conae001` (ajustement, 2025-01-29, **sans** nouvelle valeur de plafond) ;
lignes signalées 054/2024, MDS 289/2025. Paramètres : `hc_tope_<département>` (17) et
`hc_tope_desayuno`, valeurs datées du 2024-10-23 (lot Y, anexo 1), **sans `chemin`** vers le modèle (§ 10). Maquette de contrôle :
`/tmp/hc/hambre-cero.yml` (volatile, champs `nature` factices, à ne pas recopier tels quels).

## 6. Figures et tableaux

| Bloc | Série / paramètres | Nature → vue | État |
|---|---|---|---|
| tbl-hc-topes (prix plafonds par département) | paramètres du dispositif | montant individuel, à une date → monnaie courante (un seul point, pas de déflation) | faisable dès le dispositif créé |
| Dotations FONAE (PGN 2026 loi ; projet 2027) | `py-mef-fonae-asignacion` à verser | agrégat → % dépense de l'État (série à verser) et % PIB (`py.bcp_cna_b1g`) ; jamais constant | après travail de données |
| Élèves / rations | `py-mds-hc-matricula`, `-raciones` | effectif → % de la matrícula MEC | à documenter (matrícula) ; deux points : prose seule |

Aucune figure de série n'est possible aujourd'hui (une ou deux années). Aucun montant par élève.

## 7. Manifestes et introduction (à faire par qui les tient)

`structure-en.yml` et `structure-es.yml`, volume `prestations_sociales` :
`chapitres:` ajouter `- _hambre_cero.qmd` après `_tekopora.qmd` ; `policies: [pension_universal,
tekopora, hambre-cero]` ; `founding:` ajouter `hambre-cero: hc-2024-ley`. Puis, dans
`site/en/prestations_sociales/index.qmd` l. 49 (et le pendant `es`), retirer « School meals (Hambre
Cero); » du TODO architecte (garder la mention de l'ANDE). Ajouter une puce `@sec-hambre-cero` à « How
this volume is organised ». Revoir aussi l. 27 : « the two benefits of this volume and the school-meal
programme » devient « the three programmes ».

## 8. Clés bibliographiques

Existantes : `ley7264_2024`, `decreto1584_2024`, `conae_res_053_2024`, `mef_ifp_2025`, `mef_ifp_2026`,
`ine_pobreza_monetaria_2025`, `ine_noticia_pobreza_2025`. **À créer** (CSL du lot Y) :
`conae_res_001_2025`, `conae_res_022_2025`, `mds_hambre_cero_informaciones_2025`. Glossaire (lot Y,
proposé) : precio tope, ración, VCT, CONAE.

## 9. Questions et risques

- Questions au documentaliste : voir les `todo` du YAML. Les plus urgentes : la contradiction entre
  l'intitulé de la Ley 7264 (« modifica arts. 3, 5 y 6 de la Ley 4758 ») et son art. 14 (abroge les
  arts. 1-8) ; la couverture de la media (décret contre fiche MDS « hasta el noveno grado ») ; la
  formule de la Res. 053 pp. 5-6.
- Risques : (i) le repli du registre pourrait cacher la rupture du public (décret). Parade : la prose
  du calcul cite les deux textes. (ii) Le prix plafond pourrait être lu comme un coût. Parade : note
  de lecture. (iii) Le projet 2027 pourrait être mêlé à la loi 2026. Parade : le marquer « proyecto ».
  (iv) La section municipale peut sembler hors sujet. Si la revue la juge telle, la réduire à une
  ligne des naissances groupées.

## 10. Raccord au modèle openfisca-paraguay (Q125 a)

Constat, lu dans `~/projets/openfisca-paraguay` (main b49461e, version 0.6.1). Le paquet n'est pas
installé dans `.venv` : les instantanés se capturent avec `--with-editable ../../openfisca-paraguay`.

- **Variable** `hambre_cero_valor_mensual` (`variables/beneficios/hambre_cero.py`, entité Persona,
  période MONTH) = `valor_diario × 20` si `5 ≤ edad ≤ 18`, sinon 0. Le commentaire du code dit
  « Assumption: 20 school days ». Aucune autre variable ne l'emploie, et aucun test ne la couvre.
- **Paramètre** `beneficios_sociales.escolar.hambre_cero.valor_diario` : 0 dès le 2022-01-01
  (référence : Ley 7264/2024) ; **18 000 G dès le 2025-01-01**. Cette valeur vient d'une déclaration
  d'un vice-ministre du MDS dans la presse (Última Hora, 02-11-2026). Sa documentation la dit « no
  normativo », « provisional (decisión del autor, 26-12-2026) », et ajoute « Queda por leer el
  Decreto 1584/2024 ».
- **Place du raccord** : le guide documente la loi. Aucun texte officiel ne porte ce montant
  (lot Y, 2d). Il n'entre donc nulle part dans le chapitre :
  - pas de `chemin` dans `dispositifs/hambre-cero.yml` ;
  - pas d'entrée dans `data/instantanes_demandes.yml` ni `data/instantanes.yml` ;
  - pas d'encadré.
  C'est la règle de Tekoporã : `tekopora.yml` n'a aucun `chemin`, et ses montants du modèle ne sont
  pas dans l'instantané. Les 18 paramètres de prix plafond se saisissent d'après la Res. CONAE
  053/2024, sans `chemin`, car le modèle n'en a pas. Si l'on veut que `ppg-contribute` les signale
  `absent_du_modele`, il faut les ajouter à `data/arbre-modele.yml` (décision du modéliste). Le
  rédacteur ne nomme pas le modèle (règle 1, `ppg-check-model`).
- **Écarts entre le droit et le modèle** (à verser au backlog, rubrique « Corrections du modèle », et
  au corps d'une PR du modéliste) :

  | Élément | Droit (texte lu) | Modèle | Nature de l'écart |
  |---|---|---|---|
  | Montant | aucun montant par élève. Prix plafonds par ration : almuerzo/cena 12 236 à 18 924 G selon le département, desayuno/merienda 2 300 G (Res. 053/2024, anexo 1) ; marge d'adjudication ≤ 5 % (Res. 001/2025) | 18 000 G par jour et par élève | valeur sans texte officiel (presse) |
  | Population | élèves inscrits en initial, EEB et media, public et privé subventionné (Decreto 1584, art. 4). La loi vise les élèves « de escasos recursos ». En 2025, le MDS dit servir l'initial jusqu'à la 9e année | âge de 5 à 18 ans | proxy d'âge au lieu de l'inscription ; l'initial avant 5 ans est exclu |
  | Jours | tous les jours de l'année scolaire (art. 5). Le MDS compte 180 jours | 20 jours chaque mois, soit 240 jours par an, vacances comprises | surestimation annuelle de l'ordre d'un tiers, à confirmer par le modéliste |
  | Date | loi en vigueur au 05-04-2024 (art. 11) ; décret du 24-04-2024 ; Res. 053 du 23-10-2024 | 0 jusqu'au 31-12-2024, 18 000 G dès le 01-01-2025 | 2024 nul. La documentation du modèle invoque un pilote d'août 2024, sans texte |
  | Référence | Ley 7264/2024 | citée pour la valeur du 2022-01-01 | référence datée avant le texte |
  | Lignée | Ley 5210/2014 (PAEP) antérieure | non modélisée, ce que la documentation du modèle assume | sans effet sur le chapitre |

  La valorisation du repas par l'INE (chapitre pauvreté) est une autre convention. Ne la rapprocher
  ni du modèle ni des prix plafonds.
- **Recommandation** : laisser le modèle tel quel jusqu'à un texte qui fixe un montant. Mettre à
  jour sa documentation : le Decreto 1584 est lu (aucun montant), et la Res. 053 fixe des plafonds par
  ration. Corriger les jours (calendrier scolaire) et la population (inscription, si l'enquête le
  permet) dans une PR distincte.
