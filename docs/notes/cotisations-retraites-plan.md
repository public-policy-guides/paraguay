# Fiche de plan — volumes « Social contributions » et « Pensions »

Rôle : architecte. Plans : `cotisations_sociales-ips-plan.yml` (→ `site/en/cotisations_sociales/_ips.qmd`),
`retraites-ips-plan.yml` (→ `site/en/retraites/_ips.qmd`), `retraites-caja_fiscal-plan.yml`
(→ `site/en/retraites/_caja_fiscal.qmd`). Matière : `cotisations-retraites-note.md` (V / V-sec / NV ;
seuls les faits V au premier plan, V-sec cité comme tel), `arbitrage-irp-ips.md`. Aucun dispositif,
série ni chapitre existant. Contrôle : `socle-squelette` passe **sans avertissement** sur les trois
plans avec une maquette hors dépôt (`/tmp/plantest-cot/dispositifs/{ips-aportes,ips-jubilaciones,caja-fiscal}.yml`,
non versée), qui porte le classement du § 4. Édition `en` seule ; `es` par traduction.

## 1. Index des volumes (orientation)

**Social contributions** (`site/en/cotisations_sociales/index.qmd`) :
> This volume covers the social insurance contributions paid to the Instituto de Previsión Social
> (IPS) by private-sector employees (9 % of the wage) and their employers (14 %, plus an additional
> 2.5 %), rates unchanged since 1992. It also covers the contributions of pensioners, domestic
> workers and voluntary affiliates. Contributions to the public-sector pension fund (Caja Fiscal)
> are presented with its pensions, in the Pensions volume.

**Pensions** (`site/en/retraites/index.qmd`) :
> This volume covers the two main contributory pension schemes: the IPS, for private-sector
> employees, reformed in 2024 (reference wage lengthened from 36 to 120 months), and the Caja
> Fiscal, for civil servants, teachers, judges, the police and the armed forces, reformed in March
> 2026. Other occupational funds (banking, municipal, ANDE, Itaipú, parliamentary, railway) will
> follow. The non-contributory pension for older persons is in the Social benefits volume.

## 2. Frontières

- **Cotisations IPS — cœur** : cotisations 9 % + 14 % du régime général des dépendants (DL 1860/50
  art. 17 a, b, rédaction Ley 98/1992 art. 2) et leur partage entre fonds (arts. 23-24). Sans elles
  pas de régime. Les domestiques entrent au cœur en 2015 (Ley 5407 art. 18-20 : même régime, même
  taux). **Secondaires** (3 sections) : (a) 2,5 % patronal additionnel (collecté pour des tiers,
  rendu à l'IPS par la Ley 7446 arts. 7-9) ; (b) 6 % des retraités pour la santé (art. 17 i) ;
  (c) affiliation volontaire et continuité (Ley 4933/2013, 13 % ; Ley 3404/2007, 12,5 %) — un
  nouveau public chacune, deux dispositifs dans une section. ANDE, enseignants, rachat : registre
  replié de l'état du droit (taux de 1992, actualité non cherchée).
- **Pensions IPS — cœur** : retraites de vieillesse (ordinaire, anticipée, proportionnelle) et
  salaire de référence (Ley 7446 arts. 2, 6). **Secondaires** : invalidité (art. 3), survivants
  (art. 62 de 1992), pension minimum (Ley 4426/2011). ANDE (art. 4) : une incise.
- **Caja Fiscal — cœur** : financement (cotisation affiliée, part de l'État) et pension de
  l'administration publique (Ley 2345 arts. 1, 5, 9 ; Ley 7633 arts. 3-6). **Secondaires** :
  enseignants, universitaires et magistrats (Ley 7633 arts. 12-16) ; police et forces armées
  (arts. 17-18). Non contributifs (vétérans, grâce) : hors champ, une ligne.
- **Domicile** : cotisations IPS → *cotisations_sociales* ; pensions IPS et Caja Fiscal entière
  (cotisations comprises) → *retraites* (arbitrage 1) ; la cotisation des salariés et l'IRP → point
  du calcul IPS avec renvoi `#sec-irp-calcul` (l'IRP reste au volume fiscalité) ; pension
  universelle des personnes âgées → `#sec-pension-universal` (prestations, autre chantier).

## 3. Ruptures et grandes réformes

**Cotisations IPS — trois ruptures**

| Date d'effet | Texte et article | Ce que la loi cherche (ses mots) | Avant → après |
|---|---|---|---|
| 22-12-1992 (publication) | Ley 98/1992 art. 2 (art. 17, 23-24 DL 1860/50) | « régimen unificado de jubilaciones y pensiones » | taux antérieurs non lus → 9 % / 14 % / État 1,5 % ; fonds 12,5 / 9 / 1,5 |
| 13-10-2015 | Ley 5407/2015 arts. 18-20, 25 d | « del Trabajo doméstico » | régime propre (2,5 % + 5,5 % du SML cat. A) → régime général 9 % + 14 % sur la rémunération réelle |
| 31-12-2024 | Ley 7446/2024 arts. 7-9 | intitulé « se sustituyen, modifican e incorporan varias disposiciones del régimen legal del IPS » ; motifs non lus | 2,5 % collecté pour MSPyBS/MTESS → ressource IPS + 0,5 pt/an (2025-2029) ; santé 9 → 12 %, administration 1,5 → 1 % |

1943 (DL 17.071) et 1950/1956 (DL 1860, Ley 375) : lignes signalées (connus par citation), sans
rupture. Contexte : non réuni pour les trois (TODO). Désaccord possible : 2015 comme simple
rupture du secondaire « domestiques » (qui disparaîtrait) plutôt que du cœur — retenu au cœur
parce que la loi fait entrer un nouveau public dans le régime général. Ruptures propres aux
secondaires : continuité (2007), volontaires (2013) — dans leur section, l'entre-temps les signale.

**Pensions IPS — deux ruptures** (aucune étape promue) : 1992 (Ley 98 art. 2, arts. 59-62 : 60/25,
100 %, 36 mois) ; 31-12-2024 (Ley 7446 arts. 1-3, 6 : 36 → 120 mois, invalidité refondue,
proportionnelle 65/15 à 60 %). Rupture propre au secondaire : pension minimum (Ley 4426/2011,
nouvel objectif). Ley 4290/2011 : intitulé seul, ligne signalée.

**Caja Fiscal — deux ruptures** : 2003 (Ley 2345 arts. 1, 5, 8-10, « De reforma y sostenibilidad
de la Caja Fiscal » : 16 % pour tous, 62 ans/10 ans, base 5 ans) ; 18-03-2026 (Ley 7633 arts. 3-6,
12, 17-18 : 16/19 %, État 10 %, revalorisation SML, âges minimaux, fin de l'« equiparación »).
Contexte 2026 : présentation MEF de janvier 2026 (V-sec ; proposait 19 % + 3 %). 1909 et
décrets-lois 1937-1954 : lignes signalées.

## 4. Classement des textes (à porter dans les dispositifs)

`dispositifs/ips-aportes.yml` (régimes : —, `adicional`, `jubilados`, `voluntarios`, `especiales`)

| Texte | Portée | Lecture |
|---|---|---|
| DL 17.071/1943 (id `ips-1943`) | ligne signalée | **citation seule** |
| DL 1860/50, Ley 375/1956 | ligne signalée | **citation seule** |
| Leyes 537/1958, 430/1973, 1286/1987 | antécédents signalés | **intitulé seul** (titre de la Ley 98) |
| Ley 98/1992 art. 2 (`ips-1992`) | **rupture** | V (BACN) |
| — art. 17 i (6 % retraités) | étape de `ips-1992`, `jubilados` | V (1992) ; actualité NV |
| — art. 17 d, f, ll, m, ñ, p | étape de `ips-1992`, `especiales` | V (1992) |
| Ley 3404/2007 art. 1 | rupture propre, `voluntarios` | V (partiel) |
| Ley 4933/2013 art. 5 | rupture propre, `voluntarios` | V |
| Ley 5407/2015 (`ips-2015`) | **rupture** | V |
| Ley 7446/2024 arts. 7-9 (`ips-2024`) | **rupture** | V |
| — art. 9, calendrier 2025-2029 | étape de `ips-2024`, `adicional` | V (lecture littérale) |
| — art. 5 (continuité, IPC) | ajustement, `voluntarios` | V |
| Ley 7633/2026 art. 16 (5,5 % enseignants) | étape, `especiales` | V |
| Fondement initial du 2,5 % | ligne à créer quand trouvé | **non identifié** |
| Decreto 6225/2026 (SML) | hors dispositif (paramètre externe) | V-sec |
| Ley 6380/2019 arts. 63-64 | hors sujet (renvoi IRP) | V-sec (BACN) |

Paramètres : `ips_aporte_obrero` 9 % (1992) ; `ips_aporte_patronal` 14 % (1992) ;
`ips_aporte_adicional` 2,5 % (**date d'origine à établir**) ; `ips_adicional_parte_ips` 0,5 →
2,5 % (2025-2029) ; `ips_fondo_jubilaciones` 12,5 % ; `ips_fondo_salud` 9 % (1992), 10 → 12 %
(2025-2029) ; `ips_fondo_administracion` 1,5 % → 1 % (31-12-2024) ; `ips_aporte_jubilados` 6 % ;
`ips_aporte_voluntario` 13 % (2013) ; `ips_aporte_continuidad` 12,5 % (2007).

`dispositifs/ips-jubilaciones.yml` (régimes : —, `invalidez`, `sobrevivientes`, `minimo`)

| Texte | Portée | Lecture |
|---|---|---|
| Ley 98/1992 arts. 59-62 (`ipsj-1992`) | **rupture** | V |
| Ley 4290/2011 | ligne signalée | **intitulé seul** |
| Ley 4426/2011 arts. 1-3 | rupture propre, `minimo` | V |
| Ley 4933/2013 (120 mois volontaires) | renvoi au dispositif cotisations | V |
| Ley 7446/2024 arts. 1-2, 6, 12 (`ipsj-2024`) | **rupture** | V |
| — art. 3 | étape de `ipsj-2024`, `invalidez` | V |
| — art. 4 (ANDE) | ajustement | V |
| art. 62 (1992) | étape de `ipsj-1992`, `sobrevivientes` | V |

Paramètres : `ips_edad_ordinaria` 60, `ips_anios_ordinaria` 25, `ips_tasa_ordinaria` 100 %,
`ips_tasa_anticipada` 80 %, `ips_meses_base_objetivo` 36 (1992) → 120 (31-12-2024 ; cible,
**pas** la montée mensuelle, dont le point de départ n'est pas fixé), `ips_tasa_invalidez_base`
50 %, `ips_tasa_reversion` 60 %, `ips_haber_minimo_sml` 33 % (2011).

`dispositifs/caja-fiscal.yml` (régimes : —, `docentes`, `fuerzas`)

| Texte | Portée | Lecture |
|---|---|---|
| Ley de Organización Administrativa 1909 ; DL 11308/37, 7648/45, 11071/45, 23/1954 | lignes signalées | **abrogations seules** |
| Ley 2345/2003 (`cf-2003`) | **rupture** | V |
| Ley 2527/2004, Ley 4493/2011, Ley 3856/2009, Ley 1115/1997, Ley 222/1993, Ley 7280/2024 | lignes signalées, non classées | **NV / citation seule** |
| Ley 7633/2026 (`cf-2026`) | **rupture** | V |
| — arts. 12-16 | étape de `cf-2026`, `docentes` | V |
| — arts. 17-18 | étape de `cf-2026`, `fuerzas` | V |
| Action CSJ (mai 2026) | hors registre tant que presse seule | NV |

Paramètres : `cf_aporte_afiliado` 16 % (2003), `cf_aporte_afiliado_deficitario` 19 % (2026),
`cf_aporte_estado` 10 % (2026), `cf_edad_obligatoria` 62, `cf_tasa_10_anios` 20 %,
`cf_tasa_por_anio` 2,7 pts, `cf_anios_base` 5 ; à saisir ensuite en barème : `cf_docentes_tasas`
(art. 12), `cf_fuerzas_tasas` (art. 17).

## 5. Sections, premier plan et replié

**Cotisations IPS** : Overview (ruptures, 4 points) → Origins 1943-1992 (antécédents constatés,
1992 lu) → How contributions are calculated and shared between funds (chaîne en 5 étapes,
formule ; tableaux `tbl-ipsa-tasas` et `tbl-ipsa-fondos` au premier plan ; point IRP) → Major
reforms 2015 et 2024 (registre replié « IPS contributions: texts date by date… 1943-2026 ») →
État au 1-1-2026 (valeurs ; replié : « Contribution rates of the special IPS schemes… ») →
2,5 % additionnel → 6 % des retraités → Voluntary affiliation (chacun un registre replié) →
Revenue (TODO).

**Pensions IPS** : Overview → Origins 1992 → Who receives an IPS pension, and how much (chaîne,
formule de N(t), `tbl-ipsj-parametros`) → The 2024 reform (registre replié 1943-2026) → État au
1-1-2026 → Disability → Survivors → Minimum pension → Expenditure (TODO).

**Caja Fiscal** (date d'état **18-03-2026**, la réforme étant postérieure au 1-1-2026) : Overview
(déficit et ratio cotisants/retraités, V-sec) → Origins 2003 → Financing and pension calculation
(`tbl-cf-aportes` ; replié : règles de remboursement, réversion, cumul, transition) → The 2026
reform (registre 1909-2026) → État et effectifs par secteur → Teachers, university staff and
judges → Police and armed forces → Financing and deficit.

Pas de section « In the national accounts » ni d'économie : rien de lu.

## 6. Figures et tableaux

| Objet | Série / source | État |
|---|---|---|
| Taux IPS par payeur (`tbl-ipsa-tasas`) | dispositif | faisable |
| Partage entre fonds 1992-2029 (`tbl-ipsa-fondos`) | dispositif (art. 24 nouveau, art. 9) | faisable ; 2025-2029 = lecture littérale |
| Paramètres pension IPS 1992/2024 (`tbl-ipsj-parametros`) | dispositif | faisable |
| Grille invalidité AT/MP (art. 3 b) | à saisir en barème | après saisie |
| Taux Caja Fiscal (`tbl-cf-aportes`) | dispositif | faisable |
| Grilles enseignants (art. 12), forces (art. 17) | à saisir en barème | après saisie |
| Cotisants / retraités Caja Fiscal par secteur, déc. 2025 | MEF janv. 2026 (V-sec, administrative) | tableau fait main d'abord ; `py-mef-caja-fiscal-afiliados` au cache ensuite |
| Déficit Caja Fiscal par secteur 2021-2025 (`tbl-cf-deficit`, puis `fig-cf-deficit`, 2026 marqué) | MEF (USD courants tels que publiés, budgétaire) | après travail de données (`py-mef-caja-fiscal-resultado` ; série en guaraníes et monnaie constante si trouvée) |
| Recettes de cotisations IPS, cotisants (`fig-ipsa-recettes`, 2015 et 2024 marqués) | états financiers IPS | à documenter d'abord |
| Dépense de pensions IPS, retraités (`fig-ipsj-gasto`, 2024 marqué) | idem | à documenter d'abord |

## 7. Arbitrages à soumettre à la revue

1. **Domicile de la Caja Fiscal.** (A, retenue) un chapitre dans *retraites* portant cotisations
   et pensions, *cotisations_sociales* y renvoie : une loi, un gestionnaire, des cotisations qui
   ne financent que ces pensions. (B) deux chapitres sur un même dispositif (cotisations dans le
   volume Social contributions) : symétrie avec l'IPS, mais un récit coupé en deux.
2. **2015 au cœur ou au secondaire** : retenu au cœur (nouveau public du régime général).
3. **Le 2,5 % : secondaire ou cœur** : retenu secondaire (prélèvement pour tiers jusqu'en 2024) ;
   autre lecture : partie du taux patronal (16,5 %), donc cœur.
4. **Calendrier du 2,5 %** : la loi donne 2029 (lecture littérale) ; MICROPAR et la presse 2028. Le
   chapitre écrit 2029, avec la règle « exercice suivant la promulgation ».
5. **Date d'état** : 1-1-2026 pour l'IPS, 18-03-2026 pour la Caja Fiscal (option : 1-1-2026 partout
   et la réforme 2026 dite après l'état — moins utile).
6. **IRP** : lecture A de `arbitrage-irp-ips.md` (exclusion du revenu brut, art. 63) en un point du
   calcul ; le seuil « après IPS » (certitude moyenne) n'est pas écrit.

## 8. Faits NV bloquants, questions au documentaliste, risques

Bloquants : date d'origine et fondement du 2,5 % (sans eux, pas de colonne au tableau des taux) ;
vigueur actuelle de la contribution de l'État de 1,5 % ; liste officielle des secteurs
déficitaires de la Caja Fiscal (16/19 %) ; point de départ du comptage 36 → 120 mois ; plafond et
plancher de l'assiette salariée ; plafond des pensions (« 300 jornales ») ; règle de la retraite
proportionnelle (Ley 4290/2011). Puis : exposé des motifs Ley 7446 (Mensaje 180/2024) ; décrets
d'application (Ley 7446 art. 9, Ley 7633 art. 23) ; Ley 2345 arts. 2, 4, 11, 12 ; textes antérieurs
1943-1987 ; décision CSJ ; statistiques IPS (assurés, cotisations, retraités, dépense).

Risques du repli : le registre « special schemes » cache des taux (ANDE 6/12 %, enseignants
5,5 %) dont l'actualité est inconnue — la prose dit qu'ils datent de 1992 ; la montée 36 → 120 en
prose seule pourrait laisser croire qu'elle est achevée — la prose donne l'horizon (début 2032,
arithmétique) ; l'absence de séries IPS ne doit pas laisser croire à un régime marginal ;
l'inférence « 19 % hors administration publique » ne doit pas glisser au premier plan.

## 9. Reports proposés au backlog (plusieurs chantiers en cours : non écrits)

- Créer `dispositifs/ips-aportes.yml`, `ips-jubilaciones.yml`, `caja-fiscal.yml` d'après le § 4.
- Fiches de la note § 10 (`ips-tabla-aportes-2025`, `reglamentacion-ley7446-art9`,
  `reglamentacion-ley7633`, `csj-inconstitucionalidad-ley7633`, `ley98-1992-gaceta`) + nouvelles :
  `ips-adicional-2-5-origen`, `ips-aporte-estado-1-5`, `caja-fiscal-sectores-deficitarios-2026`,
  `ips-estadisticas` (annuaire, états financiers), `mef-caja-fiscal-serie` (DGJP).
- Glossaire (ancres proposées, non créées) : `#g-ips`, `#g-aportes`, `#g-agente-recaudador`,
  `#g-haber-jubilatorio`, `#g-haber-minimo`, `#g-caja-fiscal`, `#g-dgjp`.
- Signaler au modèle (MICROPAR) : 2,5 % plein effet 2029 et non 2028 ; invalidité Ley 7446 art. 3 ;
  Ley 7633 en vigueur le 18-03-2026.
- Autres caisses (Bancaria, Municipal, ANDE, Itaipú, Parlamentaria, Ferroviaria) : chapitres futurs.
