# Fiche de plan — volume « The labour market » (`marche_travail`)

Rôle : architecte. Plans : `marche_travail-emploi-plan.yml` (→ `site/en/marche_travail/_emploi.qmd`),
`marche_travail-salaire_minimum-plan.yml` (→ `site/en/marche_travail/_salaire_minimum.qmd`). Matière :
`marche_travail-note.md` (seule source des faits ; V / V-relais / NV / indécidable). PDF MTESS :
`corpus/mtess/` (PROVENANCE.md). Contrôle : `ppg-scaffold` passe sans avertissement sur les deux plans
(emploi : 18 emplacements de prose, sans dispositif ; SML : 32 emplacements, 6 blocs engendrés, avec une
**maquette** de dispositif hors dépôt, `/tmp/plantest-mt/dispositifs/salaire_minimum.yml`, non versée).
Édition en ; plans es dérivés après traduction. **Règle d'entrée** : V au premier plan ; V-relais (presse,
Wikipédia, impuestospy, extraits de moteur) ne porte seul aucun fait publié (r. 2) ; NV et indécidable en TODO.

## 1. Le volume : deux chapitres, ordre et index

| Fichier | Titre | Type | Ancre |
|---|---|---|---|
| `index.qmd` | Overview | présentation (r. 34) | `sec-marche-travail-presentation` |
| `_emploi.qmd` | Employment and informality: what the surveys measure | **cadre** (r. 32) | `sec-emploi` |
| `_salaire_minimum.qmd` | The legal minimum wage (salario mínimo legal) | **dispositif** | `sec-sml` |
| `_glossaire.qmd` | annexe | — | — |

**Pourquoi deux, dans cet ordre** : deux objets sans épine commune — un dispositif de droit (le SML :
textes, décrets, montants) et des notions statistiques sans texte (emploi, chômage, informalité). Le
cadre vient en tête (r. 32) : le chapitre SML s'appuie sur ses définitions (salarié, informel au sens du
MTESS ≠ INE). Pas de troisième chapitre : les minima différenciés et le travail domestique sont des
secondaires du SML ; les cotisants IPS ont leur domicile dans Contributions.

**Index (r. 34), pour le rédacteur** : objet en un paragraphe ; carte des dispositifs (une ligne : SML |
Código del Trabajo art. 255, rédaction Ley 5764/2016 | révision annuelle au 1er juillet par décret |
@sec-sml) ; figure « Ce que pèse… » sans objet (le SML ne coûte rien au budget) → la remplacer par la
figure du SML nominal (renvoi) ou s'en passer ; plan commenté ; encadré « Two families of figures, kept
apart » (enquête / registres) ; « Related topics » : cotisations IPS → Contributions ; pension universelle
(25 % du SML) → Social benefits ; IRP (seuils en SML) → Taxation ; pauvreté → The framework.
À reporter dans `structure-en.yml` (`chapitres:` de `marche_travail`) quand le rédacteur crée les fichiers.

## 2. Frontières

- **SML — cœur** : le SML des « actividades diversas no especificadas » du secteur privé, sa règle de
  révision (art. 255) et ses décrets annuels : sans lui, aucun minimum n'existe (les autres en dérivent).
- **Secondaires** (2) : (a) **travail domestique** — un public, un texte propre (Ley 5407/2015 ; Ley
  6338/2019 art. 10), une rupture à lui ; (b) **minima différenciés par activité** (> 90, Res. MTESS) —
  le cœur vu par une profession : la règle reste dans les réformes, la liste en section. Hors dispositif :
  « le SML comme unité ailleurs » (section `autre`, renvois seulement, r. 31).
- **Emploi** : notions et niveaux ; aucune politique de l'emploi n'est dans la note (pas de section).
- Autre lecture défendable : domestiques comme simple étape (un paramètre — le taux de 60 % → 100 %) ;
  retenue comme secondaire parce que c'est un public défini par sa propre loi.

## 3. Sections

**SML** (`sec-sml`)

| § | Section (type) | Premier plan | Replié |
|---|---|---|---|
| 1 | Overview (`en_bref`) | tableau « loi fondatrice et principales étapes » (bloc `reformes`) ; 4 points | — |
| 2 | Before 2016 (`mise_en_place`) | antécédent Código 1993 nommé ; cumuls MTESS 2008-2013 / 2014-2018 | — (années précises : TODO) |
| 3 | How the minimum wage is set (`calcul`) | chaîne art. 255 → décret 1-7 ; formule S_t = S_{t-1}(1+r_t) ; `tbl-sml-montants` (mensuel, jornal) | — |
| 4 | The 2016 law and the annual adjustments (`reformes`) | sous-sections 2016 et 2017-2026 | registre « Legal minimum wage: laws and decrees date by date, with their scope, 1993-2026 » |
| 5 | On 1 July 2026 and the wage earners it reaches (`etat_du_droit`) | état du droit ; tableau court couverture EPHC 2023 | — |
| 6 | Domestic workers (`secondaire`) | art. 10 (Ley 6338) cité ; 6,2 % autour du SML | registre « Domestic workers: minimum-wage texts date by date, 2015-2019 » |
| 7 | Minimum wages differentiated by activity (`secondaire`) | > 90 minima, même indexation | liste : après lecture d'une Res. MTESS |
| 8 | The minimum wage as a unit in other schemes (`autre`) | tableau court renvois (#sec-pension-universal, #sec-ipsa-voluntarios, #sec-irp) | — |
| 9 | Over the long period (`autre`) | `fig-sml-nominal` ; sous-section SML / salaire moyen | — |

Pas de rendement ni de comptes (aucune dépense ni recette). `date_etat` 2026-07-01 (dernier décret V) ;
les chapitres IRP et pension citent le SML au 1-1-2026 (2 899 048) — les deux valeurs figurent au tableau.

**Emploi** (`sec-emploi`) : Overview (encadré des familles) → Measuring employment (définitions EPHC) →
Employment, unemployment and underemployment (`fig-emploi-chomage` ; tableau court T4 2024/T4 2025) →
Informality: three measures (`fig-emploi-informalite` ; tableau par sexe, âge, revenu en SML) → Wage
earners and contributions (renvoi @sec-ips-aportes ; aucun ratio registres/enquête) → Over the long period
(une phrase). Aucune réforme marquée ; `base_legislative: false`.

## 4. Ruptures et classement des textes (à porter dans `dispositifs/salaire_minimum.yml`)

**Cœur : une seule rupture lue** → tableau « loi fondatrice et principales étapes » (r. 15), aucune étape promue.

| Date | Texte et article | Ce que la loi cherche | Avant → après |
|---|---|---|---|
| 29-11-2016 (publ.) | Ley 5764/2016, art. 1 (art. 255 nouveau), art. 2 (abroge l'art. 256) | intitulé seul (« modifica el artículo 255 … y deroga el artículo 256 ») ; objet non relevé | révisions discrétionnaires, irrégulières → révision annuelle sur l'IPC de juin, proposition du CONASAM, réunion extraordinaire possible |

Contexte : IP 28-11-2016 (le ministre), seule pièce ; exposé des motifs non lu. Antécédent : Código 1993.

**Secondaire domestique : une rupture** — Ley 6338/2019, art. 10 (V) : « un minimum propre » → 100 % du SML
général, au prorata (ce que la loi cherche : intitulé seul). Ley 5407/2015 : ligne signalée (en-tête V,
art. 10 non lu dans cette note).

| Texte | Portée | Lecture |
|---|---|---|
| Ley 213/1993 (Código), arts. 255-256 d'origine | antécédent, ligne signalée | **texte non lu** |
| Res. MTESS 84/2014 (mars 2014) | ajustement | **relais seul** (impuestospy) ; décret NV |
| Décret de nov. 2016 | étape de `sml-2016` (première application) | **non identifié** ; montant V (Oficio) |
| Ley 5764/2016 | **rupture** `sml-2016` | V |
| Décret de juil. 2017 ; Res. MTESS 438/17, 440/17 | ajustement | décret NV ; Res. par relais |
| Decreto 9088/2018 | ajustement | **intitulé seul** (catalogue Gaceta) |
| Decreto 2046/2019 | ajustement | intitulé + extrait art. 1 |
| (2020 : aucun décret) | — | V-relais ; à confirmer sur l'Oficio |
| Decreto 5561/2021 ; 5562/2021 | ajustement ; ajustement (rectification) | **intitulés seuls** ; objet du 5562 NV |
| Decreto 7270/2022 | ajustement (11,4 %) | intitulé (Gaceta) + art. 1 sur relais |
| Decreto 9584/2023 | ajustement | **intitulé seul** ; montant V-relais |
| Decreto 1909/2024 ; Res. MTESS 507/2024 | ajustement | **presse/MTESS seulement**, absent du catalogue Gaceta |
| Decreto 4122/2025 art. 2 | ajustement | V |
| Decreto 6225/2026 art. 2 | ajustement | V |
| Ley 5407/2015 | ligne signalée, régime `domestico` | en-tête V ; art. 10 NV |
| Ley 6338/2019 | **rupture** régime `domestico` | V |
| Ley 5115/2013 mod. Ley 6320/2019, art. 4 n° 15 | hors épine (compétence MTESS) | V (Gaceta n° 116, 21-06-2019, p. 7 ; lot V) |
| Ley 7322/2024 ; Ley 4933/2013 ; Ley 7609/2025 art. 157 | hors sujet (domicile ailleurs ; renvois) | — |

## 5. Figures et tableaux (aucune série au cache)

| Label | Série | Pièce | Famille | État |
|---|---|---|---|---|
| `fig-sml-nominal` | `py-sml` (mensuel, mars 2014 → juil. 2026, G. courants), réforme 2016 marquée | Oficio MTESS ; Decretos 4122, 6225 | textes/administrative | **faisable** après versement ; 2014, 2023, 2024 à marquer V-relais ou à exclure |
| (constante) | `py-sml-constant` | IPC INE/BCP | — | **à documenter d'abord** (IPC absent du dépôt) |
| `tbl-sml-montants` | paramètres `sml_mensual`, `sml_jornal` du dispositif | idem | textes | faisable dès le dispositif créé |
| (tableau court) | couverture EPHC 2023 par secteur | RT n° 2 p. 4-6 | enquête | faisable (saisie) |
| (sous-section) | `py-sml-salaire-moyen-ratio` | RT n° 2 fig. 6 | enquête | **après travail de données** (lisibilité du graphique) |
| `fig-emploi-chomage` | `py-ine-ephc-tasa-desocupacion` (+ `-tasa-ocupacion`, `-subocupacion`) | tableur EPHC 22-I à 25-III (drive openfisca-paraguay) ; notices INE | enquête | **à documenter d'abord** (tableur non dépouillé) |
| `fig-emploi-informalite` | `py-ine-informalidad-no-agropecuaria-anual` (2022, 2025) | INE « Ocupación informal 2022 y 2025 » | enquête | **à documenter** (valeur 2022 non lue) |

Aucune grandeur en % du PIB ; pas d'annexe PIB requise.

## 6. Ce qui ne peut pas entrer (points NV / relais)

Valeurs T3 2025 et T3 2026 (chômage 4,1 %, informalité trimestrielle 56,8 %, occupés, sous-emploi) ;
« 61,1 % » d'EFE ; informalité des jeunes (MTESS) ; ILOSTAT ; série du SML avant 2014 (Wikipédia) ;
années précises 2009-2011 et 2015 ; décrets de 2014, 2016, 2017, 1909/2024 ; objet du Decreto 5562/2021 ;
art. 10 d'origine de la Ley 5407 ; part des domestiques sous le SML (fig. 4) ; débat « ajustement > IPC »
(Última Hora) ; plancher IPS = SML pour les salariés ; 40 % du SML (Ley 7609) ; composition du CONASAM ;
règle jornal = mensuel/26 comme règle de droit ; SML des fonctionnaires.

## 7. Questions, désaccords, risques

- **Divergence à trancher** : le chapitre IPS publie « 60 % du SML » pour l'art. 10 d'origine de la Ley
  5407 (`@ley5407_2015`) ; la note marche_travail le donne NV. Si le 60 % est lu, il devient l'« avant »
  de la rupture de 2019 ; sinon le chapitre IPS cite un fait non vérifié.
- **Chiffre suspect** : note § 3, « 41,5 % des salariés ne sont pas informels » — le complément de 58,3 %
  est 41,7 % ; 41,5 % est la part des salariés sous le SML. À relire sur le RT n° 2.
- Désaccords possibles : domestiques secondaire ou étape ; `date_etat` 2026-07-01 (au lieu du 1-1-2026 des
  autres volumes) ; emploi en tête ou après le SML.
- Risques : le registre replié peut masquer que la plupart des décrets ne sont connus que par l'intitulé
  (la portée doit le dire ligne par ligne) ; la formule S_t = S_{t-1}(1+r_t) peut être lue comme
  « r = inflation » ; l'en_bref emploi peut mêler les trois mesures d'informalité ; avec un seul trimestre
  INE lu, le chapitre emploi risque le « chiffre isolé » (r. 8) tant que le tableur EPHC n'est pas versé.

## 8. Reports et lacunes (lignes proposées pour `backlog.md`, chantiers parallèles)

- [ ] Créer `dispositifs/salaire_minimum.yml` (régimes general, domestico, diferenciados ; paramètres
      sml_mensual, sml_jornal) d'après § 4 ; ids `sml-2016`, `dom-2019`.
- [ ] Verser `py-sml`, `py-sml-jornal` ; IPC pour `py-sml-constant` ; EPHC trimestrielle (`py-ine-ephc-*`)
      depuis le tableur du drive ; informalité INE 2022/2025.
- [ ] Documentaliste : art. 10 d'origine Ley 5407 (divergence IPS) ; 41,5/41,7 % ; décrets 2016, 2017,
      1909/2024, objet du 5562/2021 ; textes des décrets 2018-2023 ; Código 1993 arts. 255-256 ; exposé des
      motifs Ley 5764 ; CONASAM ; Res. MTESS 507/2024 ; définitions EPHC ; notice INE 3102 ; PDF
      « Ocupación informal 2022 y 2025 » ; IPC de juin 2017-2026.
- [ ] Terminologue : #g-sml existe (Contributions) ; créer jornal mínimo, CONASAM, actividades diversas,
      escalafonado, EPHC, fuerza de trabajo, desocupación, subocupación, ocupación informal.
