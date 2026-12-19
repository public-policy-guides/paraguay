# Note documentaire — Cadre : pauvreté monétaire et inégalités (INE)

Passe du 2026-12-18 (budget 30 min). Pour le chapitre « Monetary poverty » du volume `cadre`. Aucun fichier du site modifié.
Statuts : **V** = pièce ouverte, extrait cité ; **V-relais** = copie Wayback d'une page officielle, ou publication officielle d'un autre organisme qui cite l'INE ; **NV** = non vérifié ; **indécidable** = établi qu'on ne peut pas trancher avec les pièces accessibles.
Accès : `ine.gov.py` injoignable (HTTP 000, ré-essayé : racine et noticia 2806). Tout passe par Wayback (copie d'ine.gov.py, donc « V » sur le contenu, mais mention « Wayback » obligatoire). Familles : **étude statistique officielle (enquête de ménages)** — ni budgétaire ni comptabilité nationale (règle 10).
Notes déjà faites reprises : `ephc-annuelle-note.md` (§2), `prestations-note.md` (§3). Clé existante : `ine_pobreza_monetaria_2025` (site) / `ine-pobreza-monetaria-2025` (note prestations).

## 1. Méthode officielle (V)
Source : INE, *Principales Resultados de Pobreza Monetaria y Distribución de Ingresos – 2025*, PDF 35 p. (copie locale `corpus/ephc-annuelle/doc/Pobreza_Monetaria_EPHC_2025_INE.pdf`). Pages relevées sur le texte extrait (pagination imprimée : p. 5-6 pour §2, p. 31-32 pour l'annexe).
- **Définition (p. 5)** : « se definió como población pobre al conjunto de personas residentes en hogares cuyo nivel de ingresos es inferior al costo de una Canasta Básica de Consumo […] tanto alimentarios como no alimentarios. El costo de esta Canasta Básica de Consumo se denomina Línea de pobreza Total (LPT). » ; « El costo mensual por persona de la canasta básica de alimentos se denomina Línea de Pobreza Extrema (LPE). » → **méthode de la ligne de pauvreté sur le revenu** (pas sur la consommation : la canasta sert à fixer le seuil ; l'indicateur est le **revenu par tête** du ménage).
- **Construction de la LPT (p. 5)** : coût d'une canasta de aliments « cuyo contenido calórico y proteico satisfaga los requerimientos nutricionales mínimos », plus coût de la canasta no alimentaria (logement, vêtement, éducation…).
- **Sources croisées (p. 5)** : revenus = EPHC ; structure des canastas « obtuvo de las Encuestas de Ingresos y Gastos **2011/2012** » (EIGCV) ; valeurs « actualizados anualmente por el Índice de Precios al Consumidor (IPC), elaborado por el Banco Central del Paraguay ». Annexe §7 (p. 32) : actualisation par l'« IPC de alimentos » du BCP. (Nuance à signaler : p. 5 dit IPC, p. 32 dit IPC de alimentos pour la mise à jour.)
- **Revenu (p. 6, p. 32)** : revenus de tous les membres, travail et hors travail ; « la suma de todos los ingresos del hogar **menos el gasto por impuesto** se divide por la cantidad de personas que residen habitualmente en el hogar, a excepción del servicio doméstico sin retiro » ; valeurs déflatées au mois médian (juin). Le **déjeuner scolaire** (Hambre Cero) est imputé au revenu (p. 6-7).
- **Différenciation territoriale** : deux lignes **urbaine / rurale** (cuadro 1, p. 6), pas de ligne propre à Asunción (Asunción n'apparaît que comme département dans les incidences). Écart urbain/rural 2025 : LPE +≈9 %, LPT +27 % (p. 6).
- **Niveau de publication** : national, urbain/rural, 15 départements ; **hors Boquerón et Alto Paraguay, hors communautés indigènes, hors logements collectifs, hors employés domestiques sans retrait** (note des graphiques ; p. 3 pour les départements).
- **Taille d'échantillon** : EPHC, 21 000 hogares (p. 31).
- **Comité** : Comité Técnico Interinstitucional de Pobreza, « desde el 2009 » (communiqué INE 27-03-2026).

### Valeurs mensuelles des lignes, 2025 (V, cuadro 1, p. 6 ; communiqué INE)
| Gs/personne/mois | Extrême (LPE) | Totale (LPT) |
|---|---|---|
| Urbain 2025 | 412 618 | 933 108 |
| Rural 2025 | 376 816 | 681 839 |
| Urbain 2024 | 391 894 | 897 168 |
| Rural 2024 | 357 891 | 654 657 |
Équivalent journalier (communiqué, V Wayback) : LPT urbain 31 104 Gs/jour ; LPE urbain 13 754 ; LPT rural 22 728 ; LPE rural 12 561. Hausse 2025/2024 : LPE +5,3 % ; LPT +4,0 % (urbain), +4,2 % (rural). Années 2022-2023 : voir `prestations-note.md` §3. Fichier INE équivalent (non lu) : `Pobreza_valores mensuales … EPHC_2022_2025.xlsx` — récupéré dans `corpus/ine/pobreza/` (xlsx, Wayback `20261217171516`), non dépouillé faute de pandas (à ouvrir).

## 2. Rupture méthodologique : l'« INE 2017 » n'est pas une nouvelle méthode de ligne (V)
Établi sur la même publication (p. 3-4) :
- **Jusqu'en 2016** : EPH réalisée au **dernier trimestre** de l'année, échantillon trop petit pour les départements. Série EPH 1997/98-2016.
- **À partir de 2017** : EPH **continue** (EPHC, janvier-décembre) ; « se mantuvo de forma ininterrumpida metodológicamente hasta el año 2019 ». Les incidences de pauvreté 2017-2019 reposaient sur le 4e trimestre ou l'année selon la publication — **non vérifié** ici.
- **2020-2021** : pandémie, questionnaire réduit, « se prescindió de los módulos específicos para la medición de ingresos » (entretiens téléphoniques) → **série des revenus 2020-2021 non comparable au sens strict** (l'INE reprend « la serie metodológicamente comparable » en 2022).
- **2022** : première publication **annuelle** de pauvreté (somme des échantillons trimestriels) ; recalage des poids sur le Censo 2022 (les projections « Revisión 2015 » étaient surestimées).
- **Août 2025** : nouvelles projections (révision 2025) ; poids EPHC recalibrés → **nouvelle série 2022-2025**. Conjointement, valorisation du déjeuner scolaire révisée (25 % de l'apport énergétique quotidien, Res. CONAE 53/2024 ; prix par calorie dérivé de 35 plats, prix de la CBA ; p. 6-7). Effet : série ajustée plus basse de 0,5 à 0,7 pt en 2022-2024, quasi nul en 2025 (p. 12).
- **Lignes** : la canasta reste celle de la base EIGCV 2011/12 ; **pas de nouvelle ligne en 2017 ni en 2022**. La rupture est de **poids et de revenu imputé**, pas de seuil.
- **Série rétropolée** : l'INE annonce dans sa page « Pobreza » un fichier « Factor Revision 2025_Incidencia relativa de pobreza extrema, pobreza no extrema… EPH 1997-98_2021.xlsx » (et version absolue) : **série 1997-2021 recalée aux poids révisés** (V-relais : lien lu dans la page Wayback 20261217171516 ; fichier **non archivé**, 404 en 8 essais — voir fiche). Conséquence : les valeurs 2017-2021 publiées à l'époque ne sont pas sur la même pondération que 2022-2025.

## 3. Dernier chiffre et série annuelle
### 3.1 Dernier chiffre publié (V)
- **2025 : pauvreté totale 16,0 % (urbain 13,6 ; rural 22,1) ; extrême 2,4 % (urbain 1,2 ; rural 5,5).** Absolu : ≈ 985 mille personnes (urbain 597 mille, rural 388 mille) ; extrême ≈ 147 mille (51 mille / 96 mille). Variation 2024→2025 : −3,6 pts (19,6→16,0 ; urbain 16,9→13,6 ; rural 26,3→22,1) ; extrême 3,7→2,4 (urbain 1,9→1,2 ; rural 8,2→5,5), tous « significativos ».
- **Publié le 27-03-2026** (« Por: Admin | Publicado en fecha: 27-03-2026 », page INE noticia 2806, copie locale `corpus/ine/ine-noticia-2806-wayback.html`) — date désormais **V** (lacune de `ephc-annuelle-note.md` levée). URL : `https://www.ine.gov.py/noticias/2806/en-paraguay-la-pobreza-monetaria-total-se-ubico-en-160-en-el-ano-2025`. PDF : `…/Publicaciones/Biblioteca/documento/308/Pobreza%20Monetaria_%20EPHC_2025_INE.pdf`.
- Départements 2025 (communiqué) : pauvreté totale la plus haute Concepción 28,7 % ; Caazapá 25,1 ; San Pedro 24,8 ; la plus basse Asunción 6,0 ; Central 9,9. Extrême : Concepción 6,7 ; Asunción 0,1.
- Intensité (brecha) 2025 : 26,8 % national ; rural 29,8 ; urbain 24,9 (p. 17). Sévérité : rural 2,9 % (p. 17).

### 3.2 Série annuelle des taux de pauvreté totale (national, % de la population)
| Année | Taux | Série / pondération | Statut |
|---|---|---|---|
| 2025 | **16,0** | nouvelle (rév. 2025) | V (INE 2025) |
| 2024 | **19,6** | nouvelle ; (20,1 sur l'ancienne) | V (communiqué) — 20,1 : NV |
| 2023 | **21,6** | nouvelle | V relevée en note prestations (cuadro 2) |
| 2022 | **24,5** | nouvelle ; 24,7 sur l'ancienne pondération (MEF NT 001/2023, V-relais) | V / V-relais |
| 2021 | 26,9 | ancienne (poids Rév. 2015, revenus COVID) | V-relais (MEF NT 002/2022 graph. 4 ; BM, avr. 2023) |
| 2020 | 26,9 | ancienne | V-relais (BM ; MEF graph. 4) |
| 2019 | 23,5 | ancienne | V-relais (BM Poverty & Equity Brief, avr. 2023) |
| 2017, 2018 | — | ancienne | **NV** : lisibles seulement sur le graphique 4 du MEF (non extrait) ou dans le xlsx « Factor Revision 2025 » non archivé |
**Règle de présentation proposée** : une seule série homogène **2022-2025** (nouvelle pondération). Les années 2019-2021 s'affichent à part, marquées « ancienne pondération, non comparable » ; 2017-2018 : trou honnête tant que le xlsx rétropolé n'est pas obtenu. Pas de raccord muet.
Le recoupement MEF/BM porte sur 2019-2021 ; l'écart de 0,2 pt en 2022 (24,7 vs 24,5) mesure l'effet des seuls changements de pondération/valorisation à cette date (mesuré sur recouvrement, p. 12 de l'INE : −0,5 à −0,7 pt en 2022-2024 pour les deux ajustements conjoints : cohérence à vérifier sur le tableau).
Pauvreté extrême : 2025 2,4 ; 2024 3,7 ; 2023 4,4 ; 2022 5,4 (graphique 17, V ; valeurs lues sur le texte extrait du graphique, p. 17 ; 2022 urbain 2,9, rural 11,4 ; 2023 : 2,3 urbain, 9,3 rural).

## 4. Inégalités : Gini officiel (V-relais)
- **Dernier : Gini du revenu 2025 = 0,431** (2024 : 0,439, soit −1,7 %), INE, informe *Desigualdad de Ingresos en Paraguay 2022-2025*, EPHC ; communiqué INE du **11-05-2026** (page `…/noticias/2869/el-ine-presenta-el-analisis-sobre-la-desigualdad-de-ingresos-en-paraguay`, copie Wayback 20260815163835 → `corpus/ine/ine-noticia-2869-wayback.html`). Extrait : « el índice de desigualdad de Gini, registró una reducción a nivel país, pasando de 0,439 en el año 2024 a 0,431 en el 2025 ».
- Départements : plus élevé Caaguazú 0,605, Canindeyú 0,545 ; plus bas Central 0,359, Cordillera 0,362, Ñeembucú 0,366. Rural > urbain (valeurs non lues).
- Autres indicateurs calculés : Gini « top-coding » (lissé), déviation logarithmique moyenne, ratio P90/P10.
- **30e session (2026-12-19)** : díptico INE doc. 312 (« Diptico desigualdad de ingresos_2022-2025_INE.pdf ») trouvé dans Wayback (Common Crawl, tronqué à 5 Mio) ; page des tableaux lue par coordonnées : Gini, Gini top-coding, DLM, P90/P10, 2022-2025, total/urbain/rural et 16 départements (`data/series/inegalites.csv`). Valeurs **V** (díptico), recoupées avec son texte et le communiqué.
- Le rapport lui-même (PDF 308) **ne contient pas de Gini** ; le PDF du rapport d'inégalités (page INE `resumen/312/desigualdad-de-ingresos-2022-al-2025`, non archivée) n'a pas été ouvert : **la valeur est V sur le communiqué, NV sur le rapport**.
- Historique (V-relais, MEF NT 002/2022, graphique 8 et texte) : Gini 0,573 en 2002 → 0,431 en 2021 ; « se estanca entre el 2020-2021 ». BM (avr. 2023) : 45,7 → 43,1 entre 2019 et 2021. **Ancienne pondération** : ne pas raccorder 2021 (0,431) et 2025 (0,431) comme si la stabilité était mesurée ; l'égalité numérique est fortuite.
- Piège : le Gini BM d'un même pays est exprimé en points (43,1) et peut différer (concept revenu per capita harmonisé SEDLAC) — ne pas le mélanger avec l'INE.

## 5. Lien aux transferts
### 5.1 Effet des transferts sur la pauvreté (V, INE)
Communiqué INE 27-03-2026 (V Wayback, extrait) : « Los programas sociales Tekoporã, Hambre Cero y Adultos Mayores tuvieron un fuerte impacto en la contención de la pobreza monetaria […] evitando que la pobreza total llegue al **19,9 %**, es decir, alrededor de **239.000 personas** no cayeron bajo la línea de pobreza total. […] dichos programas evitaron que cerca de **150.000 personas** […] cayeran en la pobreza extrema, es decir, se impidió que la misma ascienda al **4,8 %**. »
→ **Lève la lacune `PREST-INE-CONTREF`** de `prestations-note.md` : le contrefactuel 19,9 % / 4,8 % est bien de l'INE (communiqué, pas dans le PDF 308). Hypothèse de calcul : retrait du revenu des trois programmes (revenu Tekoporã déclaré, « Adulto Mayor », valeur du déjeuner) sans réaction de comportement — formulation exacte de la méthode : **non retrouvée** (NV).
Étude comparable plus ancienne (V-relais, MEF DEE, NT 001/2023, graphique 6, 2022 ancienne pondération) : graphique 6 (valeurs lues sur le texte extrait, **à confirmer**) : total pays 24,7 ; 25,1 ; 26,9 ; puis « +3,7 p.p. » pour les deux transferts ; « el programa Adulto Mayor […] 1,8 p.p. de contención de pobreza » ; texte : « De no implementarse las transferencias […] la pobreza total afectaría al 26,9 % (2,1 p.p. más) ». ⚠ Incohérence interne de lecture entre graphique et texte : le texte attribue 26,9 % / +2,1 pts à une variante (pensión seule ?) ; **à relire sur page** avant toute citation. Famille : étude économique du MEF (DEE), non INE.

### 5.2 Part des transferts dans le revenu (V, INE p. 20-21, cuadros 4-5)
Tekoporã : 1,9 % du revenu du quintile le plus pauvre ; 226 000 Gs/mois en moyenne déclarés par les ménages bénéficiaires. « Adulto Mayor » : 1,5 % du revenu total des ménages, 5,6 % du premier quintile (cité par le chapitre Pensión Universal). Retraites et pensions contributives : 9,2 % du revenu total (p. 20).

### 5.3 Ciblage (V-relais / NV)
- **Pensión Universal** : critère à l'origine = pauvreté (loi 3728/2009 « en situación de pobreza », NV — texte non ouvert, voir `prestations-note.md`) puis universalisation ; le chapitre Pensión Universal traite le détail. Ici seulement : l'INE ne publie **pas** de taux de couverture de la pension par décile dans le PDF 2025 (NV, fichier « Población de 60 y más años de edad_pobreza_py_EPHC 2022-2025.xls » annoncé sur la page INE, non archivé).
- **Tekoporã** : ciblage par un indice de qualité de vie (ICV) et non par la ligne de pauvreté monétaire de l'INE : voir Resolución MDS 433/2024 (manuel, `corpus/mds/mds-res433-2024-manual-tekopora.pdf`, déjà dans `prestations-note.md`). Une comparaison du ciblage à la pauvreté INE n'a pas été trouvée (NV).
- Le Comité de pauvreté intègre des organismes internationaux, mais la décision « indécidable » : aucune pièce ne dit si les transferts figurent dans la définition officielle de « revenu » avant ou après effet — le texte INE inclut « ingresos del Estado (Programa Tekoporã) » et « Adulto Mayor » dans l'agrégat (p. 20, p. 1760) : **les taux officiels sont donc nets des transferts**.

## 6. Notions à glossaire (es officiel cité → en)
| es (officiel, cité) | en | source |
|---|---|---|
| *pobreza monetaria total* | total monetary poverty | INE 2025, p. 5 |
| *pobreza extrema* | extreme poverty | INE 2025, p. 5 |
| *Línea de Pobreza Total (LPT)* | total poverty line | INE 2025, p. 5 |
| *Línea de Pobreza Extrema (LPE)* | extreme poverty line | INE 2025, p. 5 |
| *Canasta Básica de Consumo* ; *Canasta Básica de Alimentos (CBA)* | basic consumption basket ; basic food basket | INE 2025, p. 5-6 |
| *ingreso per cápita* | per capita income | INE 2025, p. 32 |
| *brecha de la pobreza* / *intensidad* ; *severidad* | poverty gap ; poverty severity | INE 2025, p. 17 |
| *índice de Gini* | Gini index | INE, comunicado 11-05-2026 |
| *EPHC (Encuesta Permanente de Hogares Continua)* | Continuous Permanent Household Survey | INE 2025, p. 3 |
| *almuerzo escolar* (Hambre Cero) | school lunch | INE 2025, p. 6 |
| *Comité Técnico Interinstitucional de Pobreza* | Interinstitutional Technical Poverty Committee | INE, comunicado 27-03-2026 |

## 7. Références candidates (clés nouvelles)
```json
[
 {"id":"ine-noticia-pobreza-2025","type":"webpage","title":"En Paraguay la Pobreza Monetaria total se ubicó en 16,0% en el año 2025","author":[{"literal":"Instituto Nacional de Estadística (INE)"}],"issued":{"date-parts":[[2026,3,27]]},"URL":"https://www.ine.gov.py/noticias/2806/en-paraguay-la-pobreza-monetaria-total-se-ubico-en-160-en-el-ano-2025","note":"Lu via Wayback (20260929163206) ; ine.gov.py injoignable depuis la France."},
 {"id":"ine-noticia-desigualdad-2025","type":"webpage","title":"El INE presenta el análisis sobre la desigualdad de ingresos en Paraguay (2022-2025)","author":[{"literal":"Instituto Nacional de Estadística (INE)"}],"issued":{"date-parts":[[2026,5,11]]},"URL":"https://www.ine.gov.py/noticias/2869/el-ine-presenta-el-analisis-sobre-la-desigualdad-de-ingresos-en-paraguay","note":"Lu via Wayback (20260815163835). Rapport complet : https://www.ine.gov.py/resumen/312/desigualdad-de-ingresos-2022-al-2025 (non ouvert)."},
 {"id":"mef-dee-pobreza-2021","type":"report","title":"Nota Técnica DEE N° 002/2022 — Paraguay: resultados de pobreza 2021","author":[{"literal":"Ministerio de Economía y Finanzas, Dirección de Estudios Económicos"}],"issued":{"date-parts":[[2022]]},"URL":"https://www.mef.gov.py/sites/default/files/2025-07/NT_002_PARAGUAY_RESULTADOS_DE_POBREZA_2021.pdf","note":"Relais : reprend INE (EPHC), ancienne pondération. Copie corpus/mef/."},
 {"id":"mef-dee-pobreza-2022","type":"report","title":"Nota Técnica DEE N° 001/2023 — Paraguay: resultados de pobreza 2022","author":[{"literal":"Ministerio de Economía y Finanzas, Dirección de Estudios Económicos"}],"issued":{"date-parts":[[2023]]},"URL":"https://www.mef.gov.py/sites/default/files/2025-07/NT_001_Pobreza_2022_vf_vf.pdf","note":"Étude du MEF sur données INE ; effet des transferts (graph. 6-7). Copie corpus/mef/."},
 {"id":"banque-mondiale-poverty-equity-brief-paraguay-2023","type":"report","title":"Poverty & Equity Brief — Paraguay","author":[{"literal":"World Bank"}],"issued":{"date-parts":[[2023,4]]},"URL":"https://databankfiles.worldbank.org/public/ddpext_download/poverty/987B9C90-CB9F-4D93-AE8C-750588BF00QA/current/Global_POVEQ_PRY.pdf","note":"Source non nationale, recoupement seulement (statut annonce)."}
]
```
Déjà présente : `ine_pobreza_monetaria_2025` (clé du site) ; `ine-pobreza-monetaria-2025` (note prestations) — vérifier l'écart de forme (tiret/souligné) lors de la fusion.

## 8. Reports et lacunes
1. **Série 2017-2021 non rétropolée** : xlsx INE « Factor Revision 2025 … EPH 1997-98_2021 » (relatif et absolu) non archivé : 8 essais Wayback (2026, 20261217171516, 2025 × avec/sans `id_`) → 404. À demander au chercheur ou rejouer depuis le Paraguay. Idem « Población de 60 y más años … pobreza_py_EPHC 2022-2025.xls » (pour la pension) et « Pobreza_incidencia absoluta y relativa, según área_py_EPHC 2024_2025.xlsx » (obtenu, 18 ko, **non dépouillé**, outil pandas absent sur ce poste) ; id. valeurs de lignes 2022-2025 (obtenu).
2. **Taux 2017 et 2018** (et 2019-2021 sur nouvelle pondération) : indécidable avec les pièces actuelles ; 2019-2021 seulement en V-relais (MEF/BM) ancienne pondération.
3. **Rapport « Desigualdad de ingresos 2022-2025 »** (INE `resumen/312`) : non ouvert ; Gini 0,431/0,439 lus sur communiqué seulement ; Gini urbain/rural, Palma, P90/P10 non lus ; série du Gini 2022-2023 non lue.
4. **Méthode du contrefactuel INE (19,9 % / 4,8 %)** : formulation de la méthode non retrouvée ; probable dans la présentation INE du 27-03-2026 ou dans l'anexo metodológico ; NV.
5. **Contrefactuel MEF 2022** : graphique 6 (lectures 24,7 / 25,1 / 26,9 / +3,7 pts) et texte (« 26,9 %, 2,1 p.p. ») pas réconciliés ; relire la page avant citation.
6. **Nuance IPC / IPC alimentaire** (p. 5 vs p. 32) à trancher en lisant l'anexo metodológico complet.
7. **Taux 2023 extrême** lu sur texte de graphique ; **p. de la pagination imprimée** des citations à confirmer sur PDF.
8. **Ciblage Tekoporã/Pensión Universal sur la pauvreté** : aucune étude officielle de ciblage retrouvée dans le périmètre de la passe (candidats : Banco Mundial *Paraguay Poverty and Equity Assessment 2003-2022*, documents1.worldbank.org/curated/en/099101424093534048, non ouvert ; MDS/STP ; CEPAL).
9. **Loi du Comité / statut INE** : Ley 6670/2020 (INE, art. 13 inc. h) citée par l'INE (p. 7) ; texte de la loi non ouvert dans cette passe (Gaceta/BACN). **Fait 2026-12-19** : art. 13 h) lu sur la BACN (clé `ley6670_2020`), cité en § ruptures ; méthode EIGCV (clé `ine_eigcv_2011_metodologia`) en § mesure.
10. EIGCV 2011/12 : ligne de base des canastas ; la méthode de construction (Metodologia_EIG_y_CV.pdf, local) non relue pour cette note.

### Fiches de recherche (rejouables)
- `INE-POBREZA-SERIE-RETRO` — objet : xlsx « Factor Revision 2025 » incidences 1997-98_2021 ; où : `ine.gov.py/assets/documento/11/…` ; requêtes : `web.archive.org/web/{2026,20261217171516,2025}[id_]/…/Factor%20Revision%202025_Incidencia%20relativa…xlsx` → 404 ; passe 2026-12-18 ; couverture : page « publicacion/4/pobreza » Wayback 20261217171516 uniquement.
- `INE-GINI-RAPPORT` — objet : rapport desigualdad 2022-2025 (PDF/xlsx) ; où : `ine.gov.py/resumen/312/…` ; requêtes : Wayback availability → vide ; couverture : communiqué 2869 seulement.
- `PREST-INE-CONTREF` (existante) : **résolue pour le résultat** (communiqué 27-03-2026) ; reste la méthode.

## Addendum (session principale, 2026-12-18) : dépouillement des deux xlsx INE (V)

Fichiers dans `~/data/policy-guides-sources/paraguay/corpus/ine/pobreza/` (Wayback `20261217171516`), lus avec
pandas/openpyxl. Les valeurs sont recopiées sans calcul ; les décimales sont celles du fichier.

**Incidence de la pauvreté par aire, 2024-2025** (« Pobreza_incidencia absoluta y relativa, según área_py_EPHC
2024_2025.xlsx ». Notes du fichier : la pauvreté inclut les pauvres extrêmes et non extrêmes ; Total País hors
départements Boquerón et Alto Paraguay ; facteurs de pondération ajustés au Censo 2022) :

| Année | Aire | Population | Pauvres | % | Pauvres extrêmes | % |
|---|---|---|---|---|---|---|
| 2024 | Total País | 6 112 370 | 1 198 290 | 19,60 | 228 093 | 3,73 |
| 2024 | Urbaine | 4 340 917 | 732 434 | 16,87 | 83 070 | 1,91 |
| 2024 | Rurale | 1 771 453 | 465 856 | 26,30 | 145 023 | 8,19 |
| 2025 | Total País | 6 156 095 | 985 126 | 16,00 | 146 938 | 2,39 |
| 2025 | Urbaine | 4 399 242 | 597 313 | 13,58 | 50 979 | 1,16 |
| 2025 | Rurale | 1 756 853 | 387 813 | 22,07 | 95 959 | 5,46 |

**Lignes de pauvreté mensuelles par personne, en guaraníes** (« Pobreza_valores mensuales … EPHC_2022_2025.xlsx »,
source du fichier : « Cálculos en base al IPC… ») ; valeurs arrondies au guaraní :

| Année | Urbaine, extrême | Urbaine, totale | Rurale, extrême | Rurale, totale |
|---|---|---|---|---|
| 2022 | 338 225 | 816 163 | 308 878 | 589 563 |
| 2023 | 359 480 | 853 778 | 328 289 | 618 789 |
| 2024 | 391 894 | 897 168 | 357 891 | 654 657 |
| 2025 | 412 618 | 933 108 | 376 816 | 681 839 |

Ces deux fichiers lèvent la mention « non dépouillé » du §110. La série 2017-2021 reste ouverte.
