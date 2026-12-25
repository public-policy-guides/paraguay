# EPHC annuelle 2024-2025 et EIGCV 2011-12 — note documentaire (18-12-2026)

**Statut : `partiel`.** ine.gov.py est injoignable depuis ce poste (HTTP 000 : www, sans www, microdatos./anda./nada.ine.gov.py ; web_fetch aussi). Les **liens de téléchargement existent** (page Wayback du 17-12-2026) mais **les fichiers EPHC 2024/2025 ne sont pas archivés** par Wayback. L'EIGCV 2011-12 et la publication pauvreté 2025 ont été récupérées via Wayback.

## 1. Accès et licence
- Portail : `https://www.ine.gov.py/microdatos/` (Wayback `20261217092438`). Pas d'inscription ni de formulaire repérés dans le HTML ; liens directs `/microdatos/register/…`. (Le script `contador1` enregistre un compteur de téléchargements : à vérifier en direct.)
- Licence affichée en pied de page (`/microdatos/license.php`) : « Licencia de Uso de la Información Pública del Gobierno Paraguayo ». Texte de la licence non lu (NV).
- Pages de jeu de données : `/microdato/encuesta-permanente-de-hogares-continua-ephc-2022-2023-2024-2025-anual-factor-revision-2025` (version **révisée 2025**, non archivée par Wayback), `…-2022-2023-2024-anual` (archivée 20261217091740), `…-trimestral-2017-2026-factor-revision-2025`, `…-trimestral-2022-2024`, `/microdato/indice-de-pobreza-multidimensional-ipm-paraguay-2016-al-2025`, `/microdato/serie_comparable_de_la_encuesta_permanente_de_hogares_continua_ephc_1997-98_al_2021`.
- **URL directes EPHC annuelles** (motif, vues dans la page Wayback ; années 2022-2025) :
  `https://www.ine.gov.py/microdatos/register/EPHC-ANUAL/EPHC_<A>_ANUAL/{REG01,REG02,INGREFAM}_EPHC_ANUAL_<A>.{SAV,csv}`, plus `diccionario_EPHC_ANUAL_<A>.xls` et `diccionario_INGREFAM_EPHC_ANUAL_<A>.doc` (2023 : `…_v2.doc`). Wayback : « not archived » (CDX vide, `id_` 404).
- Les lignes de pauvreté LP/LPE ne sont pas dans un fichier séparé repéré : elles sont publiées dans la publication (cuadro 1, ci-dessous). Note méthodologique : « anexo metodológico » de la même publication.

## 2. Chiffres officiels (vérifiés sur pièce)
Source : INE, *Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025* (EPHC 2022-2025), PDF 35 p., `https://www.ine.gov.py/Publicaciones/Biblioteca/documento/308/Pobreza%20Monetaria_%20EPHC_2025_INE.pdf` (copie Wayback 20260416034239, locale : `corpus/ephc-annuelle/doc/Pobreza_Monetaria_EPHC_2025_INE.pdf`, sha256 `d80591d6…c331767`). Page : tableau ODS 1.2.1 en tête de document (n° de page exact non relevé).
- 2025 : pauvreté totale **16,0 %** (urbain 13,6 ; rural 22,1) ; extrême **2,4 %** (urbain 1,2 ; rural 5,5).
- Graphiques : « Serie ajustada » 2024 = **19,6 %** ; extrême 2024 = **3,7 %** (lecture de graphique, à confirmer sur tableau). « Serie anterior » existe (2024 non ajusté ≈ 20,1 % ?, NV).
- **Révision 2025** : les facteurs d'expansion ont été recalés sur les nouvelles projections de population (Censo 2022) et la valorisation du repas scolaire révisée (§2.3.1) → la série 2022-2025 est « ajustée ». Les microdonnées à utiliser sont donc celles « factor revisión 2025 » ; celles de la page « 2022-2023-2024 anual » sont l'ancienne pondération.
- Lignes mensuelles (G/personne, cuadro 1) : 2025 urbain LPE 412 618 / LPT 933 108 ; rural LPE 376 816 / LPT 681 839. 2024 urbain 391 894 / 897 168 ; rural 357 891 / 654 657.
- Communiqué : `https://www.ine.gov.py/noticias/2806/en-paraguay-la-pobreza-monetaria-total-se-ubico-en-160-en-el-ano-2025` (Wayback 20260929163206) ; presse 27-03-2026 : ABC Color, EFE/swissinfo (19,6 % en 2024 « ya con el ajuste »). Date 27-03-2026 confirmée par la presse, pas par la page INE (non lue).

## 3. Fichiers obtenus (`~/data/policy-guides-sources/paraguay/corpus/` ; EIGCV déplacée le 25-12-2026 dans `~/data/paraguay/`, INF-13, voir `microdonnees-microsimulation.md`)
Provenance : Wayback (copie d'ine.gov.py), récupérés le 18-12-2026. Accès libre, sans condition.
| fichier | octets | sha256 |
|---|---|---|
| ephc-annuelle/doc/Pobreza_Monetaria_EPHC_2025_INE.pdf | 676 026 | d80591d6da811c3de95a26f8098bc75415e5aa8e0651166601d246515c331767 |
| ~/data/paraguay/eigcv-2011-12/Datos_de_la_vivienda_y_del_Hogar_reg01.dta (5 417 × 128, `fex`) | 2 574 199 | bc9a54cc2bb0d1ced6341ba8d39ab301e161d47603fb457231754cc1ce9066eb |
| ~/data/paraguay/eigcv-2011-12/Datos_de_la_poblacion_reg02t.dta (21 130 × 263, `fex`) | 16 127 794 | 4485e1c0db22f82132de4dde02e71dfec5449c31f72e2f6fe365540d5f128afd |
| ~/data/paraguay/eigcv-2011-12/Gastos_a_nivel_de_hogar_sumaria_hogar.dta (5 417 × 105, `fex`) | 4 167 456 | 5663c8e735101449be54167d67864128a039a59bd2e64ae4c0a3d21fa468fe7a |
| ~/data/paraguay/eigcv-2011-12/Metodologia_EIG_y_CV.pdf | 200 963 | 2273eb92830325cf66e9f01ff6d054bf2deae15baafefabfcba27d3a7c933748 |
| ~/data/paraguay/eigcv-2011-12/reg01.pdf (dictionnaire) | 391 633 | ccc0e85cf51f0459140afc70f7f1abd4c6981dddcbb8be17b219f036b9b55d3b |
| ~/data/paraguay/eigcv-2011-12/REG02t.pdf (dictionnaire) | 581 214 | 543feb2fb2c40a63c64295f0dca4a355102b893bad49637da43291270722c3f3 |
| ~/data/paraguay/eigcv-2011-12/diccionario_sumaria_hogar_.pdf | 439 314 | e7edcda666931570f72535a9d11628f3f72be2394a4f60fe6af966703f74fc28 |

URL d'origine EIGCV : `https://www.ine.gov.py/microdatos/register/eig/<Bases de datos|Diccionarios>/…` (Wayback `2025id_`). Non récupérés : `Agregado_a_nivel_de_transaccion_agregado.dta`, questionnaires (4 PDF), dictionnaire Agregado. Aucune variable `pobre*` dans les 3 .dta (sumaria_hogar : agrégats de dépense ; pas de contrôle de taux fait). Fichiers texte ou `.dta` lus via pandas seulement pour dimensions.

Contrôle FACPOB / taux 16,0 % : **impossible** (INGREFAM 2025 non obtenu).

## 4. Autres dépôts
World Bank Microdata Library : seulement censos IPUMS (1962-2002) pour le Paraguay vus en recherche ; pas d'EPHC annuelle 2024-25 trouvée. IPUMS, SEDLAC, BADEHOG : non interrogés en profondeur (NV) ; leurs harmonisations sont de toute façon antérieures à 2024 et sans la révision 2025.

## 5. Ce qu'il faut demander au chercheur (statut `bloque` pour 2024-2025)
Pour 2024 et 2025, version « factor revisión 2025 » : `REG01`, `REG02`, `INGREFAM` (SAV ou csv), `diccionario_EPHC_ANUAL_<A>.xls`, `diccionario_INGREFAM_EPHC_ANUAL_<A>.doc`, avec leur URL/date de téléchargement ; le code de reproduction de la pauvreté (agrégat de revenu, déflateur, repas scolaire). Ou lui demander de télécharger depuis `ine.gov.py` aux URL du §1. Alternative : tenter depuis un autre réseau (paraguayen).

## 6. Entrée de registre proposée
```yaml
  - nom: INE — Microdatos EPHC anual 2022-2025 (REG01, REG02, INGREFAM) et EIGCV 2011-12
    pilier: statistiques
    url: https://www.ine.gov.py/microdatos/
    format: SAV / csv (EPHC-ANUAL), dta (EIGCV), diccionarios xls/doc/pdf ; licence « Uso de la Información Pública del Gobierno Paraguayo »
    statut: annonce
    copies:
      - fichier: corpus/eigcv-2011-12/
      - fichier: corpus/ephc-annuelle/doc/Pobreza_Monetaria_EPHC_2025_INE.pdf
        sha256: d80591d6da811c3de95a26f8098bc75415e5aa8e0651166601d246515c331767
    notes: >
      Site injoignable depuis ce poste (déc. 2026) ; lu via Wayback (20261217092438). Fichiers EPHC annuels 2024-2025
      listés mais non archivés : à obtenir. Copies EIGCV et publication pauvreté 2025 issues de Wayback.
```

## Reports et lacunes
- Microdonnées EPHC 2024-2025 (REG01/REG02/INGREFAM), dictionnaires, version révisée : non obtenues ; contrôle 16,0 % non fait.
- Taux 2024 (19,6 ; 3,7) lus sur graphique ; page exacte de la publication non relevée ; communiqué INE non lu directement.
- Texte de la licence, et absence de formulaire d'inscription, à confirmer en direct.
- EIGCV : agrégat de transaction, questionnaires non pris ; pas de variable de pauvreté dans sumaria_hogar (lignes de pauvreté 2011-12 à chercher, Metodologia à lire).
- Rejouable (fiche proposée `ine-ephc-anual-microdatos`) : CDX `ine.gov.py/microdatos/register/EPHC-ANUAL/*` vide au 18-12-2026 ; rejouer depuis le Paraguay.
