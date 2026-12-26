# Enquêtes ménages : généalogie des fichiers (49e session, 26-12-2026)

Cette note applique la règle de l'auteur du 26-12, transmise par roadmap : pour les **données d'enquête**, partir du
fichier le plus en amont, et distinguer les fichiers officiels de l'INE des copies que nous détenons.
Complète `microdonnees-microsimulation.md`.

## Producteur et diffusion officielle

L'INE (ex-DGEEC) produit les deux enquêtes et les diffuse sur `www.ine.gov.py/microdatos/register/…`, en SPSS (.SAV),
parfois aussi en csv, avec dictionnaires xls/doc et questionnaires. Le site est injoignable depuis ce poste (déc. 2026).
Le seul accès est la Wayback Machine, dont les captures viennent en partie de Common Crawl, qui tronque à 5 Mio.

| Enquête | Fichier officiel INE (arborescence) | Capture Wayback | Détenu (~/data/paraguay) | Écart |
|---|---|---|---|---|
| EIGCV 2011-12 | `register/eig/` : bases .dta, Diccionarios (dont « Diccionario Agregado »), Cuestionarios 1-4, Metodología | CDX `register/eig` muet le 26-12 (Wayback intermittent) ; docs récupérés par roadmap (`DOC-ine-wayback/.urls.tsv`) | reg01, reg02t, sumaria_hogar (.dta), méthodologie, dictionnaires, `DOC-ine-wayback/` | origine Wayback, donc pas de retraitement par un tiers. Fichier **Agregado** (dépense par produit) non détenu |
| EPHC annuelle 2017-2019 | `register/EPHC-ANUAL/REG01_…`, `REG02_…` (.SAV, .ZIP 2019) + dictionnaires | captures 2022 (non téléchargées) | rien | — |
| EPHC annuelle 2022-2025 (« factor revisión 2025 ») | `register/EPHC-ANUAL/EPHC_<A>_ANUAL/{REG01,REG02,INGREFAM}_EPHC_ANUAL_<A>.SAV` | captures juil. 2026 : REG01 2023-2025 et INGREFAM 2022 **entiers** ; REG02 2022-2025 **tronqués** à 5 Mio (original 17 710 670 octets en 2022) ; REG01 2022 et INGREFAM 2023-2025 **non capturés** | rien (versement en attente, voir ci-dessous) | c'est la base naturelle du modèle |
| EPHC trimestrielle 2017-… | `register/EPHC/EPHC-<A>/<Trimestre>/REG02_EPHC_T<n>_<A>.{SAV,csv}` | captures 2021-2023 pour 2017-… | rien | — |
| EPHC trimestrielle 2022-T1 à 2025-T3 | — | — | `ephc/3 EPHC_22-I to 25-III.xlsx` (Ernesto Rodríguez, 15 feuilles) | **copie transmise, retraitée** : ce n'est pas une diffusion INE. Les colonnes de revenu (E01*) sont lues par inférence, faute de dictionnaire |

## Copies officielles récupérées le 26-12 (hors ~/data, en attente)

Copies dans `~/projets/attente-corpus-paraguay/ine-ephc-anual/`, en-têtes `$FL2` ; les fichiers entiers se lisent
avec pyreadstat :

| fichier | capture | octets | lignes × col. | sha256 |
|---|---|---|---|---|
| INGREFAM_EPHC_ANUAL_2022.SAV | 20260714062343 | 2 447 342 | 17 972 × 44 | e5f4dfa0…0e77495 |
| REG01_EPHC_ANUAL_2023.SAV | 20260714061715 | 1 483 204 | 17 037 × 59 | 23bb0515…c6f46 |
| REG01_EPHC_ANUAL_2024.SAV | 20260717210542 | 1 502 020 | 17 242 × 59 | e2c736ea…5070b |
| REG01_EPHC_ANUAL_2025.SAV | 20260717203911 | 1 508 081 | 17 092 × 60 | f51adfd8…efde0c |
| REG02_EPHC_ANUAL_2022-2025 | 2026-07 | 5 242 880 chacun | **TRONQUÉS** (renommés `.TRONQUE-5MiB.SAV`) | inutilisables |

Les REG02 sont tronqués parce que l'en-tête `x-archive-orig-x-crawler-content-length` (17 710 670 en 2022) excède le
contenu servi, avec l'avertissement « wayback content truncated by "length" ».

## Conséquences pour le choix du lot

1. La base du modèle devrait être l'EPHC annuelle officielle de l'INE (REG01 + REG02 + INGREFAM, dictionnaires), pas le
   tableur transmis. Avec ce que la Wayback donne, on a les ménages (REG01 2023-2025) et le revenu agrégé (INGREFAM 2022).
   Il manque les individus (REG02) et l'INGREFAM 2023-2025. Le tableur transmis reste un pis-aller : il est utile pour
   les trimestres, mais c'est un retraitement de provenance non documentée.
2. Pour l'EIGCV, les .dta détenus viennent de l'INE par Wayback, ce qui est sain. Il manque le fichier Agregado (IVA par
   produit), à chercher sous `register/eig/` quand la Wayback répondra.
3. Pour obtenir les REG02 entiers, il faut ine.gov.py depuis un autre réseau, le navigateur de l'utilisateur ou une
   demande à l'INE. Ernesto peut aussi transmettre les .SAV d'origine plutôt qu'un tableur.
