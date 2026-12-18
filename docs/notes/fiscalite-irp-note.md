# Note documentaire — Personal income tax (IRP) / Impuesto a la Renta Personal

Volume *fiscalité*. Passe du 2026-12-18 (budget 40 min). Statuts : **V** = texte ouvert et lu ; **NV** = non vérifié (extrait de recherche, texte non ouvert, ou source secondaire). Aucun fichier du dépôt modifié hors cette note. Textes téléchargés dans `/tmp/irp/` (non versionné, volatile) : le PDF officiel de la Ley 6380 sur bacn/MEF est un scan sans couche texte ; le texte lu est la version HTML de la bacn.

## 0. Résultats clés (corrections au rapport et au modèle)

1. **« Ley 6535/2022 » est une erreur du rapport.** La Ley 6535 est la loi « qui modifie l'article 103 du Código Penal (Ley 1160/1997) », promulguée le 12-05-2020, publiée le 20-05-2020 (V, bacn). Aucun rapport avec l'IRP ni une « réforme fiscale 2022 ».
2. **R.G. 69/2020 : exacte** — Resolución General N° 69 de la SET (Viceministro de Tributación), Asunción, 5-11-2020, « por la cual se reglamentan las disposiciones relativas à l'IRP et se approuvent les formulaires de déclaration » (V pour l'en-tête et l'art. 1 via Baselegal ; articles suivants non lus).
3. **Decreto 3184/2019 : exact** — Asunción, 30-12-2019, règlemente le Título III (IRP) de la Ley 6380 (V).
4. **Entrée en vigueur de l'IRP nouveau régime : 1er janvier 2020** (Decreto 2787/2019 art. 1 n°4, V) ; pas de report COVID de l'IRP trouvé. Le seul report lu est celui de l'art. 4 du Decreto 3184 (retenue sur gains de jeux), repoussé du 30-06-2020 au 1-1-2021 par le Decreto 3667/2020 art. 1 (V, annotation dans le texte consolidé d'impuestospy ; décret lui-même non ouvert).
5. Le modèle OpenFisca date bien les paramètres du 2020-01-01 et le barème/MNA/taux 8 % sont conformes (art. 62, 69, 60). Écarts réels : voir §8.

## 1. Texte fondateur — Ley 6380/2019

| Fait | Source / article | Statut |
|---|---|---|
| Ley N° 6.380 « De modernización y simplificación del sistema tributario nacional » ; approuvée par Diputados le 10-07-2019, par le Sénat le 12-09-2019 ; promulgation **25-09-2019**, publication 25-09-2019 (selon la fiche bacn) | bacn.gov.py/leyes-paraguayas/9332/… (fiche + texte, formule de sanction) | V |
| Message de l'Exécutif n° 188, Ministerio de Hacienda, 9-05-2019 (projet) | silpy.congreso.gov.py/web/ley/142653 (extrait de recherche) | NV |
| Entrée en vigueur : art. 154 délègue à l'Exécutif, « dans les 90 jours de la promulgation » | Ley 6380 art. 154 | V |
| IRP (Libro I, Título III, Capítulos I-III) en vigueur **le 1-1-2020** ; IDU et INR idem ; IRE échelonné (1-1, 1-5, 1-7-2020) ; art. 24 (anticipos IRE) 1-1-2023 ; art. 70 (documents POS) suspendu jusqu'à règlementation SIFEN | Decreto 2787/2019 (Asunción 31-10-2019), art. 1 n°4, art. 2, art. 3 ; publié Gaceta Oficial N° 214 du 4-11-2019 (mention dans le texte consolidé impuestospy) | V (texte) / NV (Gaceta elle-même non ouverte) |
| Décret réglementaire IRP : Decreto 3184 (30-12-2019), Gaceta Oficial N° 253, p. 379 ; entré en vigueur 1-1-2020 (art. 6) ; Anexo de 64 articles | impuestospy.com/impuestos/decreto-n-3-184-2019 (V) ; csj.gov.py/cache/lederes/G-253-30122019-D-3184.pdf (référence de la Gaceta vue en résultat de recherche, PDF non ouvert) | V / NV |

### Articles de la Ley 6380 pour l'IRP (Título III, arts. 47-70 ; tout lu)
- Art. 47 hecho generador : impôt annuel sur les rentes des personnes physiques ; deux catégories : (1) rentes et gains du capital, hors rentes soumises à l'IDU ; (2) rentes de services personnels, indépendants et salariés.
- Art. 48 source paraguayenne ; art. 49 contribuyentes (résidents ; successions indivises ; parents/tuteurs ; Paraguayens diplomates/consuls/délégations/personnel à l'étranger) ; art. 50 successions ; art. 51 sociétés conjugales (chaque conjoint 100 % de ses revenus) ; art. 52 exercice = année civile, critère du « perçu » pour les revenus, du « réellement réalisé » pour les dépenses ; art. 53 liquidation séparée par catégorie, sans imputation croisée ; art. 54 retenues et perceptions (l'administration peut désigner des agents) ; art. 55 revenus en nature ; art. 56 exonérations.
- **IRP-RGC** : arts. 57 (définition et 11 types de revenus), 58 (imputation), 59 (revenu net), 60 (taux 8 %), 61 (retenue/perception en paiement unique et définitif).
- **IRP-RSP** : arts. 62 (définition, seuil), 63 (revenu brut), 64 (revenu net, déductions), 65 (personnes à charge), 66 (acquisition de logement), 67 (autres biens), 68 (dépenses non déductibles), 69 (barème), 70 (documentation simplifiée).
- Dispositions finales liées : art. 131 (définition du service « en relation de dépendance » : le contractant a l'obligation légale de cotiser à un régime de retraite/sécurité sociale) ; art. 139 (les montants en guaraníes des arts. 27, 39, **62 et 69** peuvent être actualisés par l'Exécutif sur l'IPC dès que la variation cumulée dépasse 10 % ; montants actualisés publiés avant fin janvier) ; art. 153 (abrogations) ; art. 154 (vigueur).

## 2. Antécédents (lignée)

| Étape | Texte | Contenu | Statut |
|---|---|---|---|
| Avant 1992 | Ley 125/1991 « Nuevo Régimen Tributario » (adoptée 9-1-1992 selon la R.G. 69) | Pas d'impôt personnel sur le salaire (IRACIS, IMAGRO sur les entreprises). | NV pour le détail (Ley 125 non ouverte ; la mention de l'abrogation, elle, est V) |
| 2004 | **Ley 2421/2004** (« 5 de julio de 2004 », d'après la bibliothèque SET), Cap. III « De la creación del Impuesto a la Renta del Servicio de Carácter Personal » | Création de l'IRP « servicio de carácter personal ». Texte original non lu. Un article scientifique parle de « postergación de quatre décennies » entre création et mise en vigueur. | NV |
| 2010 | Ley 4064/2010 modifie ce chapitre | Abrogée par Ley 4673/2012 art. 4. | V (abrogation) ; contenu NV |
| 2012 | **Ley 4673/2012** (promulgation et publication 23-07-2012 ; sanction : Diputados 3-5-2012, Sénat 5-7-2012) | Réécrit le Cap. III de la Ley 2421 (nouveaux arts. 10-19) et l'art. 38. Détail ci-dessous. | V (texte bacn lu) |
| 2012 | Decreto 9371/2012 (30-07-2012) | Règlement de l'IRP « servicio personal » | NV (date vue en extrait de recherche ; décret non ouvert) |
| 1-8-2012 | Entrée en vigueur du « IRP 2012 » | Selon article universitaire (SciELO, Rev. Cient. Inst. Inv. Cs. Soc. UNA, 2018) | NV (secondaire ; décret de mise en vigueur non retrouvé) |
| 2016 | Decreto 6560/2016 modifie plusieurs articles du Decreto 9371 | Cité par l'article précité ; La Nación 23-12-2016 | NV |
| 2020 | **Ley 6380/2019 art. 153** | Abroge les Libros I, III, IV de la Ley 125/1991, les Capítulos III et IV de la Ley 2421/2004, les arts. 1 et 2 de la Ley 4673/2012 (l'art. 1 contient tout le chapitre IRP), la Ley 4193/2010 (pensions vétérans guerre du Chaco ; honneurs) | V |
| 1-1-2020 | Decreto 3184/2019 art. 3 | Les contribuables de l'ancien IRP deviennent automatiquement contribuables du nouvel IRP ; ceux qui ne percevaient que des dividendes (désormais IDU) résilient l'obligation IRP | V |

### Régime Ley 4673/2012 (nouveaux arts. 10-19 de la Ley 2421) — tout lu
- Art. 10 : revenus de source paraguayenne de services personnels ; **50 % des dividendes** d'entités IRACIS/IMAGRO ; gains en capital (vente occasionnelle d'immeubles, cession de droits, titres, parts) ; intérêts, commissions ; autres revenus s'ils dépassent 30 salaires mensuels minimums. Contribuables : personnes physiques, sociétés simples.
- Art. 13 : déduction des cotisations IPS/caisses ; dons ; dépenses liées à l'activité ; dépenses personnelles et familiales (alimentation, éducation, santé, vêtement, logement, loisirs ; loisirs seulement au Paraguay) ; ≤15 % du brut en épargne long terme pour non-cotisants ; revenu net présumé sur plus-values = le moindre de 30 % de la vente ou prix de vente moins prix d'achat.
- Art. 15 : exonérations (pensions vétérans du Chaco, diplomates, indemnités, **retraites et pensions si cotisations obligatoires versées**, intérêts bancaires, différences de change). Art. 15.2 : **« rango no incidido »** — 10 SMM mensuels (= 120 SMM annuels) la première année, diminuant d'un SMM par an jusqu'à 3 SMM mensuels (36 annuels) ; indexation IPC en cas de libéralisation des salaires.
- Art. 16.3 : taux **10 %** si revenus > 10 SMM mensuels, **8 %** sinon.
- Art. 17 : non-domiciliés 20 % sur 50 % du revenu. Art. 38 (Ley 2421) : vigueur fixée par l'Exécutif dans les 90 jours.
- Seuils annuels en guaraníes 2012-2017 (SET, via SciELO, NV) : 198 987 840 (2012) → 117 870 420 (2017, 60 SMM).

Continuités/ruptures 2012 → 2020 : (i) seuil indexé sur le salaire minimum et décroissant → seuil fixe 80 M Gs ; (ii) taux 8/10 % en fonction du seuil → barème marginal 8/9/10 % sur 50 M/150 M Gs ; (iii) 50 % des dividendes dans l'IRP → dividendes sortis vers l'IDU (art. 40-43) ; (iv) même logique de dépenses personnelles déductibles, désormais listées (art. 64) ; (v) retenue des retraites : exonération 2012 conditionnée à cotisation ; 2019 exonère retraites/pensions « graciables ou non contributives » (art. 56.8) et le décret 3184 art. 10 définit les caisses.

## 3. IRP-RSP (services personnels)

- **Champ** (art. 62) : rentes de source paraguayenne du travail personnel, professionnel ou non, salarié ou non ; six catégories (indépendants ; salaires, bonus, viáticos sans justificatif ; équipages ; administrateurs et conseils ; régimes de retraite incitative des fonctionnaires ; toute autre rémunération). V.
- **Seuil « monto no alcanzado » (MNA)** : devient assujettie la personne dont le total des revenus bruts de cette catégorie, comptés depuis le 1er janvier, dépasse **G. 80 000 000** (art. 62). 1re année : impôt sur le total des revenus bruts perçus moins les dépenses déductibles **réalisées à partir du lendemain** du franchissement ; années suivantes : année civile entière. En deçà de 80 M sur l'exercice : obligations formelles mais pas de paiement (art. 69 dernier alinéa). Décret 3184 Anexo art. 60 : inscription RUC dans les 30 jours ouvrables ; art. 62 : cessation de l'obligation de déclarer après deux exercices consécutifs sous le seuil. V. Le seuil de 80 M date de la loi 6380 (vigueur 1-1-2020) ; aucune valeur transitoire dans la loi 6380 ; antérieurement, seuil = 120→36 SMM (§2). Actualisation possible (art. 139), **aucun décret d'actualisation trouvé** (lacune).
- **Revenu brut** (art. 63) : exclut les prestations de l'employeur directement à des prestataires médicaux et les **cotisations du travailleur** au régime de retraite/sécurité sociale. Anexo art. 53 : assurance médicale payée par l'employeur exclue ; art. 54 : bons d'achat, cartes alimentaires, frais de scolarité payés par l'employeur = revenu imposable ; art. 52 : viático non justifié imposé. V.
- **Revenu net et déductions** (art. 64) : dépenses liées à l'activité (documentées, réelles, à prix de marché) ; dépenses personnelles et des personnes à charge faites dans le pays : alimentation, vêtement, loyer et entretien du logement, mobilier/électroménager, loisirs (au Paraguay) ; **santé et éducation** dans le pays et à l'étranger ; achat d'un **véhicule tous les 3 ans** ; acquisition de logement (construction, rénovation) ; **cotisation patronale** à la sécurité sociale (et cotisations des indépendants à un système privé approuvé par loi) ; cotisations, dîmes, dons à l'État, municipalités, associations, pompiers, entités culturelles/sportives/sociales/religieuses, **dans la limite fixée par l'Exécutif** (= **5 % du revenu brut imposable** selon Decreto 3184 Anexo art. 57). Condition : financées par revenus imposés IRP de l'exercice, prêts bancaires, ou reliquat des 5 derniers exercices. Pas de report des résultats négatifs sauf logement. V.
- Art. 65 personnes à charge (conjoint non contribuable IRE/IDU/IRP ; enfants/frères mineurs ; enfants majeurs étudiants, ascendants, beaux-parents dont le revenu ≤ **G. 30 000 000** par an ; personnes à obligation alimentaire ; handicapés). Art. 66 : un logement tous les 5 ans, mensualités + intérêts ou 100 % au comptant ; pertes compensables à 20 % des revenus nets sur 5 ans. Art. 67 : jets, yachts, bijoux, œuvres d'art, véhicules/immeubles hors plafond : déductibles seulement à la vente. Art. 68 : non déductibles (IRP lui-même, sanctions, dépenses sur revenus exonérés, libéralités, dépenses d'entreprise unipersonnelle, TVA crédit). V.
- Anexo art. 56 (éducation/santé à l'étranger : moyens de paiement) ; art. 59 (prêts : intérêts déductibles, capital non, sauf prêts antérieurs) ; art. 58 (véhicule/logement déduits puis vendus : règles du capital). V.
- **Barème** (art. 69, taux marginal sur la tranche de revenu net) : jusqu'à G 50 000 000 : **8 %** ; de 50 000 001 à 150 000 000 : **9 %** ; à partir de 150 000 001 : **10 %**. V. Conforme au modèle.
- **Exonérations** (art. 56) : intérêts de la dette publique (Hacienda, municipalités) ; plus-values d'expropriation ; ventes de biens meubles ≤ G 20 000 000 par an cumulés ; différence de change ; **aguinaldo** (13e mois du Code du travail, n°5) ; indemnités de licenciement au minimum légal (n°6 ; Decreto 3184 art. 9 : l'excédent, les retraits volontaires, avantages des conventions collectives imposables) ; rémunérations de diplomates étrangers (réciprocité) ; **jubilaciones et pensiones graciables ou non contributives** (n°8 ; Anexo art. 10 définit les caisses) ; produits boursiers régulés (n°9-11) ; **intérêts bancaires et coopératives d'épargne** (n°12) ; prix de loterie < G 500 000 ; bourses à l'étranger. V. Attention : la lettre de l'art. 56.8 vise les pensions « graciables ou non contributives » ; le sort des **retraites contributives (IPS)** n'est pas dit dans la loi : le Decreto 3184 art. 10 « définit » jubilación et pensión sans le préciser ; le rapport les classe « exonérées » → à vérifier dans R.G. 69 (non lue).
- **Période fiscale** : année civile (art. 52). Déclaration et paiement le 3e mois suivant la clôture (Anexo art. 61), forme et dates par la SET (R.G. 38/2020 ; NV). V pour l'Anexo.
- **Retenue à la source** : la loi n'organise pas de retenue générale sur salaires ; art. 54 autorise l'administration à désigner des agents ; Decreto 3184 art. 63-64 : régime spécial des diplomates/militaires à l'étranger (base présumée 10 % du brut × 10 %, retenue paiement unique et définitif). Impôt liquidé par déclaration annuelle. Pour confirmer l'absence de retenue salariale : lire la R.G. 69 et les R.G. de désignation d'agents (NV).

## 4. IRP-RGC (rentes et gains du capital)

- **Champ** (art. 57) : dividendes **hors IDU** (concrètement : sociétés simples, coopératives, mutuelles — Decreto 3184 Anexo art. 2) ; intérêts et rendements de capitaux ; revenus des structures juridiques transparentes ; redevances ; plus-values de cession de droits/parts/actions ; plus-values de cession ou **location** d'immeubles ; plus-values de biens meubles ; prix de loterie ; incorporation gratuite au patrimoine ; rachat d'actions au-dessus du capital apporté ; tout accroissement patrimonial non justifié. V.
- **Taux : 8 %** (art. 60). V.
- **Bases présumées** (art. 59) : ventes d'immeubles, meubles, actions, parts, cessions de droits = **le moindre** de (a) 30 % du prix de vente, ou (b) prix de vente − prix d'achat − frais (b exige des justificatifs ; pour biens enregistrables, l'acte inscrit suffit) ; **loyers** : au choix, 50 % du loyer ou loyer moins impôt foncier, entretien, gestion, administration documentés ; redevances, intérêts, dividendes non IDU : montant intégral ; rachat : rachat moins coût. V. Les 30 % et 50 % du rapport sont confirmés.
- **Seuil 20 M Gs** : exonération des ventes de meubles dont le total annuel ≤ G 20 000 000 (art. 56 n°3) — *exonération*, pas un délai de liquidation comme le laisse entendre le rapport (« within thirty business days… »). Le délai de 30 jours ouvrables est probablement celui du Decreto 3184 Anexo art. 44 (non lu : NV).
- **Paiement unique et définitif** (art. 61) : loteries (retenue sur 100 % du prix), perception à la cession d'immeubles (Anexo arts. 47-48), redevances. Autres rentes : déclaration annuelle (Anexo art. 41, 3e mois après clôture). V.
- **Articulation avec l'IDU** (Ley 6380 arts. 40-46) : IDU = 8 % si bénéficiaire résident, 15 % si non résident (art. 43) ; pour une personne physique résidente, l'impôt est **paiement unique et définitif** (art. 41) ; l'IRP-RGC (8 %, art. 60) ne couvre que les distributions échappant à l'IDU (art. 57 n°1, 10). Exclus de l'IDU : coopératives (Ley 438/1994), mutuelles (Ley 3472/2008), maquilas (Ley 1064/1997) (art. 40). V.
- **Exonérations** (art. 56) : voir §3 (intérêts bancaires, titres boursiers, meubles ≤ 20 M, etc.).

## 5. Modifications après 2019

| Texte | Objet | Statut |
|---|---|---|
| Decreto 3667/2020 art. 1 | Reporte au 1-1-2021 la retenue sur prix de jeux (art. 4 du Decreto 3184) | V (annotation consolidée) / décret NV |
| R.G. 35, 36, 38, 42/2020 | Lotissements ; excédents de coopératives ; délais de déclaration ; notaires | NV (cités dans les visas de la R.G. 69) |
| **R.G. 69/2020** (5-11-2020) | Règlement IRP, formulaires. Renvoyée par le Decreto 3184 pour : arts. 3 (RGC loyers), 4, 11-12, 14, 18, 20, 26-29, 31-32, 35, 37, 40 | V pour intitulé, visas ; contenu NV |
| Decreto « modifiant les arts. 9, 31, 40 et 54 de l'Anexo du Decreto 3184/2019 » ; autre « modifiant arts. 16 et 50 » ; autre sur retenue des prix de jeux | Cités sur la page IRP/Decretos du DNIT (numéros et dates non relevés ; page non accessible depuis ce poste) | NV |
| Ley 6535/2020 | **Code pénal art. 103 ; sans lien fiscal** | V |
| Projet silpy (« exonère le paiement d'intérêts pour fractionnement de l'IRP », dictamen 3-8-2021) | Exonération d'intérêts de fractionnement | NV (loi n°, sort final non vérifiés) |

Aucune loi 2023-2025 modifiant les arts. 47-70 de la Ley 6380 n'a été trouvée (recherches web faites, silence ne prouve rien). **Le DNIT (dnit.gov.py) était inaccessible depuis cet environnement** (timeouts) : la table des décrets du DNIT et la cartilla IRP au 30-07-2024 sont à relire.

## 6. Recettes de l'IRP

- **Ancien IRP** (SET via article SciELO, source secondaire reprenant des données de la SET, NV) : 2012 : 507 M Gs, 2 536 contribuables ; 2013 : 13 375 M ; 2014 : 83 921 M ; 2015 : 125 837 M ; 2016 : 140 554 M ; 2017 : 198 070 M Gs (60 191 contribuables). Source : *Rev. Cient. Instituto de Investigaciones en Ciencias Sociales (UNA)*, « Recaudación del Impuesto a la Renta Personal. Periodo 2012-2017 », https://scielo.iics.una.py/scielo.php?script=sci_arttext&pid=S2076-054X2018004600062 (V pour la lecture, mais donnée secondaire ; le texte note aussi « 2014 » pour 2015 dans la phrase, coquille). À remplacer par les rapports de la SET.
- **Nouvel IRP** : seul chiffre vu : presse ABC Color 16-03-2025, « G. 175 843 millions » recueillis et 137 697 déclarations à cette date (campagne en cours, cumul partiel) — **NV, extrait de recherche**. Aucun chiffre primaire (DNIT, MEF, BCP) lu ; le tableau de parts « IRP 9-13 % » du rapport est **non citable**. Pistes : DNIT « Informe de recaudación » (nota técnica `dnit.gov.py/documents/d/global/nota-tecnica_informe-de-recaudacion_v2-pdf`), MEF « Informe de Finanzas Públicas », SET « Informe anual de gestión ».

## 7. Familles de chiffres (règle 10 du chapitre)
Recettes SET/DNIT : famille **budgétaire/administrative (caisse, par impôt)**. Les parts de PIB ou de recettes totales du rapport : à classer après lecture de leur source (non précisée).

## 8. Écarts rapport / modèle OpenFisca vs textes (corrections potentielles)

| # | Élément | Rapport / modèle | Texte | Action |
|---|---|---|---|---|
| 1 | « Ley 6535/2022 » | Rapport : « Tax Reform » | Ley 6535 = Code pénal art. 103, 12-05-2020 | Supprimer de la bibliographie du chapitre |
| 2 | Références du paramètre `mna.yaml` | `href` bacn …/9580/… ; pas d'article | Fiche bacn correcte : …/9332/… ; MNA = art. 62 et art. 69 al. final ; barème = art. 69 (le `bareme.yaml` cite déjà « Art. 69 ») | Corriger l'URL, ajouter art. 62/69 et Decreto 2787/2019 pour la date |
| 3 | Date 2020-01-01 | Conforme | Decreto 2787/2019 art. 1 n°4 | Ajouter la source |
| 4 | Barème | 0/50/150 M, 8/9/10 % | Art. 69 : conforme (tranche 2 à partir de 50 000 001, 3 à partir de 150 000 001) | Aucun |
| 5 | MNA | 80 M brut annuel ; si revenu brut > MNA : base = revenu brut − dépenses | Art. 62 : 1re année, dépenses déductibles seulement après franchissement ; ensuite année entière. Cessation après 2 exercices sous le seuil. Indexation possible (art. 139) | Documenter la simplification |
| 6 | `irp_servicios_gastos_deducibles` = IPS employé + autres | Art. 63 : les cotisations du travailleur sont **exclues du revenu brut** (pas des dépenses) ; art. 64 n°5 : c'est la cotisation **patronale** (et celle des indépendants à un système privé) qui est déductible. Dons plafonnés à 5 % du brut (Decreto art. 57). Véhicule 1 / 3 ans, logement 1 / 5 ans | Revoir la formule : revenu brut net de cotisations travailleur ; déductions plafonnées |
| 7 | `irp_capital_*` | Dividendes + loyers + intérêts, 8 % du total | Intérêts bancaires et coopératives **exonérés** (art. 56.12) ; dividendes des sociétés IDU **hors IRP** (IDU 8 %/15 %, paiement définitif) ; **loyers : base 50 %** (ou net réel) ; plus-values : le moindre de 30 % ou gain réel ; ventes de meubles ≤ 20 M exonérées | Réécrire la base RGC |
| 8 | Rapport : seuil 20 M « liquidation » | « Settlement within 30 business days… from G. 20 M » | Art. 56 n°3 : exonération de 20 M cumulés/an | Corriger la formulation |
| 9 | Rapport : « fiscal year begins the day after the individual exceeds the MNA » | | Art. 52 : exercice = année civile ; seul le décompte des dépenses de la 1re année démarre le lendemain (art. 62) | Corriger |
| 10 | Retraites « exonérées » | Rapport : « Retirement and pensions » | Art. 56 n°8 : pensions « graciables ou non contributives » ; retraites contributives non nommées | Vérifier R.G. 69 |
| 11 | Rapport : « 50 % loyers, 30 % ventes » | | Confirmé (art. 59) | OK |

## 9. Notions pour le glossaire

| EN | ES officiel | Source canonique |
|---|---|---|
| Personal income tax (IRP) | Impuesto a la Renta Personal (IRP) | Ley 6380 art. 47 |
| IRP on personal service income | IRP — Rentas derivadas de la prestación de servicios personales (IRP-RSP) | art. 62 ; R.G. 69/2020 art. 1 |
| IRP on capital income and gains | IRP — Rentas y ganancias del capital (IRP-RGC) | art. 57 ; R.G. 69/2020 art. 1 |
| Non-reached amount (threshold, Gs 80 M) | Monto No Alcanzado (MNA) — le rapport emploie « MNA » ; la loi dit « sea superior a G. 80.000.000 » | art. 62 |
| Dividend and profit tax | Impuesto a los Dividendos y a las Utilidades (IDU) | arts. 40-46 |
| Dependent family members | Familiares a cargo | art. 65 |
| Deductible expenditures | Egresos / erogaciones deducibles | art. 64 |
| Thirteenth-month bonus | Aguinaldo | art. 56 n°5 |
| Single and final payment | Pago único y definitivo | arts. 41, 61 |
| Untaxed range (pre-2020) | Rango no incidido | Ley 4673/2012 (Ley 2421 art. 15.2 nouveau) |
| Personal-service income tax (pre-2020) | Impuesto a la Renta del Servicio de Carácter Personal | Ley 2421/2004 Cap. III ; Ley 4673/2012 |
| Tax administration | Subsecretaría de Estado de Tributación (SET) puis Dirección Nacional de Ingresos Tributarios (DNIT) — transition à documenter | Decreto 3184 Anexo art. 1 ; DNIT |

## 10. Références candidates (CSL-JSON)

Aucune entrée existante vérifiée : `references.json` / `sources/registre.yml` n'existent pas dans le dépôt à ce jour (seuls `docs/notes/` et le site). À verser via `socle-bibliographie`.

```json
[
  {"id":"py-ley-6380-2019","type":"legislation","title":"Ley N° 6.380 De modernización y simplificación del sistema tributario nacional","authority":"Congreso de la Nación Paraguaya","number":"6380","issued":{"date-parts":[[2019,9,25]]},"URL":"https://www.bacn.gov.py/leyes-paraguayas/9332/ley-n-6380-de-modernizacion-y-simplificacion-del-sistema-tributario-nacional","language":"es","note":"Lu sur la version HTML bacn. Copie MEF (scan) : https://www.mef.gov.py/sites/default/files/2025-09/Ley%206380-2019-%20modernizaci%C3%B3n%20y%20simplificaci%C3%B3n%20sel%20sistema%20tributario.pdf"},
  {"id":"py-decreto-2787-2019","type":"legislation","title":"Decreto N° 2787/2019 por el cual se establece la vigencia de las disposiciones contenidas en la Ley N° 6380","authority":"Poder Ejecutivo","number":"2787","issued":{"date-parts":[[2019,10,31]]},"URL":"https://impuestospy.com/impuestos/decreto-n-2-787-2019","note":"Gaceta Oficial N° 214 du 4-11-2019 ; texte lu sur impuestospy (secondaire) ; original à confronter","language":"es"},
  {"id":"py-decreto-3184-2019","type":"legislation","title":"Decreto N° 3184/2019 por el cual se reglamenta el Impuesto a la Renta Personal (IRP) establecido en la Ley N° 6380/2019","authority":"Poder Ejecutivo","number":"3184","issued":{"date-parts":[[2019,12,30]]},"URL":"https://www.csj.gov.py/cache/lederes/G-253-30122019-D-3184.pdf","note":"Gaceta Oficial N° 253, p. 379 ; texte lu sur https://impuestospy.com/impuestos/decreto-n-3-184-2019","language":"es"},
  {"id":"py-set-rg-69-2020","type":"legislation","title":"Resolución General N° 69/2020 por la cual se reglamentan las disposiciones relativas al Impuesto a la Renta Personal (IRP) y se aprueban los formularios de declaraciones juradas","authority":"Subsecretaría de Estado de Tributación (SET)","number":"69","issued":{"date-parts":[[2020,11,5]]},"URL":"https://www.dnit.gov.py/documents/d/global/resolucion-general-n-69_2020_-irp","note":"URL non ouverte depuis ce poste ; intitulé et visas lus sur https://baselegal.com.py/docs/ff8e7fbb-75db-11eb-990a-525400c761ca","language":"es"},
  {"id":"py-ley-4673-2012","type":"legislation","title":"Ley N° 4.673 Que modifica y amplía disposiciones de la creación del Impuesto a la Renta del Servicio de Carácter Personal","authority":"Congreso de la Nación Paraguaya","number":"4673","issued":{"date-parts":[[2012,7,23]]},"URL":"https://www.bacn.gov.py/leyes-paraguayas/1235/ley-n-4673-modifica-y-amplia-disposiciones-de-la-creacion-del-impuesto-a-la-renta-del-servicio-de-caracter-personal","language":"es"},
  {"id":"py-ley-2421-2004","type":"legislation","title":"Ley N° 2421 De reordenamiento administrativo y de adecuación fiscal","authority":"Congreso de la Nación Paraguaya","number":"2421","issued":{"date-parts":[[2004,7,5]]},"language":"es","note":"Texte non ouvert ; date d'après la bibliothèque virtuelle SET ; URL à trouver (bacn / DNIT)"},
  {"id":"py-ley-6535-2020","type":"legislation","title":"Ley N° 6535 Que modifica el artículo 103 de la Ley N° 1160/1997 Código Penal","authority":"Congreso de la Nación Paraguaya","number":"6535","issued":{"date-parts":[[2020,5,12]]},"URL":"https://www.bacn.gov.py/leyes-paraguayas/9215/ley-n-6535-modifica-el-articulo-103-de-la-ley-n-11601997-codigo-penal","language":"es","note":"Référence NÉGATIVE : n'est pas une loi fiscale ; sert à corriger le rapport 2026-01-07"},
  {"id":"una-recaudacion-irp-2018","type":"article-journal","title":"Recaudación del Impuesto a la Renta Personal. Periodo 2012-2017","container-title":"Revista Científica del Instituto de Investigaciones en Ciencias Sociales (UNA)","issued":{"date-parts":[[2018]]},"URL":"https://scielo.iics.una.py/scielo.php?script=sci_arttext&pid=S2076-054X2018004600062","language":"es","note":"Source secondaire ; auteur et pagination non relevés ; données SET"}
]
```

Clés du format demandé (BibTeX-ready) correspondantes : `ley6380_2019`, `decreto2787_2019`, `decreto3184_2019`, `rg69_2020`, `ley4673_2012`, `ley2421_2004`, `ley6535_2020`.

## 11. Reports et lacunes (à verser au backlog durable : `docs/notes/backlog.md`)

- [ ] **R.G. 69/2020 : texte complet non lu** (articles : retenues, retraites contributives, délais, plafonds de déductions, définitions). Source : PDF DNIT (dnit.gov.py injoignable ici) ou digestolegislativo.gov.py/detalles&id=11494 ; Baselegal docs/ff8e7fbb-75db-11eb-990a-525400c761ca (texte tronqué à l'art. 1 à la récupération).
- [ ] **Gaceta Oficial** : n° 253 (Decreto 3184) référencé, PDF csj.gov.py non ouvert ; n° 214 (Decreto 2787) mentionné par un site secondaire ; Gaceta de la Ley 6380 elle-même non identifiée.
- [ ] **Décrets modificatifs du Decreto 3184** (arts. 9, 31, 40, 54 ; arts. 16 et 50 ; retenue prix de jeux) : numéros/dates à relever sur dnit.gov.py/…/decretos ; Decreto 3667/2020 à ouvrir.
- [ ] **Actualisation des montants (art. 139)** : vérifier si l'Exécutif a publié une actualisation de 80 M / 50 M / 150 M / 30 M (publication avant fin janvier). Non trouvée.
- [ ] **Lois 2023-2025** touchant l'IRP : aucune trouvée ; ratisser silpy (recherche « 6380 » dans les expedientes) et bacn 2023-2025 ; vérifier le projet « exonère les intérêts de fractionnement » (2021).
- [ ] **COVID** : prorogations de dépôt de la 1re déclaration IRP (exercice 2020) : R.G. 38/2020 et suivantes non lues.
- [ ] **Antécédents** : Ley 2421/2004 (texte original du Cap. III), Ley 4064/2010, Decreto 9371/2012 (vigueur), décret de mise en application du 1-8-2012, Decreto 6560/2016 : non lus ; date du 1-8-2012 d'après source secondaire. Fiche d'achat : bacn/DNIT « Impuestos anteriores – Ley 125/91 ».
- [ ] **Recettes du nouvel IRP 2020-2025** : aucune donnée primaire lue. Chercher : DNIT « Informe de recaudación tributaria », MEF « Informe de Finanzas Públicas », annexes du PGN. Série ancienne 2012-2017 à remplacer par source SET. Entrée `catalog.yml` à proposer : « recaudación IRP, M Gs, annuel, source DNIT/SET, famille budgétaire ».
- [ ] **Tableau de parts IRP du rapport** (9-13 %) : source à retrouver ; non citable.
- [ ] Le PDF de la Ley 6380 (bacn id 9332 « Ley 6380.pdf », MEF, DNIT) est un **scan** : OCR si on veut citer la page ; nous avons lu la version HTML bacn (non officielle au sens JO).
- [ ] Registre et `references.json` absents du dépôt : entrées à créer (§10) ; PDF à ranger dans `corpus/<source>/` avec lignes de provenance (non fait : consigne « seul fichier créé = cette note »).

### Fiches de recherche rejouables proposées
- **FR-IRP-01** — Objet : décrets modifiant le Decreto 3184/2019. Où : dnit.gov.py/web/portal-institucional/decretos et /irp ; silpy ; baselegal. Requêtes lancées (web, 2026-12-18) : « Decreto modifica artículos Decreto 3184/2019 IRP… », « Decreto 6145 … Ley 6380 ». Résultat : Decreto 6145/2021 = ISC (hors sujet) ; modifs 9/31/40/54 repérées sans numéro. Couverture : jusqu'à ce qui est indexé par le moteur ; DNIT non ouvert.
- **FR-IRP-02** — Objet : lois 2020-2025 modifiant les arts. 47-70 de la Ley 6380. Requêtes : « ley modifica Ley 6380/2019 IRP 2023 2024 2025 » ; « Ley 6535 2022 ». Résultat : néant (Ley 6535 = pénal).
- **FR-IRP-03** — Objet : décret d'actualisation (art. 139) ; non lancée.
