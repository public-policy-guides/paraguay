# Fiche de plan — volume « Social benefits » : pension universelle et Tekoporã

Rôle : architecte. Plans : `prestations-pension_universal-plan.yml` (→
`site/en/prestations_sociales/_pension_universal.qmd`, dispositif `dispositifs/pension_universal.yml`)
et `prestations-tekopora-plan.yml` (→ `_tekopora.qmd`, `dispositifs/tekopora.yml`). Matière :
`prestations-note.md` (V / V-off / NV) ; aucun dispositif, série ni chapitre existant. Contrôle :
`socle-squelette` passe sans avertissement sur les deux plans, avec une **maquette** hors dépôt
(`/tmp/plantest-prest/dispositifs/`, non versée) qui porte le classement du § 4. Une seule langue
(en) ; es par traduction. `date_etat` = 1-1-2026, comme le volume fiscalité.

## 1. Index du volume (orientation, pour `site/en/prestations_sociales/index.qmd`)

> This volume covers Paraguay's two main non-contributory cash benefits: the universal pension for
> persons over 65 (Ley 7322/2024), whose amount may not fall below a quarter of the legal minimum
> wage, and Tekoporã, the conditional cash transfer to poor families regulated by Ley 4087/2011.
> In 2025 they made up 5.6 % and 1.9 % of the income of the poorest fifth of households (INE,
> EPHC 2025). School meals (Hambre Cero) and the social electricity tariff will have their own
> chapters; monetary poverty is described in [volume cadre ou prestations : § 7].

(Les deux parts sont V, cuadro 4 p. 20 ; le rédacteur garde la mention de la famille de chiffres.)

## 2. Frontières

- **Pension universelle — cœur** : l'allocation mensuelle des plus de 65 ans, ses exclusions
  (art. 12), son plancher (25 % du SML, art. 3), son incorporation graduelle et son fonds
  (arts. 5-9). Sans eux, pas de dispositif. **Secondaires** (2) : accès anticipé (60 ans handicap
  sévère, 55 ans communautés indigènes ; arts. 3, 6) — il aménage le cœur pour deux publics ;
  avantages de l'art. 16 (demi-tarif, accès préférentiel), indépendants de la pension. Autre lecture
  défendable : l'accès anticipé dans le calcul (même article que l'âge général) ; retenu à part
  parce qu'il change aussi l'ordre d'incorporation (art. 6) et qu'un public distinct le porte.
- **Tekoporã — cœur** : bon alimentaire + montants par participant, sous conditions (Ley 4087,
  arts. 1, 4) ; le handicap sévère est une composante du barème, donc au cœur. **Secondaire** (1) :
  familles indigènes (montant unique, autre règle).
- **Hors chapitres** : Hambre Cero (Ley 7264/2024), tarifa social ANDE (Ley 3480/2008), pension
  d'invalidité (Ley 7453/2025, NV) : chapitres futurs, rien avant lecture. Pensions graciables et
  vétérans : hors périmètre.
- **Volume** : la pension universelle pourrait aller au volume « Pensions » (pilier non
  contributif). **Recommandation** : la garder ici (allocation sous condition de ressources
  implicite, gérée par le MDS, exclusive d'une retraite, art. 12) et la citer depuis l'index du
  volume Pensions.

## 3. Ruptures

Chacun des deux chapitres n'a qu'**une rupture lue** : on ne promeut aucune étape ; le tableau est
« loi fondatrice et principales étapes » (r. 15), avec les textes non lus en lignes signalées.

| Dispositif | Date | Texte et article | Ce que la loi cherche (ses mots) | Avant → après |
|---|---|---|---|---|
| Pension | 28-10-2024 | Ley 7322/2024, arts. 3-19 (V) | intitulé : « establece la pensión universal para las personas adultas mayores y dispone beneficios de acceso e inclusión » | régime de la Ley 3728/2009 et modifications (non lu) → pension ≥ 25 % SML pour les plus de 65 ans sous exclusions, fonds propre, ≥ 30 000 entrées/an |
| Tekoporã | 23-05-2011 | Ley 4087/2011, arts. 1-7 (V) | intitulé : « De regulación de transferencias monetarias condicionadas » | programme sous décret (2005- selon CEPAL ; Decreto 1928/2009 non lu) → transferts en argent réglés par la loi, conditions (art. 4), registre (art. 7) |

Contexte : aucune source de l'époque réunie (TODO dans les deux plans). Désaccords prévisibles :
(a) si la Ley 3728/2009 est lue, elle devient la rupture fondatrice (nouveau dispositif : pension
non contributive des pauvres) et 2024 la seconde (nouveau public : universalité sous exclusions ;
nouveau financeur : fonds alimenté par la DNIT) ; la Ley 6381/2020 (inscription automatique) serait
une étape de 2009 ; la Ley 7232/2024 (changement de ministère) une étape institutionnelle, pas une
rupture (ni public, ni objet, ni financeur nouveau) ; (b) Ley 4087/2011 : rupture (le transfert
devient une prestation légale) **ou** étape d'un programme né en 2005 — retenue rupture faute de
texte antérieur lu ; si le Decreto 1928/2009 (ou le texte de 2005) est lu, il devient la
fondation et 2011 la mise en loi.

## 4. Classement des textes (à porter dans les dispositifs)

**`dispositifs/pension_universal.yml`** (régimes `general`, `acceso_anticipado`, `beneficios`)

| Texte | Portée | Lecture |
|---|---|---|
| Ley 3728/2009 | ligne signalée (id `pu-2009`), pas de rupture | **intitulé seul** (vLex, NV) ; abrogation V (art. 19) |
| Leyes 5371/2014, 5483/2015, 6381/2020, 6795/2021 | ajustements (6381 : étape de `pu-2009` après lecture) | existence V (art. 19) ; contenu NV |
| Ley 7232/2024 + Decreto 1675/2024 | ligne signalée (institutionnelle) | **intitulé seul** ; abrogation du 1675 V (Decreto 3139 art. 16) |
| Ley 7322/2024 | **rupture** `pu-2024` (`general`) | V |
| Decreto 2519/2024 (objection partielle) | texte de la procédure de `pu-2024` (champ `textes`), pas d'étape | NV (contenu) |
| Decreto 3139/2024 | étape de `pu-2024` | V (copie MDS OCR ; art. 4-8, 11-12, 14 non relus) |
| Ley 7322 arts. 3, 6 (60/55 ans) | étape de `pu-2024`, `acceso_anticipado` | V |
| Ley 7322 art. 16 | étape de `pu-2024`, `beneficios` | V |
| Ley 7453/2025 | hors sujet (autre dispositif) | NV |

Paramètres (valeurs d'après la Ley 7322, date 2024-10-28, **`regime: general`** ou `etapes:
{"2024-10-28": "pu-2024"}` obligatoire : trois étapes commencent ce jour-là, sinon la ligne Source
cite l'art. 16 — constaté sur la maquette) : `pu_edad` 65 ; `pu_edad_discapacidad` 60 et
`pu_edad_indigena` 55 (`acceso_anticipado`) ; `pu_monto_minimo_sml` 0,25 (`unite: "%"`) ;
`pu_incorporacion_minima` 30 000 ; `pu_ganado_max` 30 ; résidence (5 et 30 ans) en prose.
**Aucun montant en guaraníes** au dispositif avant le texte qui le fixe (TODO PREST-PAM-MONTANT).

**`dispositifs/tekopora.yml`** (régimes `general`, `indigena`)

| Texte | Portée | Lecture |
|---|---|---|
| Programme 2005 ; Decreto 1928/2009 | ligne signalée (antécédent) | V-off (CEPAL, date seule) ; décret NV |
| Ley 4087/2011 | **rupture** `tek-2011` | V (arts. 1-7) |
| Ley 6137/2018 (SAS → MDS) | ligne signalée (institutionnelle) | intitulé seul |
| Hausse de 25 % (2023, Tekoporã Mbarete) | ajustement | **NV** (annonce de l'Exécutif, pas de texte) |
| Res. MDS 433/2024 (manuel opératoire) | étape de `tek-2011` | **intitulé seul** |
| Leyes 5189/2014, 5282/2014, 7089/2023 | à classer (citées par le MDS) | objets non lus |

Paramètres : `tek_bono_alimentario` 112 500, `tek_participante` 50 000,
`tek_discapacidad_severa` 187 500 (`general`) ; `tek_indigena` 281 250 (`indigena`) ; limites
de nombre (4 enfants ; 1 + 1 + 1 ; 2 handicaps sévères) en prose. Source V-off (page MDS) ; **date
d'effet non établie** : la maquette met 2023-09-01 (NV) et le bloc « valeurs » affiche « since
2023 » — le dispositif réel doit soit attendre le texte de 2023, soit marquer l'étape `annonce` et
la prose dater les montants par la consultation (18-12-2026). Valeurs 2020 (CEPAL) : non saisies
tant que leur date d'effet n'est pas connue.

## 5. Sections, premier plan et replié

Les deux chapitres suivent le plan type : Overview (tableau loi fondatrice et étapes) → Origins →
Who receives…, and how much (chaîne, formule, valeurs ; replié : registre des conditions) →
réforme / étapes (registre daté replié, ancres `#r-`) → état du droit au 1-1-2026 (non replié) →
sections secondaires (registre filtré par régime) → Cost, beneficiaries and weight in household
income (sous-sections par famille : budget — TODO ; enquête INE — V). Pas de « Dans les comptes ».
Le registre de la pension couvre 2009-2026 ; celui de Tekoporã 2005-2026. Pas de chronologie par
élément du cœur : chaque paramètre n'a qu'un état lu.

## 6. Figures et tableaux

| Objet | Série / source | État |
|---|---|---|
| Conditions et plancher de la pension (`tbl-pu-parametros`) | Ley 7322 | **faisable** (dispositif) |
| Plancher en guaraníes : 25 % × SML, courants et constants, 2024-2026 | SML lu au 1-1-2026 (Decreto 4122/2025) et au 1-7-2026 (Decreto 6225/2026) ; SML 2009-2025 | **après données** : série `py-sml` au cache, déflateur IPC (module unique) ; réforme à marquer : 2024 ; valeur dite « calculée, non observée » |
| Montants Tekoporã (valeurs) | page MDS (V-off) | faisable ; tableau 2020 → actuel **après lecture du texte de 2023** |
| Parts dans le revenu des ménages (Adulto Mayor, Tekoporã, déjeuner scolaire ; total, Q1) 2025 | INE EPHC 2025 cuadro 4 | **faisable** (tableau court, une année) ; série 2022-2025 à documenter |
| Bénéficiaires de la pension / familles Tekoporã | MDS primaire, CEPAL bpsnc | à documenter d'abord (famille administrative) |
| Dépense des deux programmes, courants, constants, % dépense de l'État puis % PIB (base 2014) | MEF (PGN, IFP) | à documenter d'abord (PREST-MEF-1) ; réformes 2011, 2024 à marquer |

## 7. Pauvreté monétaire INE : où la mettre (arbitrage)

- **A.** Chapitre « Poverty and transfers » dans ce volume : rapproche transferts et pauvreté, mais
  la pauvreté n'est pas un dispositif (plan type inapplicable) et l'INE n'y isole pas l'effet des
  transferts (contrefactuel 19,9 / 4,8 : MICROPAR, NV).
- **B. (recommandé)** Chapitre « Monetary poverty » du volume **cadre** : lignes de pauvreté
  2022-2025 (cuadro 1), taux 2022-2025 (16,0 % ; extrême 2,4 % en 2025 ; 19,6 % en 2024 révisé),
  rupture de série 2025 (pondérations Censo 2022, déjeuner scolaire), population de référence ;
  famille « étude statistique ». Les chapitres de prestations n'en gardent que les parts du
  cuadro 4 et un renvoi. Plan à faire par une passe dédiée (sections de type `autre`, sans
  dispositif) après l'arbitrage.
- **C.** Volume marché du travail (même enquête EPHC) : cohérent pour la source, pas pour l'objet.

## 8. Écarts MICROPAR à ne pas reprendre

« 25 % du SML de juillet de l'année précédente » (pratique, pas norme) ; Tekoporã mensuel (MDS :
bimestriel) ; handicap sévère « un par famille » (MDS : jusqu'à deux) ; handicap léger omis ;
plafond 500 000 ; 72 mensualités ; contrefactuel INE 19,9 / 4,8 ; « 350 000 » bénéficiaires ;
montants 2024-2025 et 2027 de la pension ; crédits 408 / 564 M USD et Gs 553 891 M.

## 9. Glossaire (ancres proposées)

`#g-pension-universal`, `#g-pension-alimentaria`, `#g-asignacion-mensual`, `#g-tmc`,
`#g-corresponsabilidades`, `#g-icv` (après lecture du manuel), `#g-mds`, `#g-sml` (si absent).

## 10. Questions au documentaliste, risques

- **Bloquants** (NV) : Ley 3728/2009 (décide la rupture fondatrice) ; texte fixant le montant payé
  de la pension ; Decreto 2519/2024 ; texte de la hausse de 2023 et Res. MDS 433/2024 (date d'effet
  et plafond de Tekoporã ; mensuel ou par paiement) ; Decreto 1928/2009 ; sources primaires des
  bénéficiaires et des dépenses (MDS, MEF).
- Risques du repli : le registre des exclusions (art. 12) commande qui est payé — la prose dit
  qu'elles écartent toute personne ayant une retraite ou cotisant ; « universal » sans la
  gradualité (art. 6) laisserait croire à un droit servi dès 65 ans ; un montant Tekoporã daté de
  2023 sans texte figerait une date NV.
