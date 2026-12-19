# Fiche de plan — volume « The framework » (cadre) : chapitre macro-budgétaire

Rôle : architecte. Plan : `cadre-macro-plan.yml` (→ `site/en/cadre/_macro.qmd`). Matière :
`sources-macro-note.md` (seule source des faits) ; séries déjà au dépôt : `data/series/securite-sociale.csv`
(MTESS, IFP 2025 Tabla 33), dont le domicile reste les volumes Contributions et Pensions. Contrôle :
`uv run ppg-scaffold --plan docs/notes/cadre-macro-plan.yml --output /tmp/sc/x.qmd` passe sans
avertissement (28 emplacements de prose ; aucun bloc engendré, faute de dispositif et de cache).
Édition principale en ; le plan es (`cadre-macro-es-plan.yml`) se dérive après traduction, comme pour les autres volumes.

## 1. Ordre des chapitres du volume

| Fichier | Titre proposé | État |
|---|---|---|
| `index.qmd` | Overview (Présentation du volume, r. 34) | à réécrire après les deux chapitres |
| `_macro.qmd` | **Paraguay in figures: GDP, taxes and social security** (ancre `sec-macro`) | ce plan |
| `_pauvrete.qmd` | Monetary poverty (titre à fixer par son architecte) | note `cadre-pauvrete-note.md` en cours ; **non planifié ici** |
| `_glossaire.qmd` | annexe | inchangé |

À reporter dans `structure-en.yml` / `structure-es.yml` (`chapitres:` de `cadre`) au moment où le
rédacteur crée le fichier, pas avant. Le backlog attend le renvoi « Monetary poverty » (ligne 357) :
l'ancre du chapitre pauvreté est à fixer par son plan.

## 2. Type de chapitre et frontière

- **Type « cadre »** (r. 32) : notions et ordres de grandeur, en tête du livre. **Pas de dispositif,
  pas d'épine de réformes, pas de ruptures** : r. 15 et le tableau à quatre colonnes ne s'appliquent
  pas ; la vue d'ensemble les remplace par l'encadré des familles de chiffres. `base_legislative: false`.
- **Ce qui est dedans** : les grandeurs qui servent de dénominateurs au guide (PIB, recettes et
  dépenses de l'Administración Central), la charge fiscale par trois mesures, le poids des deux impôts
  traités dans le guide (IVA, IRP), la taille de la sécurité sociale (effectifs, cotisations, engagement
  de la Caja Fiscal).
- **Ce qui est dehors (domicile ailleurs, renvoi en tête de section)** : le rendement détaillé de
  l'IVA et de l'IRP (Taxation, sections Revenue) ; effectifs et soldes par caisse (Contributions,
  Pensions : `fig-ips-cotizantes`, `fig-retraites-effectifs`, `fig-caja-fiscal-saldo`) ; la
  Superintendencia (Ley 7235/2023) : institution, hors chapitre (domicile proposé : Pensions) ; la
  pauvreté (chapitre suivant) ; le marché du travail (autre volume, non touché).
- **Choix de domicile de l'annexe PIB** : la section « GDP: level, base year and revisions »
  (`sec-macro-pib`) tient lieu d'annexe PIB du guide (r. 11 : due dès qu'un ratio au PIB paraît —
  c'est déjà le cas dans Taxation). Autre lecture : une annexe propre au volume (`_annexe_pib.qmd`) ;
  la revue tranche.

## 3. Sections (ordre du plan type adapté au type cadre)

| § | Section (type) | Établit | Premier plan | Replié / renvoyé |
|---|---|---|---|---|
| 1 | Overview (`en_bref`) | ordres de grandeur 2024-2025 et trois familles | 4 points ; encadré « Three families of figures, kept apart » avec l'exemple IVA 2022 en trois valeurs | — |
| 2 | GDP: level, base year and revisions (`autre`) | PIB nominal BCP base 2014 relayé par le MEF, 2003-2025 ; révisions | `fig-macro-pib` ; phrase type de base | hypothèse PGN 2026 (prévision) : hors premier plan, au mieux note de lecture marquée « prévision » |
| 3 | Tax revenue and the tax burden (`autre`) | recettes AC en Mm et % PIB ; trois mesures | tableau court 2025 (revenu, impôts, dépense) ; `fig-macro-presion` | sous-sections : DNIT 2009-2020 (`fig-macro-presion-dnit`) ; OCDE (points cités, réserve de périmètre) |
| 4 | The weight of the IVA and the IRP (`autre`) | IVA % PIB par deux familles ; IRP deux points | `fig-macro-iva` ; part de l'IVA dans les impôts (série calculée en amont) | renvoi `#sec-iva`, `#sec-irp` |
| 5 | Social security: contributors, pensioners and public accounts (`autre`) | effectifs 7 caisses ; cotisations AC ; déficit actuariel Caja Fiscal | `fig-macro-cotizantes` ; ratios actifs/retraités | renvoi aux figures par caisse (domicile Contributions/Pensions) |
| 6 | Over the long period (`autre`) | SITUFIN 1980-2022 et MEFP 2003-2025, non raccordées | une phrase et renvoi en l'état | sous-sections famille × source à ouvrir quand les séries seront au cache |

Pas de « Dans les comptes » : aucun compte par secteur institutionnel du BCP n'est lu. Pas de
section « économie ». Les figures ne marquent aucune réforme (chapitre sans épine, `ruptures: false`) ;
si la revue veut la réforme de 2020 (Ley 6380/2019) marquée sur `fig-macro-presion` et `fig-macro-iva`,
elle le sera par renvoi au registre de l'IVA — pas d'ajout ici.

## 4. Textes du matériau

| Texte | Classement pour ce chapitre | Lecture |
|---|---|---|
| Ley 7235/2023 (SJP), art. 4 | hors chapitre (institution ; domicile Pensions) | vérifié (BACN) ; Gaceta n° 245 et promulgation : extrait seulement |
| Nomination de la superintendante (01-01-2026) | hors chapitre | **annoncé** (communiqué BCP non ouvert) |
| Ley 6380/2019 | renvoi seulement (Taxation) | — |

## 5. Figures et séries (aucune au cache : `data/seriescache/` n'existe pas)

| Label | Série (à créer) | Pièce | Famille | État |
|---|---|---|---|---|
| `fig-macro-pib` | `py-mef-pib-nominal` (2003-2025, miles de millones PYG courants) | situfin-2025-12.xlsx, Aux | comptes nationaux relayés | faisable ; **monnaie constante : à documenter d'abord** (IPC/déflateur BCP bloqué) |
| `fig-macro-presion` | `py-mefp-ac-ingresos-tributarios-pib` (+ `…-tributarios`, `py-mefp-ac-ingreso-total`, `py-mefp-ac-gasto-total`) | mefp2001-ac-2003-2025-anual.xlsx, Serie et % PIB | budgétaire SICO | faisable (versement) |
| `fig-macro-presion-dnit` | `py-dnit-presion-tributaria` (2009-2020, %) | presion-tributaria-2009-2020.pdf | budgétaire DNIT | faisable (saisie sur PDF) |
| `fig-macro-iva` | `py-mefp-ac-iva-pib` ; `py-mefp-ac-iva` ; `py-mefp-ac-iva-part` (calculée en amont) ; `py-dnit-iva` (2022-2025) | mefp2001 ; IFP 2024-2025 Tabla 2 | budgétaire, deux sources séparées | faisable ; la part = valeurs calculées, dites telles |
| (tableau) | `py-dnit-irp` (2024-2025) | IFP 2025 Tabla 2 | budgétaire DNIT | deux points : pas de figure |
| `fig-macro-cotizantes` | `py-bess-cotizantes-7cajas`, `py-bess-pasivos-7cajas` (2020-2024) | BESS 2025, Cuadros 67-68 | registres administratifs | faisable (le CSV n'a que IPS et Caja Fiscal) |
| (tableau) | `py-mefp-ac-cotizaciones`, `…-pib` | mefp2001 | budgétaire SICO | faisable (ligne à relever) |
| (longue période) | `py-situfin-ac-ingresos-tributarios` (1980-2022, millions PYG) | situfin-1980-2022.xlsx | budgétaire SICO, autre millésime | **après explication de la rupture** avec MEFP 2001 |

Les séries de `data/series/securite-sociale.csv` ne passent pas par le cache (générateur pays
`reperes-py-figures-poids`) : soit on y ajoute les deux totaux BESS et la figure suit ce générateur
(alors le bloc `serie` du plan devient un `inclusion` du `_gen/` produit), soit on verse au cache. À trancher.

## 6. Ce qui ne peut pas entrer (note : annoncé / bloqué / à relire)

- Séries BCP (PIB par habitant, en volume, par dépense, par activité ; Anexo Estadístico 03-11-2026 ;
  Informe CNA 2023) : **bloqué** ; « +30 % de niveau » au passage à la base 2014 : **annoncé**.
- Recaudación DNIT par impôt 2010-2026 ; contribuables IVA (176 262) et IRP (346 519 ; 265 865) :
  **annoncé/bloqué** (page ou presse seulement).
- IPS : recettes, dépenses, étude actuarielle, couverture « 52 % de la PEA occupée » : **bloqué/annoncé**.
- Caja Fiscal : déficit annuel moyen « USD 796 » : à relire page par page ; 232 631 aportantes vs 222 688
  cotizantes : définitions non éclaircies — pas de rapprochement.
- **Dépenses de sécurité sociale** (demandées) : aucune lue dans la note → section 5 sans chiffre de
  dépense, TODO. OCDE édition 2025, CEPALSTAT, FMI-GFS, Panorama macro 2024 : non consultés / non lus.

## 7. Questions, désaccords, risques

- Documentaliste : IPC ou déflateur (monnaie constante, r. 9) ; rupture SITUFIN/MEFP ; IFP 2015-2021 ;
  dépense de pensions IPS et Caja Fiscal (IFP Tabla 3) ; base de PIB antérieure à 2014.
- Désaccords possibles : section PIB comme annexe PIB (ou annexe à part) ; OCDE dans le chapitre ou en
  annexe « rapports » ; titre (« Paraguay in figures » trop large tant que la pauvreté est à part —
  variante : « The economy, public finances and social security in figures »).
- Risques : l'en_bref peut, par concision, mêler les familles (IVA 5,8 % DNIT vs 5,76 % SICO) — la
  prose doit nommer la source à chaque chiffre ; « pression fiscale » d'un mot cache trois périmètres ;
  la section sécurité sociale peut paraître complète alors qu'elle n'a ni dépense ni compte IPS.

---

# Chapitre « Monetary poverty » (`_pauvrete.qmd`)

Rôle : architecte (2026-12-18). Plan : `cadre-pauvrete-plan.yml` ; matière : `cadre-pauvrete-note.md` (addendum
compris). Contrôle : `uv run ppg-scaffold --plan docs/notes/cadre-pauvrete-plan.yml --output /tmp/sc/p.qmd` passe
sans avertissement (25 emplacements de prose). Ancre du chapitre **`sec-pauvrete`** : à poser ensuite dans
`_pension_universal.qmd` (l. 187, renvoi en clair ; TODO l. 190) et à cocher au backlog (l. 357). Ordre du volume :
après `_macro.qmd` ; `structure-*.yml` à la création du fichier.

## P1. Type et frontière

- **Type cadre** (r. 32) : une mesure statistique, sans dispositif ; pas de tableau des ruptures législatives, pas
  de registre, `base_legislative: false`. Les seules ruptures sont **de série** (enquête 2017, revenu 2020-2021,
  publication annuelle 2022, pondération 2025) : une section propre, avec un tableau court daté, tient lieu de
  chronologie et de « longue période ».
- **Dedans** : définition et lignes de l'INE, niveau 2022-2025 (national, aire, départements cités), ruptures et
  années antérieures, Gini, effet et poids des transferts dans le revenu. Une seule famille (enquête EPHC) ; MEF
  et Banque mondiale nommés comme relais.
- **Dehors (renvoi)** : ciblage et détail de Tekoporã et de la pension (`#sec-tekopora`, `#sec-pension-universal`) ;
  grandeurs budgétaires (`#sec-macro`) ; marché du travail (autre chantier) ; seuils internationaux en PPA (non lus).

## P2. Sections

| § | Section (ancre) | Établit | Premier plan | Replié / à part |
|---|---|---|---|---|
| 1 | Overview (`en_bref`) | 16,0 % / 2,4 % en 2025 ; urbain/rural ; tendance 2022-2025 ; Gini 0,431 ; contrefactuel 19,9 % | 3-4 points ; encadré « One survey, one comparable series » | — |
| 2 | How the INE measures poverty (`-mesure`) | ligne sur le revenu net d'impôt, paniers EIGCV 2011/12, deux lignes | `tbl-pauvrete-lignes` (2022-2025, Gs courants) | champ et exclusions en note de lecture |
| 3 | Poverty from 2022 to 2025 (`-niveau`) | série homogène total/extrême ; aire 2024-2025 ; départements ; intensité | `fig-pauvrete-total`, `fig-pauvrete-extreme` ; `tbl-pauvrete-aire` | départements : points cités, pas de carte |
| 4 | Breaks in the series and the years before 2022 (`-ruptures`) | quatre ruptures ; 2019-2022 ancienne pondération (relais) | tableau « Breaks in the official poverty series » (prose) | `tbl-pauvrete-ancienne`, marqué « earlier weighting, not comparable » ; 2017-2018 : trou dit |
| 5 | Income inequality (`-inegalites`) | Gini 0,439 → 0,431 ; départements ; 0,573 (2002) ancienne pondération | deux points cités, sans figure | temps long MEF à part ; Gini BM écarté (phrase) |
| 6 | Social transfers and poverty (`-transferts`) | contrefactuel INE ; parts dans le revenu | contrefactuel avec sa limite (méthode non publiée) | ciblage : renvois |

Aucune figure ne marque de réforme (`ruptures: false`) ; **aucun raccord** entre `py-ine-pobreza-total` et la série
ancienne pondération (24,7 vs 24,5 en 2022 : écart dit, pas coefficient).

## P3. Figures et séries (aucune au cache)

| Label | Série | Pièce | État |
|---|---|---|---|
| `tbl-pauvrete-lignes` | `py-ine-lpe-urbana`, `-lpt-urbana`, `-lpe-rural`, `-lpt-rural` (2022-2025) | xlsx INE valeurs mensuelles | faisable (versement) ; monnaie constante sans objet (lignes indexées sur l'IPC) |
| `fig-pauvrete-total` | `py-ine-pobreza-total` (2022-2025) | xlsx par aire (2024-25) + PDF INE 2025 (2022-23) | faisable |
| `fig-pauvrete-extreme` | `py-ine-pobreza-extrema` (2022-2025) | idem, graphique 17 | faisable ; 2023 à confirmer sur tableau |
| `tbl-pauvrete-aire` | `py-ine-pobreza-{total,extrema}-{urbana,rural}` (2024-2025) | xlsx par aire | faisable |
| `tbl-pauvrete-ancienne` | `py-mef-pobreza-total-ancienne-ponderation` (2019-2022) | MEF NT 002/2022, NT 001/2023 ; BM 2023 | faisable, famille relais |
| (futur) | `py-ine-gini` ; série rétropolée 1997-2021 | rapport INE 312 ; xlsx « Factor Revision 2025 » | **à documenter d'abord** |

## P4. Exclus (NV ou non réconciliés)

2017-2018 (toute pondération) ; 2024 sur l'ancienne pondération (20,1) ; contrefactuel MEF 2022 (graphique 6 vs
texte) ; méthode du contrefactuel INE ; Gini 2022-2023, urbain/rural, P90/P10 ; couverture de la pension par
décile ; loi 3728/2009 « en situación de pobreza » (texte non ouvert : citée seulement par renvoi au chapitre
pension) ; Ley 6670/2020.

## P5. Questions, désaccords, risques

- Documentaliste : xlsx rétropolé 1997-2021 ; rapport Gini ; IPC général ou alimentaire pour les lignes ;
  cohérence −0,5/−0,7 pt (p. 12) avec l'écart 0,2 pt de 2022.
- Désaccords possibles : titre « Monetary poverty and income inequality » (le Gini y est) ; section 6 dans ce
  chapitre ou dans le volume Prestations (choix : ici, car le chiffre est de l'INE et couvre trois programmes).
- Risques : la figure 2022-2025 (quatre points) peut suggérer une tendance longue ; le tableau ancienne
  pondération posé à côté invite au raccord visuel — légende et note le refusent ; le contrefactuel peut être
  lu comme un effet causal du seul programme cité dans un autre chapitre.
