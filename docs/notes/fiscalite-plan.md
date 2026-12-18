# Fiche de plan — volume « Taxation » : IRP et IVA

Rôle : architecte. Plans : `fiscalite-irp-plan.yml` (→ `site/en/fiscalite/_irp.qmd`),
`fiscalite-iva-plan.yml` (→ `site/en/fiscalite/_iva.qmd`). Matière : `fiscalite-irp-note.md`,
`fiscalite-iva-note.md` ; aucun dispositif, registre, série ni chapitre existant dans le dépôt.
Contrôle : `socle-squelette` passe sans avertissement sur les deux plans, avec une **maquette** de
dispositif hors dépôt (`/tmp/plantest/`, non versée) qui porte le classement du § 4. Une seule
langue (en) ; l'édition `es` suivra par traduction.

## 1. Index du volume (orientation, 3-5 lignes pour `site/en/fiscalite/index.qmd`)

> This volume covers the two taxes that the 2019 reform (Ley 6380/2019, in force 1 January 2020)
> placed at the centre of Paraguay's tax system on households: the personal income tax (IRP) and
> the value added tax (IVA). The IVA yields about half of the taxes collected by the tax
> administration; the IRP reaches only incomes above a high threshold. The business income tax
> (IRE), the dividend tax (IDU), excise taxes (ISC) and local taxes will have their own chapters.

(La phrase « about half » repose sur les parts V 2022-2025 du chapitre IVA ; le rédacteur la date
ou renvoie au tableau.)

## 2. Frontières

- **IRP — cœur** : l'impôt sur les revenus des services personnels (IRP-RSP : seuil, déductions,
  barème, arts. 62-70) et les dispositions communes (arts. 47-56). C'est la lignée lue
  (2012 → 2020) et ce qui fait l'impôt pour les ménages. **Secondaire** : l'IRP-RGC (arts. 57-61),
  catégorie liquidée à part (art. 53), taux unique, souvent libératoire, née en 2020. Autre lecture
  défendable : les deux catégories forment le cœur (art. 47 les pose ensemble) ; la revue tranche.
  L'IDU est renvoyé à son chapitre futur.
- **IVA — cœur** : l'impôt général sur ventes, services et importations, liquidé par débit −
  crédit au taux de 10 % (arts. 80-89, 90 g). **Secondaires** (4) : taux de 5 % ; exonérations et
  remboursement des exportateurs ; prestataires de services personnels (règles de crédit) ;
  services digitaux de l'étranger. Chacun peut changer sans toucher au mécanisme débit-crédit.

## 3. Ruptures et grandes réformes

**IRP — deux ruptures lues** (moins de trois : on ne promeut aucune étape).

| Date | Texte et article | Ce que la loi cherche | Avant → après |
|---|---|---|---|
| 2012 (date d'effet NV) | Ley 4673/2012, art. 1 (arts. 10-19 nouveaux de la Ley 2421) | intitulé : « modifica y amplía disposiciones de la creación del Impuesto a la Renta del Servicio de Carácter Personal » | impôt créé en 2004 (non lu) → impôt appliqué : rango no incidido 10 → 3 SMM, taux 8/10 %, 50 % des dividendes |
| 1-1-2020 | Ley 6380/2019, arts. 47-70 ; Decreto 2787/2019 art. 1 n° 4 | intitulé : « modernización y simplificación del sistema tributario nacional » | seuil en SMM décroissant → G 80 M fixe ; 8 ou 10 % → barème 8/9/10 % ; dividendes → IDU ; naissance IRP-RGC |

La Ley 2421/2004 (création) n'est connue que par l'intitulé de la Ley 4673 et par l'abrogation de
2020 : ligne au registre, signalée, **sans rupture**. Si le documentaliste la lit, elle devient la
rupture fondatrice et 2012 une étape (mise en application) — désaccord prévisible.

**IVA — trois ruptures** : 1992 (Ley 125/1991, art. 77, création ; mise en place) ; 2004 (Ley
2421/2004, art. 6 : naissance du taux de 5 % — « une réforme qui crée un dispositif est une grande
réforme ») ; 1-1-2020 (Ley 6380/2019, Libro II, refonte ; vigueur Decreto 3107 art. 4,
V-secondaire). Autre lecture de 2004 : simple étape (un paramètre de plus) ; retenue comme rupture
parce qu'elle crée la structure à deux taux toujours en vigueur. Réserves : 2004 lu sur Justia +
comparaison MEF (pas d'édition officielle), date de promulgation à confirmer ; objets non relevés
au-delà des intitulés (exposés des motifs non lus) ; contexte des trois réformes non réuni.

Ruptures propres aux secondaires : taux réduit (2004 ; extension 2020) ; services digitaux (2020) ;
prestataires (Decreto 8175/2022 : ajustement) ; exonérations (Ley 7067/2023 : étape).

## 4. Classement des textes (à porter dans `dispositifs/irp.yml` et `dispositifs/iva.yml`)

**IRP** (régimes `rsp`, `rgc`)

| Texte | Portée | Lecture |
|---|---|---|
| Ley 125/1991 | antécédent (hors dispositif ; contexte) | abrogation V, contenu NV |
| Ley 2421/2004, Cap. III | ligne signalée, pas de rupture | **intitulé seul** |
| Ley 4064/2010 | étape de 2012 ? | **abrogation seule** connue |
| Ley 4673/2012 | **rupture** (id `irp-2012`) | V |
| Decreto 9371/2012 ; vigueur 1-8-2012 | étape de `irp-2012` | NV |
| Decreto 6560/2016 | ajustement | NV |
| Ley 6380/2019 arts. 47-70, 153 | **rupture** (id `irp-2020`) | V |
| Decreto 2787/2019 | étape de `irp-2020` (vigueur) | V (texte relais) |
| Decreto 3184/2019 | étape de `irp-2020` (règlement ; régime `rsp` et `rgc`) | V (relais) |
| IRP-RGC, arts. 57-61 | étape de `irp-2020`, régime `rgc` | V |
| Decreto 3667/2020 | ajustement | NV |
| R.G. 69/2020 ; R.G. 35, 36, 38, 42/2020 | ajustements | intitulé seul / NV |
| Décrets modifiant l'Anexo 3184 (arts. 9, 31, 40, 54 ; 16, 50) | ajustements | NV, sans numéro |
| Ley 6535/2020 | **hors sujet** (Code pénal) | V |

**IVA** (régimes `general`, `tasa_reducida`, `exoneraciones`, `servicios_personales`, `digitales`)

| Texte | Portée | Lecture |
|---|---|---|
| Decreto-Ley 5/1952 | antécédent | abrogation V, contenu NV |
| Ley 125/1991 Libro III | **rupture** `iva-1992` | V |
| Passage 8 % → 10 % | étape de `iva-1992` | date NV |
| Ley 2421/2004 art. 6 | **rupture** `iva-2004` (régime `tasa_reducida`) | V (relais) |
| Ley 6380/2019 Libro II | **rupture** `iva-2020` | V |
| Decreto 3107/2019 | étape de `iva-2020` | V-secondaire |
| Services digitaux (arts. 81, 84, 97) | étape de `iva-2020`, `digitales` | V |
| Decreto 3667/2020 art. 3 | ajustement (`digitales`) | NV |
| Decretos 5584/2021, 6738/2022 | ajustements (`exoneraciones`) | V-secondaire (objet seul) |
| Decreto 8175/2022 | ajustement (`servicios_personales`) | V-secondaire |
| Ley 7067/2023 | étape de `iva-2020` (`exoneraciones`) | V |
| Decreto 6441/2021 (tourisme d'achats) | hors sujet | V-secondaire |
| « Ley 6494/2024 » | hors sujet (pas une loi IVA) | **intitulé seul** |
| Projets canasta (SILpy) | hors registre | NV |

## 5. Sections, premier plan et replié

**IRP** : Overview (tableau des ruptures engendré, 2-4 points) → Origins 2004-2019 (antécédent NV
dit comme tel ; 2012 détaillé ; rien de replié, renvoi au registre) → How the tax on
personal-service income is calculated (chaîne en 6 étapes, formule ; **barème art. 69 au premier
plan**, `tbl-irp-bareme` ; replié : « Deductible expenditure, dependants and non-deductible items:
articles 64-68… ») → The 2020 reform (avant → après en 5 points ; naissances groupées IRP-RGC, IDU ;
entre-temps 2020-2026 ; replié : « Personal income tax: texts date by date, with their scope,
2004-2026 », ancres `#r-`) → The IRP on 1 January 2026 (état du droit et valeurs, non replié) →
IRP-RGC (replié : types de revenus, bases, exonérations) → Revenue (TODO seul).
« Le cœur a ses registres » : chaque élément (seuil, taux, champ des dividendes) n'a que deux états
(2012, 2020) ; l'avant → après les dit en entier ; pas de chronologie par élément.

**IVA** : Overview → Origins: the 1991 tax reform → How the IVA is calculated (chaîne, formule,
tableau des taux `tbl-iva-tasas`) → Major reforms, 2004 and 2020 (une sous-section chacune ;
entre-temps 1992-2004, 2004-2019, 2020-2026 en une phrase ; replié : « IVA: texts date by date,
with their scope, 1991-2026 ») → The IVA on 1 January 2026 (liste du 5 % non repliée) → quatre
sections secondaires (chacune un registre replié filtré par régime) → Revenue.

Pas de section « Dans les comptes » (aucune donnée de comptabilité nationale lue) ; pas d'économie.

## 6. Figures et tableaux

| Objet | Série / source | État |
|---|---|---|
| Barème IRP-RSP 2020-2026 (tableau court) | art. 69 ; instantané `irp_rsp_bareme_2026` conforme | **faisable**, mais la clé d'instantané attendue par `socle.repere` est `irp.irp_rsp_bareme` : soit saisir le barème d'après la loi dans le dispositif (préférable, la loi fait foi), soit renommer la demande. La maquette rend « no dated value » sans cela |
| Taux IVA 10 %/5 % (2004, 2020) | Ley 2421 art. 6 ; Ley 6380 art. 90 | faisable (valeurs d'après la loi) ; ligne 1992 (8 %) après date établie |
| Part de l'IVA dans les impôts recouvrés DNIT, 2022-2025 | MEF IFP 2024 p. 22, IFP 2025 p. 26 (Tabla 2) | **après travail de données** : séries `py-dnit-iva`, `py-dnit-impuestos-total`, part `py-dnit-iva-part` au cache, déflateur IPC (monnaie constante) ; puis bloc `tableau_series` (tbl-iva-recaudacion) ; figure seulement si la série s'allonge (IFP 2015-2021) ; réformes à marquer : 2020 |
| IVA en % du PIB (MEF) | IFP | à documenter d'abord (base du PIB) ; en second, jamais mêlé |
| Recettes IRP | même Tabla 2 (ligne IRP non relevée) | à documenter d'abord |

Instantanés à proposer (`data/instantanes_demandes.yml`, **proposition, non écrite**) :
`irp_rsp_mna_2026` (chemin du `mna.yaml` du modèle, à relever), `iva_tasa_general_2026`,
`iva_tasa_reducida_2026` (chemins du modèle à relever) — utiles seulement comme contrôle, la loi
portant ces valeurs.

## 7. Glossaire (ancres proposées)

`#g-irp`, `#g-irp-rsp`, `#g-irp-rgc`, `#g-monto-no-alcanzado`, `#g-familiares-a-cargo`,
`#g-aguinaldo`, `#g-pago-unico-definitivo`, `#g-rango-no-incidido`, `#g-renta-servicio-personal`,
`#g-idu`, `#g-iva`, `#g-iva-debito`, `#g-iva-credito`, `#g-saldo-tecnico`, `#g-canasta-familiar`,
`#g-dnit`. « Monto no alcanzado » : la loi dit « sea superior a G. 80.000.000 » ; l'expression
vient de l'usage administratif (à sourcer, R.G. 69 ?) — le glossaire cite l'art. 62.

## 8. Questions au documentaliste, risques

- IRP : texte de 2004 et date d'effet 2012 (décident la rupture fondatrice) ; R.G. 69/2020
  (retenue sur salaires, retraites contributives) ; ligne IRP de la Tabla 2 des IFP ; actualisation
  art. 139 ; exposé des motifs de la Ley 6380 ; loi de création de la DNIT.
- IVA : Ley 2421 sur BACN (date, arts. 78-90) ; date d'application 1992 et du passage à 10 % ;
  relèvements des 5 % (2006-2019) ; régime des prestataires avant 2020 ; Decreto 3667/2020 ;
  éditions officielles des décrets ; IFP antérieurs.
- Risques du repli : la liste des dépenses déductibles (registre) commande le revenu net de l'IRP —
  la prose doit en dire l'ampleur (dépenses personnelles et familiales presque entières) ; le
  registre IVA pourrait cacher que la loi ne fixe que 30 % sur véhicules, le reste étant décret ;
  l'absence de recettes IRP pourrait laisser croire à un impôt marginal sans chiffre — dire le
  constat, pas l'inférer.
