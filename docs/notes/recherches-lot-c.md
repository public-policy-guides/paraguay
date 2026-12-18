# Recherches — lot C (IVA), passe du 2026-12-18

Cadre : fiches de `docs/notes/recherches.md` (IVA). Aucun fichier existant modifié. PDF téléchargés sous
`~/data/policy-guides-sources/paraguay/corpus/mef/` (non versionné). Légende : **V** = ouvert et lu ; **NV** = non vérifié.
Accès : dnit.gov.py injoignable (curl : timeout 28 ; web_fetch : « fetch failed ») ; Wayback : HTTP 429 (1 essai) ;
silpy.congreso.gov.py : « fetch failed » ; mef.gov.py et bacn.gov.py : OK.

## 1. iva-ley-6494-2024 — **indécidable depuis ce poste** (probable erreur du rapport)

- Requêtes nouvelles (2026-12-18) : « Ley 6494 2024 Paraguay » ; « Ley 6494 Paraguay IVA proyecto ley 2024 2025 modifica
  Ley 6380 … » ; « "Ley 6494" Paraguay 2024 ley sancionada promulgada » → aucun résultat IVA. Les requêtes antérieures
  (fiche) donnaient la 6494 BACN = désaffectation (Luque).
- Observation **V** : les numéros de lois de 2024 sont de l'ordre de 7 3xx–7 4xx (ex. Ley 7411/2024, armes, BACN
  `/leyes-paraguayas/12639/…` ; BACN « derniers » : Ley 7360/2024). Une loi 6494 date donc d'environ 2020, pas de 2024. Le
  numéro 6494 ne peut pas désigner une loi promulguée en 2024. (Déduction de numérotation, pas un texte sur la 6494.)
- Couverture : web (moteur) ; SILpy et Gaceta 2020 (la Ley 6494 de 2020 serait dans le catalogue 2019 ? non, hors
  couverture) non ouverts. Une recherche `reperes-py-gaceta trouver --tipo ley --numero 6494 --anho 2020` reste à faire (non lancée ici).
- Proposition `_iva.qmd` : ne rien affirmer sur une « Ley 6494/2024 » ; si l'ancre est retirée, écrire « the 2026 report
  cites a “Law 6494/2024 (VAT reform)”; no such VAT law was identified ».
- Clé : aucune.

## 2. iva-alquiler-100-2025 — **partielle (tranchée sur 2022, non sur 2025)**

- **V** : le Decreto N° 8175/2022 (7-11-2022, Gaceta N° 217 du 8-11-2022 selon Vouga) fixe pour les prestataires de
  services personnels indépendants : art. 19 n° 5 « Arrendamiento de oficina. En el caso de que, además arriende el
  inmueble para uso particular, podrá deducir hasta el cincuenta por ciento (50 %) del IVA Crédito » ; n° 2 alimentos
  30 % ; n° 4 services publics 50 % si usage mixte. Source : impuestospy.com/impuestos/decreto-n-8175-2022 (relais,
  V-secondaire) ; Vouga Abogados (7-11-2022, « 100% of the tax credit may be used if the property is used exclusively for
  office purposes » — c'est la lecture du cabinet, le texte du décret lu ne le dit pas en toutes lettres : 100 % découle du
  principe de l'art. 19 « afectados directa… a las operaciones gravadas »).
- **V** : la version « 100 % » existait en 2022 comme **projet de loi** (D-2164401, dép. Hugo Ramírez, déposé 4-10-2021 ;
  sanctionné 27-10-2022), **vetoé totalement** par l'Exécutif (La Nación 18-11-2022) ; Diputados a **accepté le veto** le
  30-11-2022 (El Poder 30-11-2022 : « aceptó por mayoría … el veto total … 100 % de la deducibilidad »), renvoi au Sénat
  (issue finale NV). Sources : lanacion.com.py/politica/2022/11/18/abdo-rechazo-la-deducibilidad-del-iva-al-100-… ;
  elpoder.com.py/politica/2022/11/30/… ; La Tribuna 7-11-2022.
- **NV** : un texte de 2025 portant le loyer à 100 % : aucun trouvé. Requêtes : « Paraguay 2025 decreto IVA alquiler
  inmueble crédito fiscal 100% profesionales » ; « … ley 2025 IVA alquiler oficina profesionales independientes crédito
  fiscal 100% promulgó » ; « dnit.gov.py IVA decretos modifica Decreto 3107/2019 2025 artículo 19 alquiler » → seul le
  Decreto 8175/2022 (la page DNIT « Decretos/IVA » le confirme dans les extraits du moteur, mais n'est pas ouvrable).
  Page DNIT lue seulement par extrait : « El Poder Ejecutivo a través del Decreto N° 8175/2022 modificó el artículo 19 ».
- Statut : **indécidable pour 2025** ; probable lecture du rapport = la règle « 100 % si usage exclusif ».
- Clés proposées : `decreto8175_2022` (Decreto N° 8175/2022, 7-11-2022) ; `vouga_decreto8175_2022` (cabinet, secondaire).
- `_iva.qmd` : changement seulement si une phrase attribue 100 % à 2025 (ancre l. 221) → « Since Decreto 8175/2022, rent of
  an office used partly for private purposes gives a 50 % credit [@decreto8175_2022, art. 19 n° 5]; a bill giving 100 %
  of the credit on personal expenses was vetoed in November 2022 (NV for 2025). »

## 3. iva-recaudacion-longue — **tranchée pour 2017-2023 (total IVA) ; partielle pour intérieur/douane**

PDF MEF téléchargés (IFP du projet de PGN de l'année N+1, rédigé en N) ; page = page PDF (pdftotext), la pagination
imprimée est parfois décalée. Famille **budgétaire** (recaudación SET/DNIT, mil millones de G.), même source MEF/DPMF.

| Année | IVA (mil millions G.) | Fichier (empreinte) | Page PDF | Extrait |
|---|---|---|---|---|
| 2017 | 11 180 | ifp-pgn2019.pdf | 12 | « G. 721 mil millones más que el año anterior, con un crecimiento del 6,9 % y alcanzando G. 11.180 mil millones para el año 2017 » |
| 2018 | 11 827 | ifp-pgn2020.pdf | 12 | « 647 mil millones más … 5,8 %, alcanzando G. 11.827 mil millones en el año 2018 » |
| 2019 | 11 690 | ifp-pgn2021.pdf | 14 | « 122 mil millones menos … 1,0 %, … G. 11.690 mil millones en el año 2019 » |
| 2020 | 11 686 | ifp-pgn2022.pdf | 14 | « G. 11.686 mil millones, lo que implica G. 5 mil millones menos que el año anterior » |
| 2021 | 13 631 | ifp-2023.pdf (PGN 2023) | 13 | « G. 13.631 mil millones … G. 2.156 mil millones más que el año anterior » ; « alrededor del 52 % » du total |
| 2022 | 15 178 | ifp-2024.pdf (déjà au dépôt) | Tabla 2 | 15.178 ; 10,7 % ; 5,2 % du PIB |
| 2023 | 17 077 | ifp-2024.pdf | Tabla 2 | 17.077 ; +12,5 % ; 5,4 % du PIB |

- Cohérence **V** : 11 690 − 5 = 11 685 ≈ 11 686 ; 13 631 − 2 156 = 11 475 ≠ 11 686 : **rupture de série 2020-2021**
  (l'IFP 2023 compte 2020 à 11 475, l'IFP 2022 à 11 686 : écart 211 mil millions, ~1,8 %, non expliqué ; NV —
  probable reclassement ou donnée révisée). À ne pas raccorder sans note : choisir l'édition la plus récente pour chaque
  année et signaler la révision. Les chiffres 2022-2023 de la Tabla 2 (IFP 2024) sont en base DNIT (déclarations).
- IVA interne / importation : les textes donnent seulement des variations (2017 : import +18,4 %, interne +0,1 %, import
  41,0 % du total ; 2018 : import +12,5 %, interne +1,1 % ; 2019 : import −6,7 %, interne +4,3 % ; 2020 : import −6,2 %,
  interne +4,2 % ; 2021 : import +28,0 %, interne +9,0 %). Niveaux interne/douane : **NV**, dans les gráficos (images) ou
  les situfin mensuels ; `situfin-1980-2022.xlsx` (déjà en corpus) à interroger (non fait ici).
- **Écart de définition V** : l'« Informe de Gestión SET 2020 » (extrait moteur) donne IVA 6 971 484 (2019) et 7 265 312
  (2020) millions de G. : ce n'est que l'IVA **interne** SET, pas le total (le PDF n'a pas pu être ouvert, DNIT bloqué ; NV).
- 2025 : La Nación 17-7-2026 cite la DNIT, IVA 2025 = G. 12,88 billones (presse, « ingresos tributarios internos »,
  périmètre interne ; NV, ne pas raccorder aux séries ci-dessus).
- Autres IFP disponibles (liste mef.gov.py/…/informes-las-finanzas-publicas, lue) : `2024-11/informe_fin_public_20XX.pdf`
  pour 2014-2023 ; `2025-07/IFP_PGN_2024.pdf` ; `2026-10/IFP_2026.pdf` ; `2026-03/IFP_2025_vf1.pdf` ; 2014-2016 non lus.
- Clés proposées : `mef_ifp_2019`, `mef_ifp_2020`, `mef_ifp_2021`, `mef_ifp_2022`, `mef_ifp_2023` (cohérent avec
  `mef_ifp_2024`, `mef_ifp_2025`). Provenance (url, taille octets) à verser :
  ifp-pgn2019 4 975 587 ; ifp-pgn2020 7 158 078 ; ifp-pgn2021 5 366 862 ; ifp-pgn2022 5 825 199 ; ifp-2023 3 430 577 ;
  url `https://www.mef.gov.py/sites/default/files/2024-11/informe_fin_public_20XX.pdf` (2019-2022 → XX ; 2023 → ifp-2023.pdf).
  Les empreintes SHA-1 complètes ne sont pas consignées ici (pas de ligne `sources/*-provenance.csv` créée).
- Proposition `_iva.qmd` (l. 9) : étendre « 2022-2025 » à 2017-2023 avec ces valeurs, parts du total : seul 2021 (≈ 52 %)
  est donné directement ; les autres parts exigent le total de chaque édition (non relevé).

## 4. iva-ley125-vigencia-taux — **partielle**

- **V** (MEF, comparatif Ley 125 / Ley 2421, PDF 60 p., `comparacion-ley125-ley2421.pdf`, p. 32) : texte original art. 91 :
  « La tasa del impuesto será del 8 % (ocho por ciento). A partir de la derogación parcial del Impuesto a los Actos y
  Documentos prevista en el último párrafo del art. 128 de la presente Ley, la tasa quedará establecida en el 10 % ».
  Colonne Ley 2421/2004 (art. 6) : nouvelle rédaction avec 5 % (cessions d'usage/immeubles, intérêts, pharmaceutiques,
  canasta familiar jusqu'à 5 %) et « e) Del 10 % para todos los demás casos ». Le texte de l'art. 128 modifié (p. 34) et
  l'art. 43 de la 2421 (p. 60) : « Transcurridos tres años de la vigencia de esta Ley, los numerales 26) y 27) del Impuesto
  a los Actos y Documentos quedarán automáticamente derogados ». Le comparatif cite la Ley 125 « del 9 de enero de 1992 »
  (titre de la Ley 2421) : **la date de la loi varie selon les sources** (18-12-1991 promulgation ; 7-1-1992 publication
  selon BACN ; « 9 de enero de 1992 » dans la Ley 2421). Le site retient 18-12-1991/7-1-1992 : à noter dans
  `_iva.qmd` que la Ley 2421 désigne la Ley 125 par « del 9 de enero de 1992 » (V, p. 32).
- **Non établi** : date effective d'application du taux 8 % et passage à 10 % (aucun décret d'application de 1992 ouvert :
  la page DNIT « Impuestos anteriores – Ley 125/91 » existe — extrait moteur : « POR EL CUAL SE REGLAMENTA EL IMPUESTO AL
  VALOR AGREGADO (IVA) ESTABLECIDO EN LA LEY Nº 125/91 Y SUS MODIFICACIONES » — mais n'est pas ouvrable). Une source
  secondaire (ivacalculator.com, **NV, indice seulement**) cite « Ley 5061/13 » comme base des taux 10/5 : à vérifier,
  incompatible avec la 2421/2004 qui fixe déjà ces taux (V).
- Requêtes : « Paraguay Ley 125/91 IVA entrada en vigencia 1992 tasa 8% 10% decreto reglamentario » ; « Paraguay IVA 1992
  tasa 8% elevada 10% … » ; « Paraguay IVA 1993 tasa 10% … Ley 71/92 decreto reglamentario IVA 1992 » ; pistes lues :
  scispace « El impuesto al valor agregado en el Paraguay » (Seqüência 32, non ouverte).
- Proposition `_iva.qmd` l. 36 : ajouter « Ley 2421/2004 art. 6 replaces article 91 entirely, so the 8 % rate no longer
  appears in the text from 2004 [@ley2421_2004, art. 6 ; MEF comparison, p. 32] » (clé `ley2421_2004` à vérifier dans
  `references.json`). Le « 10 % à partir de 2004 » reste vrai ; l'effet de l'art. 128 (abrogation des n° 26-27 après trois
  ans, art. 43 de la 2421) est V, mais ne dit pas que le passage 8→10 % a eu lieu avant 2004.
- Cherchée mais non faite : Gaceta 1992 (hors catalogue).

## 5. iva-decreto-ley-5-1952 — **tranchée sur l'objet, partielle sur les taux**

- **V** (BACN, Ley Nº 344 de 1956) : « Art. 1º.- Apruébase el Decreto-Ley Nº 5 del 12 de Enero de 1.952, "DE IMPUESTOS
  INTERNOS AL CONSUMO" » ; promulgation 6-6-1956 (« Dada en la sala … a los cuatro días del mes de junio … 1956 »).
  URL : bacn.gov.py/leyes-paraguayas/2581/ley-n-344-aprueba-el-decreto-ley-n-5-del-12-de-enero-de-1952-de-impuestos-internos-al-consumo.
  Donc le DL 5/1952 est le décret-loi **sur les impôts internes à la consommation** (accises) approuvé par la Ley 344/1956.
- **V** : la Ley 69/1968 (BACN `/leyes-paraguayas/2467/…`, promulgation 26-12-1968) « Establécese un Impuesto a las Ventas de
  mercaderías, el cual incidirá en el precio … en una sola etapa » ; art. 34 : tabac et boissons nationales y restent
  sous un régime propre. C'est le précédent monophasé de l'IVA (plus l'impôt à la consommation de 1952). Que la Ley 125
  l'abroge : **NV** (art. 254 lu précédemment ne nomme que le DL 5/1952 ; l'abrogation de la Ley 69 n'est pas relevée ici).
- **NV** : les taux du DL 5/1952 (la « tabla de tributación », modifiée par plusieurs lois, p. ex. une « Ley 81 »
  mentionnée par Justia « Que introduce modificaciones en la Tabla de Tributación del Decreto Ley N° 5/52 » : numéro et
  date non vérifiés). Texte intégral du DL 5/1952 : non ouvert ; le comparatif MEF liste les décrets-lois abrogés (p. 60)
  sans taux.
- Requêtes : « Decreto-Ley 5 1952 Paraguay impuesto a las ventas » ; « Decreto-Ley 5/52 impuestos internos al consumo
  Paraguay tabla de tributación … Ley 69 » ; fetch BACN Ley 344 et Ley 69.
- Proposition `_iva.qmd` l. 32 : « The Decreto-Ley N° 5 of 12 January 1952 is the decree-law “De impuestos internos al
  consumo”, approved by Ley 344 of 6 June 1956 [@ley344_1956]; its content (rates) remains to be established. » Note : le
  texte actuel associe le DL 5 à un « tax on production » (art. 118) ; l'intitulé BACN dit « consumo » : vérifier l'art.
  118 avant de réécrire.
- Clé : `ley344_1956`.

## 6. iva-dnit-acces — **indécidable depuis ce poste**

- 2026-12-18 : curl (timeout 30 s, code 000) sur `dnit.gov.py/en/web/portal-institucional/impuestos-anteriores-…`,
  `…/documents/44828/0/Presentación+IVA…`, `…/documents/20123/399318/Ley+125-91.pdf…`, `…/Informe+de+Gestión+SET+2020.pdf`
  (code 000) ; web_fetch sur `…/decretos`, `…/impuestos-anteriores…` : « fetch failed » ; Wayback
  (`web.archive.org/web/2024/…/estadisticas`) : HTTP 429 (1 essai, sans insister). Le moteur de recherche **indexe** des
  pages DNIT (titres + extraits) : utiles comme **indice**, non comme source lue.
- Relais utilisables : impuestospy.com (200, texte intégral des décrets, V-secondaire) ; conatel.gov.py ligne Ley 125 PDF
  (non testé) ; informacionpublica.paraguay.gov.py (Ley 125, Ley 2421 ; non testé) ; mef.gov.py (OK).
- Prochaine requête : réessayer depuis un autre réseau ; ou ouvrir `conatel.gov.py/conatel/wp-content/uploads/2019/10/ley-125_1991-…pdf`.

## Références candidates (CSL-JSON)

```json
[
 {"id":"mef-ifp-2019","type":"report","title":"Informe de las Finanzas Públicas de la República del Paraguay — Proyecto de Presupuesto General de la Nación 2019","author":[{"literal":"Ministerio de Hacienda"}],"issued":{"date-parts":[[2018]]},"URL":"https://www.mef.gov.py/sites/default/files/2024-11/informe_fin_public_2019.pdf","note":"Suggested citation-key mef_ifp_2019 ; IVA 2017 : p. 12 (PDF)"},
 {"id":"mef-ifp-2020","type":"report","title":"Informe de las Finanzas Públicas — Proyecto de PGN 2020","author":[{"literal":"Ministerio de Hacienda"}],"issued":{"date-parts":[[2019]]},"URL":"https://www.mef.gov.py/sites/default/files/2024-11/informe_fin_public_2020.pdf","note":"mef_ifp_2020 ; IVA 2018 : p. 12"},
 {"id":"mef-ifp-2021","type":"report","title":"Informe de las Finanzas Públicas — Proyecto de PGN 2021","author":[{"literal":"Ministerio de Hacienda"}],"issued":{"date-parts":[[2020]]},"URL":"https://www.mef.gov.py/sites/default/files/2024-11/informe_fin_public_2021.pdf","note":"mef_ifp_2021 ; IVA 2019 : p. 14"},
 {"id":"mef-ifp-2022","type":"report","title":"Informe de las Finanzas Públicas — Proyecto de PGN 2022","author":[{"literal":"Ministerio de Hacienda"}],"issued":{"date-parts":[[2021]]},"URL":"https://www.mef.gov.py/sites/default/files/2024-11/informe_fin_public_2022.pdf","note":"mef_ifp_2022 ; IVA 2020 : p. 14"},
 {"id":"mef-ifp-2023","type":"report","title":"Informe de las Finanzas Públicas — Proyecto de PGN 2023","author":[{"literal":"Ministerio de Economía y Finanzas"}],"issued":{"date-parts":[[2022]]},"URL":"https://www.mef.gov.py/sites/default/files/2024-11/informe_fin_public_2023.pdf","note":"mef_ifp_2023 ; IVA 2021 : p. 13"},
 {"id":"mef-comparacion-ley125-ley2421","type":"report","title":"Comparación del texto de la Ley 125/91 con el texto de la Ley 2421/04","author":[{"literal":"Ministerio de Economía y Finanzas"}],"URL":"https://www.mef.gov.py/sites/default/files/2025-08/Comparaci%C3%B3n%20Ley%20125-1991%20-%20Ley%202.421-2004.pdf","note":"60 p. ; art. 91 : p. 32"},
 {"id":"py-ley-344-1956","type":"legislation","title":"Ley N° 344 por la que se aprueba el Decreto-Ley N° 5 del 12 de enero de 1952, De impuestos internos al consumo","issued":{"date-parts":[[1956,6,6]]},"URL":"http://www.bacn.gov.py/leyes-paraguayas/2581/ley-n-344-aprueba-el-decreto-ley-n-5-del-12-de-enero-de-1952-de-impuestos-internos-al-consumo","note":"suggested key ley344_1956"},
 {"id":"py-ley-69-1968","type":"legislation","title":"Ley N° 69 que establece un impuesto a las ventas de mercaderías","issued":{"date-parts":[[1968,12,26]]},"URL":"https://www.bacn.gov.py/leyes-paraguayas/2467/establece-un-impuesto-a-las-ventas-de-mercaderias","note":"suggested key ley69_1968"},
 {"id":"py-decreto-8175-2022","type":"legislation","title":"Decreto N° 8175/2022 por el cual se modifica el artículo 19 del Anexo del Decreto N° 3107/2019","issued":{"date-parts":[[2022,11,7]]},"URL":"https://impuestospy.com/impuestos/decreto-n-8175-2022","note":"relais non officiel ; Gaceta Oficial N° 217 du 8-11-2022 (selon Vouga) ; key decreto8175_2022"},
 {"id":"elpoder-veto-iva-100-2022","type":"article-newspaper","title":"Diputados aceptan veto total del Ejecutivo al proyecto de deducibilidad del 100 % del IVA","container-title":"El Poder","issued":{"date-parts":[[2022,11,30]]},"URL":"https://www.elpoder.com.py/politica/2022/11/30/%F0%9F%93%9D-diputados-aceptan-veto-total-del-ejecutivo-a-la-deducibilidad-del-100-del-iva/"},
 {"id":"lanacion-veto-iva-100-2022","type":"article-newspaper","title":"Abdo rechazó la deducibilidad del IVA al 100 % y el proyecto vuelve al Congreso","container-title":"La Nación","issued":{"date-parts":[[2022,11,18]]},"URL":"https://www.lanacion.com.py/politica/2022/11/18/abdo-rechazo-la-deducibilidad-del-iva-al-100-y-el-proyecto-vuelve-al-congreso/"},
 {"id":"vouga-decreto-8175-2022","type":"webpage","title":"VAT deductions are extended for individuals who provide services independently","container-title":"Vouga Abogados","issued":{"date-parts":[[2022,11,8]]},"URL":"https://www.vouga.com.py/en/vat-deductions-are-extended-for-individuals-who-provide-services-independently/"}
]
```

Pas vérifié : présence de ces clés dans `references.json` (non consulté) ; `mef_ifp_2024` et `mef_ifp_2025` existent déjà (cités par `_iva.qmd`).

## Reports et lacunes

1. IVA par an 2017-2023 relevé ; **niveaux interne / douane** non relevés (gráficos images ; situfin xlsx à lire) ; années <2017 : IFP 2014-2018 listés, non téléchargés (IVA 2013-2016 à relever dans `informe_fin_public_2014…2018.pdf`).
2. Rupture 2020 (11 686 vs 11 475) à expliquer ; régler la série en citant l'édition la plus récente par année.
3. Ley 6494 : lancer `reperes-py-gaceta trouver --tipo ley --numero 6494 --anho 2020` ; BACN par mot-clé.
4. 2025 / loyer 100 % : issue du veto au Sénat (déc. 2022), puis éventuel décret 2025 : DNIT « Decretos/IVA » à ouvrir (autre réseau) ; Gaceta 2025.
5. Date effective et passage 8→10 % : décret réglementaire de 1992 (Gaceta 1992 hors catalogue), page DNIT « Impuestos anteriores » ; article scispace (Seqüência 32) ; vérifier « Ley 5061/13 ».
6. DL 5/1952 : texte intégral et taux ; art. 118 de la Ley 125 à relire ; vérifier que Ley 69/1968 est abrogée par la Ley 125.
7. Provenance CSV et empreintes SHA-1 à créer (non fait : aucun fichier de `sources/` touché).
