# Écart de dénominateur PIB 2025 (MEFP 2001 vs SITUFIN)

Passe du 2026 (30 min). Statuts : **V** = vérifié sur pièce ; **NV** = non vérifié.

## Réponse

**Partiellement tranchée.** Le dénominateur des % PIB 2025 du classeur MEFP est **371 826,24 Mds PYG**, lu dans le classeur lui-même. Il est donc cohérent avec les ≈ 371 830 déduits par le test.
- **V** : `corpus/mef/mefp2001-ac-2003-2025-anual.xlsx`, onglet « % PIB », ligne 116 « Producto Interno Bruto (PIB) », cellule **Y116 = 371 826,2421919965** (en milliers de millions de PYG). Les années sont en ligne 12 (Y12 = 2025). X116 (2024) = 338 236,55.
- **V** : SITUFIN 2025-12, onglet Aux, colonne E « PIB nominal » : 371 033 pour 2025 (valeur citée par la consigne ; en-tête E2 relu, valeur 2025 non rouverte ici).
- Écart : 371 826 − 371 033 ≈ 793 Mds, soit +0,21 %. C'est ce qui décale les ratios 2025 d'environ 0,01 à 0,03 point selon le poste.
- **Millésime BCP et date de publication : non établis (NV).** Le classeur ne cite ni la source du PIB ni sa date. Sa seule note est « *Cifras preliminares 2025 » (A118 ; A113 et A110 dans les autres onglets). Aucune feuille de notes ni métadonnée ne les donne : fichier créé le 2015-05-13, modifié le 2026-05-05 (propriétés du classeur).
- Hypothèse (**NV**) : 371 826 est une révision du PIB 2025 du BCP ou du MEF, plus récente que celle du SITUFIN de décembre 2025 (janvier 2026). Le classeur a été mis à jour en mai 2026, après les comptes nationaux annuels. Aucune pièce ne la confirme.

## Pièces examinées, sans résultat sur le PIB 2025

- `ifp-2026.pdf` (MEF, 2026) : cite le BCP pour ses graphiques, mais aucune occurrence de « 371 xxx » ni de PIB nominal 2025 en PYG (recherche texte).
- `situfin-2026-11.pdf` : ratios en % du PIB, sans PIB 2025 explicite en PYG (recherche « PIB », « 371 »).
- Pas de recherche web faite (budget) : BCP, Cuentas Nacionales anuales 2025 (mars-avril 2026) et nota técnica du MEF restent à ouvrir.

## Phrase proposée pour `site/en/cadre/_macro.qmd` (sec-macro-pib)

EN : « Ratios to GDP up to 2024 use the GDP shown in this section. For 2025, the Ministry of Finance's GFSM 2001 workbook for the central administration (May 2026) uses a slightly higher preliminary nominal GDP, PYG 371,826 billion, against PYG 371,033 billion in the December 2025 SITUFIN (+0.2 %); 2025 ratios from the two sources can therefore differ by a few hundredths of a point. »

ES : « Hasta 2024, los cocientes sobre el PIB usan el PIB de esta sección. Para 2025, el libro MEFP 2001 de la Administración Central (MEF, mayo de 2026) emplea un PIB nominal preliminar algo mayor, de 371.826 miles de millones de guaraníes, frente a 371.033 en el SITUFIN de diciembre de 2025 (+0,2 %); los cocientes de 2025 de ambas fuentes pueden por tanto diferir en unas centésimas de punto. »

(Le millésime BCP n'y figure pas : à ajouter dès qu'il est établi. Unité : « mil millones » = « billion » anglais ; « Mds » dans le dépôt.)

## Reports et lacunes (pour le backlog)

1. Retrouver la publication BCP (Cuentas Nacionales, PIB 2025 nominal, date et millésime) et vérifier si elle donne 371 826. Pistes : bcp.gov.py, rubrique Cuentas Nacionales ; Anexo Estadístico du BCP ; archive Wayback.
2. Chercher un SITUFIN postérieur (2026-01 à 2026-10) en xlsx : onglet Aux, colonne « PIB nominal », 2025 révisé ?
3. Chercher la nota metodológica du MEF accompagnant le classeur MEFP de mai 2026 (page « Estadísticas fiscales » du MEF).
4. Demander à la DGPMF/MEF, en dernier recours.
5. Fiche de recherche (proposée) : id `py-pib-2025-millesime-mefp`, requêtes : texte du classeur (cellules « PIB », « BCP », « nota »), recherche texte dans IFP 2026 et SITUFIN 2026-11 ; couverture : corpus local seul, sans web.

## Passe du 2026-12-20 (documentaliste, ~6 min ; Wayback en partie hors service)

**Valeur rattachée à l'Anexo Estadístico du BCP ; pièce primaire non ouverte.**
- **V (extraits de recherche, pages non ouvertes)** : MarketData (« G. 371.826.242 millones (USD 64.587 millones) registrados en
  2025, de acuerdo con el anexo estadístico… », https://marketdata.com.py/laboratorio/analisis/pib-de-paraguay-alcanzara-usd-68-152-millones-en-2026-con-crecimiento-proyectado-del-5-156483/ ,
  405 en direct, absent de Wayback) ; FocusEconomics (PIB 2025 = 371,826 PYG bn ; 2024 = 338,237, = X116 du classeur MEFP).
- **V (PDF ouvert)** : MEF, *Panorama Macroeconómico*, janv. 2026, cite « BCP, Anexo Estadístico al 04/03/2026 » (ne contient pas 371).
- **V (page ouverte, relue le 2026-12-20)** : ABC Color, « BCP actualizó datos del PIB y confirmó crecimiento del 7,1% en el 2025 »
  (https://www.abc.com.py/economia/2026/12/01/bcp-actualizo-datos-del-pib-y-confirmo-crecimiento-del-71-en-el-2025/) :
  Cuentas Nacionales Anuales 2025 du BCP, croissance 7,1 %, contre 6,6 % « desde la última revisión que se dio en marzo ».
  → le PIB 2025 a été **révisé fin novembre 2026** (CNA) ; un niveau nominal ≈ 370,98 « billones » est attribué à MarketData (NV).
- **NV (hypothèse)** : 371 826 = PIB préliminaire de l'Anexo Estadístico après les CNT IV-2025 (BCP, 27-03-2026, 6,6 %) ; le
  classeur MEFP (mai 2026) l'aurait repris. Ni 371 826 ni 371 033 ne sont donc le dernier millésime.
- Ouverts sans 371 826 : Informe CNT IV-2025 et Resultados CNT IV-2025 (Wayback 20260327…, pas de niveau nominal en PYG) ;
  Informe Abril 2026, IF Abril-26, Informe SGC 1T 2026 du BCP.

Conséquence éditoriale : la phrase de sec-macro-pib reste juste (elle ne nomme pas de millésime). Ne pas écrire « BCP, mars 2026 »
tant que l'Anexo n'est pas ouvert. Si l'on actualise le PIB de la série (SITUFIN 2026 ou CNA 2025), tous les ratios 2025 bougent.

Reports : (1) Anexo Estadístico du BCP en xlsx — URL connue d'une version du 31-08-2026
(`bcp.gov.py/documents/20117/213069/Anexo_Estadístico_del_Informe_Económico_31_08_2026.xlsx/b8f22e71-…`, capture de la page
`anexo-estadistico-` 20260901160926) ; rejouer la CDX sur `bcp.gov.py/documents/20117/213069/*` quand Wayback revient, ou VPN ;
(2) rapport CNA 2025 du BCP (https://www.bcp.gov.py/en/cuentas-nacionales-anuales) pour le PIB révisé ; (3) SITUFIN 2026 xlsx ;
(4) IPoM mars 2026 (https://www.bcp.gov.py/documents/20117/2390739/IPoM+marzo+2026.pdf/06f7b244-c1c6-fb0a-cec3-5bcb4a6a4419).
Pièces téléchargées : /tmp/pib2025/ → corpus/bcp/ (voir PROVENANCE.md).

## Passe du 2026-12-20 (pièces BCP téléchargées par l'utilisateur) — TRANCHÉE

Pièces dans `corpus/bcp/` (PROVENANCE.md, sha256). Tout **V** (fichiers ouverts) :

| Source | PIB 2025 (Mds PYG) | Statut |
|---|---|---|
| SITUFIN 2025-12 (MEF, onglet Aux) | 371 032,852 | estimation antérieure aux CNT IV-2025, dépassée |
| BCP, Anexo Estadístico 16-12-2026, Cuadro 2 | 371 826,242 | « cifras preliminares » (CNT IV-2025, mars 2026) ; = Y116 du classeur MEFP au centime |
| BCP, Informe CNA 2025 (PDF du 30-11-2026), p. 13, Cuadro 1 | 370 980,924 | dernier millésime ; croissance réelle 7,1 % (CNT 6,6 %), nominale 9,7 % |

- 371 826 = **Anexo Estadístico du BCP** (CNT) : l'hypothèse NV précédente est confirmée.
- SITUFIN et Anexo **identiques de 2003 à 2024** ; seul 2025 diffère. 2024 = 338 236,551 = CNA 2024 (PDF du 03-12-2025).
- La CNA 2025 n'est pas encore dans l'Anexo du 16-12-2026 : le BCP l'y reportera « en la próxima publicación de las CNT »
  (≈ mars 2027), comme la CNA 2024 l'a été (Anexo 2024 = CNA 2024).
- Écarts : Anexo − CNA = +845 Mds (+0,23 %) ; SITUFIN − CNA = +52 Mds (+0,01 %), par coïncidence.

Décision (utilisateur, 2026-12-20) : option B — série du PIB lue dans l'Anexo du BCP (2025 = 371 826, dénominateur des ratios MEF) ; révision CNA (370 981) signalée dans le § révisions ; bascule quand l'Anexo l'intègre.
