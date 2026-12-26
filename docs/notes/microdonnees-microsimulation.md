# Microdonnées du Paraguay et microsimulation — inventaire et lacunes (INF-13, 25-12-2026)

Emplacement depuis le 25-12-2026 : `~/data/paraguay/` (microdonnées, lecture seule, `~/data/MANIFEST.yml`), sorties de
`~/data/policy-guides-sources/paraguay/corpus/` (copie, SHA256 des 11 fichiers contrôlés, original retiré ; empreintes
dans `~/data/paraguay/PROVENANCE.md`). `raw_data.ini [paraguay] ehpc` pointe sur `~/data/paraguay/ephc/…xlsx`.
Les publications INE de l'EPHC annuelle (PDF pauvreté, inégalités, adultes âgés) restent des **sources** dans
`corpus/ephc-annuelle/doc/` : elles ne sont pas des microdonnées et `releve_pauvrete.py` / `releve_inegalites.py` les lisent.

Inventaire : script de lecture seule (en-têtes, libellés Stata, un trimestre lu en entier), sous MemoryMax=8G.
Lecture des variables : libellés Stata pour l'EIGCV ; pour l'EPHC, `definicion de variables de la EPHC.docx` (ne
définit pas les variables E01) et profil empirique (statut **NV** quand il n'y a que lui).

## 1. EIGCV 2011-12 (`eigcv-2011-12/`)

Encuesta de Ingresos y Gastos y de Condiciones de Vida, INE (copies Wayback du 18-12-2026, voir `ephc-annuelle-note.md`).

| fichier | dimensions | contenu utile |
|---|---|---|
| `Datos_de_la_vivienda_y_del_Hogar_reg01.dta` | 5 417 ménages × 128 | logement ; loyer payé et imputé (`iv19`, `iv21`) ; impôt immobilier (`v23g`, `iv23`) ; autoconsommation (`v28m3t`) ; `fex` |
| `Datos_de_la_poblacion_reg02t.dta` | 21 130 personnes × 263 | démographie, emploi, cotisation à une caisse (`b10`, `c07`), assurance santé et voie d'accès à l'IPS (`s01`, `s02`) ; revenus mensuels par source `d0101`-`d0111` (emploi principal, secondaire, autres, loyers, intérêts, aide familiale du pays et de l'étranger, **jubilación** `d0108`, **pensión** `d0109`, divorce, autres), versions déflatées `dd01xx` ; revenus exceptionnels sur 12 mois `dd02xx` ; `fex` |
| `Gastos_a_nivel_de_hogar_sumaria_hogar.dta` | 5 417 ménages × 105 | **revenu disponible** `ingrem` (et sans valeur locative `ingrem1`), revenu par tête `ipcm`, déflaté spatialement `ipcmdefg` ; **dépense** totale (`gastotal_ce`, `_se`), alimentaire / non alimentaire, 12 divisions COICOP × mode d'acquisition (`div<k>1hd` achat, `2hd` autoconsommation, `3hd` transferts, `4hd`, `ex` exclus ; santé couverte par l'assurance `div6cs`, loyer imputé `div4ai`) ; calories et protéines ; `fex`, `facpob` |

Dictionnaires (`reg01.pdf`, `REG02t.pdf`, `diccionario_sumaria_hogar_.pdf`) et méthodologie présents.
Non récupérés : `Agregado_a_nivel_de_transaccion_agregado.dta` (dépense par produit), questionnaires (4 PDF).
Aucune variable de pauvreté (`pobre*`) ni ligne de pauvreté dans les fichiers.

## 2. EPHC trimestrielle 2022-T1 à 2025-T3 (`ephc/3 EPHC_22-I to 25-III.xlsx`)

Un tableur transmis par Ernesto Rodríguez (pas une diffusion INE) : 15 feuilles `22-I` … `25-III`, une ligne par
**personne** (13 200 à 17 400 par trimestre ; T4 plus grands : 22-IV 17 380, 24-IV 16 383), plus une feuille
parasite `Hoja16` (15 lignes, en-tête décalé, à ignorer). 157 variables (143 en 25-III).
En 24-IV : 16 382 personnes, 4 911 ménages (`COD_HOGAR`), somme des poids 5 949 831.

- Identifiants et plan : `UPM`, `NVIVI`, `NHOGA`, `COD_HOGAR`, `TRIMESTRE`, `RONDA`, `ANIO`, `AREA`, `ESTGEO`, `L02`.
- Démographie : âge `P02`, lien au chef `P03`, sexe `P06`, état matrimonial `P09`, années d'études `añoest`.
- Emploi (sections A à D) : activité, chômage, profession et branche (`B01REC`, `B02REC`, `A13REC`, `A14REC`),
  heures, **cotisation à une caisse de retraite** `B10`, **régime** `B11`, congés payés `B13`, contrat `B26`,
  **RUC de l'établissement** `B28`, emploi secondaire (`C…`, cotisation `C07`), sous-emploi (`D…`), `Informalidad`,
  agrégats `CATE_PEA`, `RAMA_PEA`, `PEAD`, `PEAA`.
- Poids : `fex.2022` (`FEX.2022` en 25-III) — projection de population 2022, donc a priori **antérieure** au
  « factor revisión 2025 » des publications 2026 (NV : à confirmer avec Ernesto ou l'INE).
- Revenus mensuels par source, imputés (`IM`) et déflatés (`DE`) : `E01AIMDE` à `E01MDE`, `E01KJDE`.
  **Absents en 25-III.** Libellés non fournis ; lecture **probable (NV)** par le profil de 24-IV, dans l'ordre de
  l'EIGCV (`d0101`…) :

| variable | non nuls (tous / 65 ans + / chefs) | médiane (G) | lecture probable |
|---|---|---|---|
| `E01AIMDE` | 46,9 % / 35,6 % / 74,4 % | 2 400 000 | emploi principal |
| `E01BIMDE` | 5,8 % | 997 758 | emploi secondaire |
| `E01CIMDE` | 0,5 % | 923 879 | autres emplois |
| `E01DDE` | 1,3 % / 3,6 % | 1 300 000 | loyers |
| `E01EDE` | 0,1 % | 1 123 598 | intérêts, dividendes |
| `E01FDE` | 4,8 % / 15,3 % | 500 000 | aide familiale du pays |
| `E01GDE` | 1,6 % | 500 000 | aide familiale de l'étranger |
| `E01HDE` | 2,0 % / 11,1 % | 3 492 152 | **retraite contributive** (jubilación) |
| `E01IDE` | 2,3 % / 0,2 % | 200 000 | transfert aux ménages d'âge actif : **Tekoporã ?** |
| `E01JDE` | 0,4 % / 2,6 % | 1 500 000 | pension (survie, divorce ?) |
| `E01KDE` | 5,8 % / **53,7 %** | 650 000 | **pension universelle des adultes âgés** (≈ 25 % du SML 2024) |
| `E01LDE` | 0 | — | vide en 24-IV |
| `E01MDE` | 1,1 % | 641 667 | autres |
| `E01KJDE` | 2,7 % | 79 821 | autres revenus agricoles affectés au chef (comme `e01kjde` de l'EIGCV) |

(La note `openfisca-paraguay-data/EPHC_survey_analysis.md`, non versionnée, lit `E01HDE` comme « revenu total du
ménage » et `E01JDE` comme « revenu par tête » : le profil ci-dessus l'infirme.)

Pas de dépense, pas de revenu du ménage agrégé (INGREFAM), pas d'indicateur ni de ligne de pauvreté.

## 3. Ce que la microsimulation demande, et ce qui couvre

| besoin (modèle openfisca-paraguay) | EPHC trimestrielle | EIGCV 2011-12 |
|---|---|---|
| Salaires, statut, formalité → cotisations IPS (9 % / 16,5 %) | oui (`E01AIMDE`, `B10`, `B11`, `B28`) ; brut ou net à établir | oui (`d0101`, `b10`, `s02`) |
| IRP (revenus personnels > 80 M/an) | revenus d'activité et du capital par source ; queue haute mal couverte (enquête) | idem, 2011-12 (avant la perception 2012) |
| Pension universelle, Tekoporã | probables `E01KDE`, `E01IDE` (NV) | `d0109` (pensión), Tekoporã non isolé |
| Retraites contributives | `E01HDE` (probable) ; caisse non identifiée | `d0108` |
| IVA (10 % / 5 %) | **non** (pas de dépense) | dépense par division COICOP et mode d'acquisition ; produits seulement avec le fichier Agregado (non récupéré) |
| Pauvreté (lignes INE, FACPOB) | lignes publiées (cuadro 1), revenu du ménage à reconstruire | `ingrem`, `ipcm` ; lignes 2011-12 à chercher |
| Poids | `fex.2022` (ancienne projection ?) | `fex`, `facpob` |

## 4. Lacunes et reports

1. **EPHC annuelle « factor revisión 2025 »** (REG01, REG02, INGREFAM, dictionnaires 2024-2025) : base naturelle
   d'un modèle (revenu du ménage, poids révisés, contrôle des 16,0 % de pauvreté) ; non obtenue (ine.gov.py
   injoignable ; demande à Ernesto ou téléchargement depuis un autre réseau). MàJ 26-12 : la Wayback a REG01 2023-2025 et
   INGREFAM 2022 entiers, mais REG02 2022-2025 tronqués à 5 Mio (copies en attente, voir `enquetes-genealogie.md`).
2. **Dictionnaire des E01** de l'EPHC : les lectures du § 2 sont des inférences ; le dictionnaire de l'EPHC annuelle
   (`diccionario_INGREFAM_EPHC_ANUAL_<A>.doc`) les trancherait.
3. **Brut ou net** : les salaires déclarés sont-ils nets de la cotisation IPS ? À établir sur le questionnaire avant
   toute inversion net → brut.
4. **Dépense récente** : rien après 2011-12. Pour l'IVA, imputer à l'EPHC des coefficients budgétaires de l'EIGCV par
   décile de revenu (hypothèse de structure stable sur 13 ans, à dire) ; le fichier Agregado de l'EIGCV permettrait
   la ventilation 10 % / 5 % par produit.
5. **25-III sans revenus** et `Hoja16` parasite : le tableur ne vaut pas diffusion officielle ; préférer 24-IV (dernier
   T4 complet) en attendant l'annuelle.
6. **Données administratives de calage** (IPS : cotisants et masse salariale ; DNIT : IRP par tranche) : séries
   agrégées au guide (`data/series/securite-sociale.csv`, `_irp`), pas de microdonnées.
7. `openfisca-paraguay-data` : beaucoup de travail non commité (builder, survey_scenario, correspondances) ; son README
   pointe déjà sur `~/data/paraguay/ephc/`. Rien n'y a été modifié.
