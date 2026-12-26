# Lot Y (26-12-2026) — Decreto 1584/2024 (numérotation), montant Hambre Cero, Fondo de Reserva IPS, DL 444/1967, Ley 125/1991

Documentaliste, lecture seule (aucun chapitre, dispositif, backlog, `references.json` ni glossaire édité ; pas de git). Copies de travail dans `/tmp/lY/` (volatiles). Versements au corpus par `ppg-capture` uniquement (accord de l'auteur du 26-12) ; **data-guard n'a pas bloqué** `ppg-capture` : aucune levée n'a été nécessaire. OCR : `tesseract -l spa` avec `OMP_THREAD_LIMIT=1` (sans cette variable, tesseract bloque sur ce poste : 1 cœur). Wayback : `…/web/<horodatage>id_/<url>` donne le fichier brut ; certains fichiers sont servis tronqués à 1 MiB (voir point 4).

Famille des chiffres : budgétaire (PGN, IFP du MEF, résolutions CONAE) ; **aucun** chiffre ci-dessous n'est de comptabilité nationale.

## Tableau récapitulatif

| # | Point | Résultat | Statut |
|---|---|---|---|
| 1 | Decreto 1584/2024, arts. 11-17 et « Criterios de distribución » | Numérotation lue sur l'image 300 dpi : **art. 16** = « Criterios de distribución de recursos » (confirmé) | **Tranché** |
| 2 | Montant Hambre Cero par élève / ration | Texte officiel : **Res. CONAE 053/2024, Anexo 1** = prix plafonds par ration (almuerzo/cena) par département et pour desayuno/merienda ; **pas de montant par élève** dans un texte officiel. Dénominateurs officiels : matrícula 977.262 et 175.907.160 raciones (2025) | **Tranché** (avec réserve : plafonds de prix, pas des prix adjugés) |
| 3 | Fondo de Reserva IPS | Le « Fondo de Reserva » de l'Anuario = poste « 83102 Fondo de Jubilaciones y Pensiones » des « Reservas Técnicas » du bilan consolidé de l'IPS au 31-12 (mêmes montants 2021 et 2022 au guaraní près) | **Tranché** (définition comptable) ; texte légal d'origine : voir 3b |
| 4 | DL 444/1967, texte primaire | **Indécidable** : texte non obtenu ; il n'est **pas** dans la compilation IPS de 361 p. (index lu) | Indécidable |
| 5 | Ley 125/1991, modifications 1992-2004 | **Indécidable** (liste exhaustive non obtenue) ; rien de nouveau, sauf pistes écartées | Indécidable |

## Point 1 — Decreto 1584/2024 : numérotation des arts. 11-17

Source : `gaceta/decreto-1584-2024-gaceta-80-a.zip` (en fait un PDF, 21 p. ; sha256 `39ec2ebe9e4c16c330a10f6c8db2a0ef46f0fb4fae5ab410af90a50d825ac035`), `pdftoppm -r 300` des pp. 13-16, OCR `--psm 4` **puis relecture visuelle** du recadrage de la p. 15 (en-tête de l'image : « GACETA OFICIAL N° 80 — Sección Registro Oficial — Asunción, 25 de abril de 2024 — Pág. 15 » ; décret paginé « -10- »).

| Art. | Intitulé (littéral) | Page Gaceta |
|---|---|---|
| 11 | « Consejos Departamentales. Los Consejos Departamentales de educación… » | 13 |
| 12 | « Dirección General de Alimentación Escolar. Para el cumplimiento de sus… » | 13 |
| 13 | « Funciones. El MDS, a través de la DGARE, será responsable de : … » (liste a, b…, « Proponer al CONAE los criterios de focalización y priorización… », p. 14) | 13-14 |
| 14 | « Colaboración de otros OEE. Para el mejor cumplimiento de sus funciones… » | 14 |
| — | « Capítulo V — Mecanismos presupuestarios y de gestión del Programa » | 15 |
| 15 | « Anteproyecto del presupuesto del FONAE. El CONAE aprobará el anteproyecto anual de presupuesto del FONAE a más tardar el 10 de junio de cada año… contemplará criterios de eficiencia, eficacia y equidad en la distribución de los recursos. » | 15 |
| **16** | « **Criterios de distribución de recursos.** A propuesta del MDS, y conforme a los principios rectores establecidos en la Ley, el CONAE autorizará la distribución de los recursos del FONAE, de acuerdo con los siguientes criterios : a) Incidencia de la pobreza según datos oficiales del INE. b) Priorización de instituciones educativas de la micro planificación de la oferta educativa elaborado por el MEC, u otro instrumento análogo que lo reemplace. » | 15 |
| 17 | « Plazo de presentación de informes. Los informes que deben presentar el MDS, los Gobiernos Departamentales, demás instituciones públicas, privadas, y organizaciones involucradas, al CONAE semestralmente… » | 15 |
| 18-20 | 18 « Sistema Integrado de Alimentación Escolar » ; 19 « Sanción » ; 20 « Desarrollo del Sistema Integrado… » | 16 |

**Conclusion** : le lot X avait raison (« art. 16 »). Les arts. 15 et 16 sont lus nettement à l'image (« Art. 15º.- », « Art. 16º.- »). Le texte de l'art. 16 ne mentionne **ni matrícula ni montant par élève** : deux critères (pauvreté INE ; micro-planification MEC). L'art. 22 (le MEC transmet la matrícula) cité au lot X n'a pas été relu ici.

Clé : `decreto1584_2024` / `py-decreto-1584-2024` (lot X). Où : chapitre prestations Hambre Cero, phrase sur les critères de répartition entre gouvernorats : « [@decreto1584_2024, art. 16] ».

## Point 2 — Montant Hambre Cero par élève / par ración

### 2a. Ce que ne contiennent pas les budgets lus

- `mef/ley-7609-pgn-2026.pdf` (Ley 7609, PGN 2026) : aucun montant par élève ni par ration. Occurrences : art. de sauvegarde des crédits « Hambre Cero » (l. 1586), 800 « Transferencias » pour « Alimentación Escolar » (l. 4434), rappel de la Ley 7264/2024 (l. 4761), **art. 271** (modifications budgétaires pour « la programación de los gastos a ser financiados con recursos del Fondo Nacional de Alimentación Escolar (FONAE) », sans chiffre). Le chiffre du programme se trouve dans l'annexe budgétaire (non lue : PDF sans le tableau par programme).
- `mef/ifp-2025.pdf`, § PGN 2026, **Tabla 23** « Asignaciones del PGN 2026 en programas sociales de mayor impacto » : « FONAE — PYG 2,9 billones — 62 % Gobiernos Departamentales, 38 % Ministerio de Desarrollo Social » ; texte : « Fondo Nacional de Alimentación Escolar (FONAE), con una asignación de PYG 2,9 billones para la alimentación escolar distribuida entre gobiernos departamentales y el MDS ». **Sans effectif ni nombre de rations.** Fuente : « SIPP - DGP, MEF ».
- `mef/ifp-2026.pdf` (PDF p. 80-81 ; texte p. 59 du rapport), **Tabla 27** « Asignaciones del Proyecto Ejecutivo del PGN 2027 en programas sociales de mayor impacto » : « **Hambre Cero — PYG 3,2 billones — 986.194 niños y niñas a nivel nacional con 335 millones de raciones** » ; texte : « el programa Hambre Cero contará con PYG 3,2 billones para atender a 986.194 alumnos mediante la provisión de 335 millones de raciones de alimentación escolar a través del MDS y los gobiernos departamentales ». Fuente : « SIPP - DGP, MEF ». Statut : **projet** de PGN 2027 (non loi).
  - Dérivés (calcul à refaire par un tiers ; **pas** des montants officiels) : 3,2 × 10¹² / 986.194 = **≈ 3,24 M ₲ par élève** (an) ; 3,2 × 10¹² / 335 × 10⁶ = **≈ 9.552 ₲ par ración** (moyenne tous repas confondus, y compris desayuno/merienda plafonnés à 2.300 ₲). Précision : « 3,2 billones » est arrondi à 0,1 ; l'écart possible est ±1,6 %.

### 2b. Textes officiels trouvés (site du programme, via Wayback)

Le site `hambrecero.gobiernodelparaguay.gov.py` n'est pas joignable en direct ; la page « Normativas » est lisible via Wayback (`/web/20260115113753/…/normativas/` et `/web/20260915185051/…/normativas-detalles/`) et liste ~150 textes (Res. CONAE 001-072/2024, 001-047/2025, 001-004/2026 ; Decretos 3899, 4365, 5601, 6414 ; Res. MDS 289/2025 « modificación de las cantidades de raciones autorizadas » ; Diseño du programme). Documents lus et versés au corpus (`mds/`) :

| Texte | Date | Contenu chiffré (citation) | Corpus ; sha256 |
|---|---|---|---|
| **Resolución CONAE N.° 053/2024** « POR LA CUAL SE APRUEBAN LOS LINEAMIENTOS PARA LOS SERVICIOS DE ALIMENTACIÓN ESCOLAR, EN EL MARCO DEL PROGRAMA DE ALIMENTACIÓN ESCOLAR HAMBRE CERO EN LAS ESCUELAS (PAE-H0) V2 » | « Asunción, 23 de octubre de 2024 » (signé Miguel Tadeo Rojas Meza, ministre-président du CONAE) ; 48 p. scannées | **Anexo 1, Tabla 1** « Precios topes por departamento, referencial para cocinando en las escuelas con intermediación para almuerzo/cena o para catering » (₲ par ration) : Alto Paraguay 18.924 ; Alto Paraná 12.468 ; Amambay 13.169 ; Boquerón 15.300 ; Caaguazú 12.454 ; Caazapá 12.437 ; Canindeyú 13.169 ; **Central 12.236** ; Concepción 13.003 ; Cordillera 12.400 ; Guairá 12.423 ; Itapúa 12.657 ; Ñeembucú 13.600 ; Misiones 12.414 ; Paraguarí 12.420 ; Presidente Hayes 14.580 ; San Pedro 14.450. **Tabla 2** « Precio tope referencial para desayuno/merienda » : « Ciudades en general **2.300** ». **Cuadro 1** (p. 15 du PDF, lu à l'image) : desayuno 20 %, colación 10 %, **almuerzo 25 % del VCT** (valor calórico total), merienda 20 %, cena 25 % (« Fuente : OMS, 1985 ») ; Cuadro 2 : apport énergétique par niveau (ex. 2-5 ans 1200 kcal fille / 1300 garçon ; EEB 1er cycle 1400/1500 ; 2e 1900/2100 ; 3e cycle et EM 2050/2500) ; « una variación de ±10 % sobre las calorías estipuladas ». Le corps (p. ~5) dit que le prix de référence doit « considerar los precios establecidos en el Anexo 1 » et que, si le prix référentiel obtenu dépasse celui de l'Anexo 1, l'Anexo 1 s'applique (OCR coupé : formule à confirmer sur l'image p. 5-6) | `mds/conae-resolucion-053-2024-lineamientos-pae-h0-v2.pdf` ; `https://hambrecero.gobiernodelparaguay.gov.py/wp-content/uploads/2024/10/CONAE-053-24-SE-APRUEBAN-LOS-LINEAMIENTOS-…-ESCUELAS.pdf` (Wayback 20260915185051) |
| **Resolución CONAE N.° 001/2025** « POR LA CUAL SE DISPONE DEL TOPE HASTA EL CINCO POR CIENTO (5 %) PARA EL AUMENTO DE LOS PRECIOS A SER ADJUDICADOS CON RELACIÓN AL PRECIO REFERENCIAL APROBADO POR EL CONSEJO NACIONAL DE ALIMENTACIÓN ESCOLAR (CONAE) » | « Asunción, 29 de enero de 2025 » | Art. 1 (OCR ; mots coupés) : les gouvernorats lançant l'appel d'offres (LPN) des 173 districts pour 2025 ne peuvent adjuger qu'**au plus 5 % au-dessus du prix de référence** approuvé par le CONAE ; art. 2 : ceux qui ont déjà adjugé s'ajustent. Considérant : Ley 7408/2024 (PGN 2025), Decreto 3248/2025 | `mds/conae-resolucion-001-2025-tope-5pct-precios.pdf` |
| **Resolución CONAE N.° 022/2025** (budget 2025 des 173 districts) | « Fernando de la Mora, 20 de febrero de 2025 » | Art. 1 : « presupuesto para el año 2025 … para ciento setenta y tres distritos, en un monto de ₲. **1.529.100.249.050** » ; art. 2 : ampliación du PGN 2025 « por un monto de ₲. **387.180.231.879** ». Anexo I : budget par gouvernorat (ex. Alto Paraná 340.039.558.612 nécessaires / 219.812.035.244 au PGN 2025). **Montants par gouvernorat, pas par élève** | `mds/conae-resolucion-022-2025-pgn-2025.pdf` (texte natif) |
| **MDS, « Hambre Cero — Informaciones generales »** (10 p., PPT) | publié 2025 (copie Wayback 2026-01-15) | « **2025 : Matrícula 977.262 ; Raciones 175.907.160** ; 7.038 instituciones ; todas las instituciones del sector oficial del nivel inicial hasta el noveno grado » ; 2024 : « al menos 408.000 estudiantes, en 2.627 instituciones … 90 distritos » ; estimation FONAE (août 2024-juillet 2027) : « AÑO 2024 USD 69 millones ; AÑO 2025 USD 375 millones ; total 2024-2027 USD 1.035 millones » ; « durante los 180 días del calendario escolar » | `mds/hambre-cero-informaciones-generales-2025.pdf` |

Contrôle arithmétique : 977.262 × 180 = 175.907.160 (exact) → les « raciones » 2025 de la fiche MDS sont **180 rations par élève et par an** (une ration par jour de classe). Donc, pour le seul repas principal : plafond Central 12.236 ₲ × 180 ≈ 2,20 M ₲/élève/an (indicatif : plafond de prix, pas un coût payé ; hors desayuno/merienda).

### 2c. Presse (secondaire ; indices seulement, non à citer comme source de droit)

- Diario Paraguayo (repris d'Última Hora), 02-11-2026 : vice-ministre MDS Raúl Antonio Ramírez : coût moyen « alrededor de USD 3 por alumno, aproximadamente G. 18.000 » **par repas/jour** ; « los precios establecidos en las adjudicaciones del 2024 continúan vigentes » ; l'étude de l'ONG ReAcción (cité) : coût annuel par élève 2 M ₲ (2025, 968.948 élèves) → 3,1 M ₲ (2026, 1.044.816 élèves, RUE). Situfin (MEF) : dépense janvier-septembre 481.000 M ₲ (2025) → 893.000 M ₲ (2026). Le « 18.000 ₲ » n'est pas retrouvé dans un texte officiel.
- ABC Color 23-11-2026 : « los precios estandarizados se mantienen entre 2025 y 2027 sin aumentos » (annonce MDS, non lue à la source).

### 2d. Conclusion du point 2

Il **n'existe pas de montant par élève** fixé par un texte officiel lu. Le seul « prix unitaire » officiel est le **prix plafond par ration** (Res. CONAE 053/2024, Anexo 1 : 12.236 à 18.924 ₲ pour almuerzo/cena selon le département ; 2.300 ₲ pour desayuno/merienda), à relever de +5 % au maximum à l'adjudication 2025 (Res. 001/2025). La phrase du chapitre pauvreté (`site/{es,en}/cadre/_pauvrete.qmd`, l. 124 et 134) sur la « Resolución CONAE 53/2024 » fixant l'almuerzo à 25 % de l'apport énergétique est **confirmée** : Cuadro 1, almuerzo 25 % del VCT. Le texte de la Res. 053 ne dit **pas** « valorado a partir de la canasta » : cette valorisation est une méthode de l'INE (déjà citée à `ine_pobreza_monetaria_2025`, non relue ici).
Clés proposées : `conae_res_053_2024` (anexo 1, cuadro 1), `conae_res_001_2025`, `conae_res_022_2025`, `mds_hambre_cero_informaciones_2025`, `mef_ifp_2026` / `mef_ifp_2025` (Tablas 27 / 23) — à vérifier contre `references.json`. Intégration : chapitre prestations Hambre Cero, après la phrase « une ración par jour de classe, 180 jours » : « [@mds_hambre_cero_informaciones_2025] » ; prix plafond : « [@conae_res_053_2024, anexo 1] ».

## Point 3 — Fondo de Reserva IPS

### 3a. Définition comptable (tranché)

`ips/cgr-ips-auditoria-financiera-2022.jina.md` (CGR, informe final sur le bilan IPS 2022, remis par Nota CGR 4365 ; 122 p. ; URL `https://portal.ips.gov.py/sistemas/ipsportal/archivos/archivos/1697214573.pdf`, 13-10-2023) : le bilan consolidé (« Consolidado al 31/12/22 » vs « 31/12/21 ») comporte au patrimoine net la rubrique **« 83 RESERVAS ESPECIALES — 15.597.592.933.222 (2022) ; 14.819.840.848.201 (2021) »**, sous-rubrique « 831 Reservas Técnicas », compte **« 83102 Fondo de Jubilaciones y Pensiones »** aux **mêmes montants** (l. 2006 ; OCR bruité mais les chiffres sont recoupés ci-dessous). Les mêmes valeurs figurent dans le tableau « HISTÓRICO FONDO DE RESERVA DEL 2013 AL 2022 » de l'`ips-anuario-estadistico-2022.jina.md` (l. 6925-6931 : 2021 = ₲ 14.819.840.848.201 ; 2022 = ₲ 15.597.592.933.222). **Conclusion : « Fondo de Reserva » (Anuario IPS) = « Reservas Técnicas — Fondo de Jubilaciones y Pensiones » du bilan consolidé, valeur de **stock au 31 décembre** (l'en-tête du tableau voisin de l'Anuario donne les colonnes « 30/12/2022 [sic], 31/12/2021, 31/12/2020, 31/12/2019 »).** La date de clôture est donc la **fin de l'exercice** ; l'exercice coïncide avec l'année civile (Ley 98/1992, art. 7 : « El ejercicio financiero del Instituto coincidirá con el año calendario »).
Même rubrique d'une autre nature : « 426 Fondo de Previsiones » 3.143.550.250.293 (2022) / 3.225.619.175.823 (2021) : **fonds de prévisions**, distinct (alimenté 25 % ajustement + 5 % imprévus, ci-dessous) ; ne pas l'additionner sans le dire.

### 3b. Texte légal (compilation IPS 412 p., `ips/ips-compilacion-decretos-leyes-1737376516.jina.md`)

- **Ley 98/1992** (« QUE ESTABLECE EL REGIMEN UNIFICADO DE JUBILACIONES Y PENSIONES… », « Pág. 134 de 412 » ; l. 3796-3816), **art. 7** : « El ejercicio financiero del Instituto coincidirá con el año calendario. Al término de cada ejercicio, se elaborará el Balance General y el Estado de las Cuentas de Resultados, los que el Presidente del Instituto someterá a estudio y aprobación del Consejo de Administración antes del 31 de marzo de cada año. En caso de producirse superávit … distribución : a) **RESERVAS TECNICAS** — Fondo Común de Jubilaciones y Pensiones 70 % ; b) **FONDO DE PREVISIONES** — Para ajuste de Jubilaciones y Pensiones 25 % ; Para imprevistos 5 % ». Art. 13 h) (Ley 98/1992, l. 3500) : le Conseil d'administration doit « Acordar las inversiones de las Reservas Técnicas del Instituto ».
- **Art. 27 (modifié, Ley 98/1992 ; l. 3582)** : « El Consejo de Administración dispondrá la elaboración de un programa de Inversiones y Colocaciones financieras de las reservas del Instituto a fin de preservar el valor de las mismas. Las rentas generadas por las mismas será destinada a reforzar el Fondo Común de Jubilaciones y Pensiones… » ; « El Instituto no concederá préstamo al Estado, ni a los entes descentralizados, ni a las municipalidades ». Texte d'origine du DL 1860/1950 (compilation, l. 386-388 ; « Pág. 15 de 412 ») : étude actuarielle annuelle « de las Reservas Técnicas o Fondo Común de Jubilaciones y Pensiones », terminée « a más tardar para el 31 de marzo de cada año » (« grado de solvencia de dichas Reservas Técnicas »).
- **Le texte légal n'emploie pas « Fondo de Reserva »** : il parle de « Reservas Técnicas » = « Fondo Común de Jubilaciones y Pensiones » ; « Fondo de Reserva » est l'étiquette comptable/statistique de l'Anuario. À écrire ainsi au chapitre.
- **Distinction avec IFP 2025 Tabla 10** (lot X 4b) : actifs financiers **liquides** (DGCP, ~4,6 billones ₲, 30-11-2025) ≠ stock du Fondo de Reserva (17,8 billones ₲, 2025 : placements compris). Cette note donne la raison : le Fondo est un **poste de patrimoine net** (contrepartie d'actifs variés, immobilisations et placements, non seulement liquidités).

Clé : `cgr_ips_auditoria_2022` / `py-cgr-ips-auditoria-financiera-2022` (voir candidates), `ips_ley98_1992` (compilation, art. 7 ; la clé de la Ley 98/1992 peut déjà exister).

## Point 4 — Decreto-Ley 444/1967 : texte primaire

Pistes essayées (26-12-2026) :

| Piste | Résultat |
|---|---|
| `morinigoyasociados.com.py/todas_disposiciones/anteriores_al_80/decreto%20ley/1960/decreto_ley_444_67.htm` (URL exacte vue en recherche) | Le site a été refondu (Next.js) : la page renvoie **404** (« Esta ruta no está disponible o fue actualizada ») |
| Wayback de cette page (API `available`, avec et sans `www`) | **aucun instantané** |
| Compilation IPS 361 p. `…/transparencias/1600696993.pdf` (direct) | injoignable ; Wayback `20201023032404` : copie **tronquée à 1 MiB** (`x-archive-orig-x-crawler-content-length: 2456168` ; 3 essais, `id_` et non), réparée par `mutool clean` (361 p., texte récupéré). **L'index (p. 1-3) saute de la Ley 1.085/65 à la Ley 253/71** : le DL 444/1967 et le DL 103/1956 n'y figurent **pas** (aucune occurrence de « 444 » dans le texte récupéré). Même constat que la compilation de 412 p. (lot X) |
| `leyes.com.py/buscar/?c=89&td=all_1` | **403** (page vue en recherche, son extrait donne l'intitulé : « Por el cual se establece un aporte patronal adicional de medio por ciento (0,50 %) al Instituto de Previsión Social, destinado a sufragar gastos de… ») |
| `digestolegislativo.gov.py/archivos/file/ley IPS texto odenado(1).pdf` | **522** (hors ligne) ; l'extrait de recherche d'une « Carta orgánica 2013-texto » dit : « el Decreto Ley Nº 444/67 estableció un nuevo aporte patronal adicional a favor del mismo Ministerio, del medio por ciento (0.50 %), pero destinado a sufragar gastos de la… » (commentaire, non primaire) |
| Scribd (« Proyecto Modificación Carta Orgánica IPS ») | écran « Client Challenge » (illisible) ; extrait identique au précédent |
| `silpy.congreso.gov.py/web/descarga/respuestapedidoinforme-123001` | injoignable (rappel : SILpy) |
| Baselegal `docs/fc5d9776-…` (Ley 427/1973) | lisible (HTML, 40 Ko) : rappelle « 444 del 2 de enero de 1967 » dans l'art. de la Ley 427/73 (cuota patronal : « el uno y medio por ciento al Ministerio de Salud Pública … conforme a las leyes Nros. 103 … y No. 444 del 2 de enero de 1967 ») — **référence secondaire de loi à loi**, pas le texte. Ley 432/1973 (paludisme, 0,50 %, 01-04-1974 → 31-03-1979) lue dans la compilation IPS de 361 p. (art. 1-3) : distincte du DL 444 |
| Gaceta `buscarContenidos` | non relancé (lot X : vide pour 444/1967 et 103/1956) |

**Statut : indécidable pour le texte primaire.** Ce qu'on a de primaire : (i) la **Ley 427/1973** (via Baselegal) et la Ley 98/1992 art. 2 (lot X) qui citent « Ley/Decreto-Ley No. 444 del 2 de enero de 1967 » comme source des 1,5 % MSPBS ; (ii) l'intitulé du DL 444 (aporte patronal adicional de 0,50 % destiné à la campagne de médecine préventive). L'affirmation « 1 % + 0,5 % = 1,5 % » reste établie (lot X) ; la **rédaction** du DL 444 reste non lue.
Pistes restantes : Registro Oficial de janvier 1967 (Gaceta Oficial 1967 : index pauvre) ; **BACN** (fiche du DL 444 ; injoignable en direct, essayer Wayback d'une URL `bacn.gov.py/leyes-paraguayas/<id>/…` trouvée par recherche) ; Biblioteca du Congreso (microformes) ; `leyes.com.py` depuis un autre accès.

## Point 5 — Ley 125/1991 : modifications 1992-2004

Pas de progrès décisif ; trace des essais (à joindre à la fiche du lot V 4a) :

- **BACN** `leyes-paraguayas/2345/ley-n-125-establece-el-nuevo-regimen-tributario` : injoignable en direct (522) ; copie Wayback `20261124000241` lue (**zstd**, 209 k caractères de texte) : **texte seul, sans liste de « modificaciones »** (aucune mention de loi modificatrice dans la page).
- **Baselegal** `docs/67a21afd-ebb5-11e9-aeeb-525400c761ca` (HTML lisible) : en-tête « Derogado por : Artículo 153 de Ley 6380/2019 » ; l'art. 3 porte « Modificado por : Artículo 3 de LEY N° 2421/2004 » ; les autres « Modificado por » vus : art. 4 Ley 2421/2004 ; art. 1 Ley 5061/2013 (liste complète derrière la connexion ; texte coupé). **Rien d'antérieur à 2004** n'y apparaît (cohérent avec le lot V : DNIT ne liste que 2004, 2012, 2013, 2015).
- Gaceta : requêtes du lot V (types 1218, 1992-2004) seules : Ley 170/1993 (DL 36/1992, sanctions de la défraudation, Ley 125/91). Non relancées.
- Pour mémoire : l'art. 254 « Derogaciones expresas » de la Ley 125 (copie BACN Wayback) énumère les lois fiscales abrogées (DL 449 du 29-03-1967, etc.) : utile pour le point « régime antérieur », non exploité ici.
- Pistes non suivies : MEF `Comparación Ley 125-1991 – Ley 2.421-2004` (déjà au corpus : `mef/comparacion-ley125-ley2421.pdf`, couvre 2004) ; DNIT « Ley 125-91.pdf » du portail (`dnit.gov.py/documents/20123/399318/Ley+125-91.pdf/…`, texte consolidé, injoignable) ; Wayback du portail DNIT « Impuestos anteriores ».

**Statut : indécidable** ; aucune correction de chapitre ; le constat « Libro I sans impôt sur salaires » ne dépend que du texte d'origine (lot J, Q1).

## Références candidates (CSL-JSON, à verser par `ppg-bibliography`)

Doublons possibles non vérifiés dans `references.json` (lecture seule) : `ley7264_2024`, `decreto1584_2024`, `ley98_1992`, `ine_pobreza_monetaria_2025`.

```json
[
 {"id":"py-conae-res-053-2024","type":"legislation","title":"Resolución CONAE N.° 053/2024 por la cual se aprueban los lineamientos para los servicios de alimentación escolar, en el marco del Programa de Alimentación Escolar Hambre Cero en las Escuelas (PAE-H0) V2","authority":"Consejo Nacional de Alimentación Escolar (CONAE), Ministerio de Desarrollo Social","issued":{"date-parts":[[2024,10,23]]},"URL":"https://hambrecero.gobiernodelparaguay.gov.py/wp-content/uploads/2024/10/CONAE-053-24-SE-APRUEBAN-LOS-LINEAMIENTOS-PARA-LOS-SERVICIOS-DE-ALIMENTACION-ESCOLAR-EN-EL-MARCO-DEL-PROGRAMA-HAMBRE-CERO-EN-LAS-ESCUELAS.pdf","note":"Anexo 1 (precios topes), cuadro 1 (distribución del VCT). Copie Wayback 20260915185051"},
 {"id":"py-conae-res-001-2025","type":"legislation","title":"Resolución CONAE N.° 001/2025 por la cual se dispone del tope hasta el cinco por ciento (5 %) para el aumento de los precios a ser adjudicados con relación al precio referencial aprobado por el CONAE","authority":"Consejo Nacional de Alimentación Escolar (CONAE)","issued":{"date-parts":[[2025,1,29]]},"URL":"https://hambrecero.gobiernodelparaguay.gov.py/wp-content/uploads/2025/03/RESOLUCION-001-2025-POR-LA-CUAL-SE-DISPONE-DEL-TOPE-HASTA-EL-CINCO-POR-CIENTO-PARA-EL-AUMENTO-DE-LOS-PRECIOS-A-SER-ADJUDICADOS.pdf"},
 {"id":"py-conae-res-022-2025","type":"legislation","title":"Resolución CONAE N.° 022/2025 por la cual se establece el presupuesto para el año 2025 del Programa de Alimentación Escolar Hambre Cero en las Escuelas … para ciento setenta y tres distritos y se solicita la ampliación presupuestaria del PGN 2025","authority":"Consejo Nacional de Alimentación Escolar (CONAE)","issued":{"date-parts":[[2025,2,20]]},"URL":"https://hambrecero.gobiernodelparaguay.gov.py/wp-content/uploads/2025/03/RESOLUCION-022-2025-POR-CUAL-SE-ESTABLECE-EL-PGN-2025-CONAE-Y-SE-AMPLIA-VMPS-37-MEI-126.pdf"},
 {"id":"py-mds-hambre-cero-informaciones-generales-2025","type":"report","title":"Hambre Cero en las Escuelas — Informaciones generales","author":[{"literal":"Ministerio de Desarrollo Social"}],"issued":{"date-parts":[[2025]]},"URL":"https://hambrecero.gobiernodelparaguay.gov.py/wp-content/uploads/2025/03/HAMBRE-CERO_INFORMACIONES-GENERALES.pdf","note":"Matrícula 2025 977.262 ; raciones 175.907.160. Copie Wayback 20260115113753"},
 {"id":"py-mef-ifp-2026","type":"report","title":"Informe de las Finanzas Públicas 2026 (Tabla 27 : Hambre Cero, Proyecto PGN 2027)","author":[{"literal":"Ministerio de Economía y Finanzas"}],"issued":{"date-parts":[[2026]]},"note":"Corpus mef/ifp-2026.pdf, PDF p. 80-81"},
 {"id":"py-cgr-ips-auditoria-financiera-2022","type":"report","title":"Informe final de auditoría financiera y de cumplimiento al Instituto de Previsión Social, ejercicio fiscal 2022 (Resolución CGR, remitido por Nota CGR 4365)","author":[{"literal":"Contraloría General de la República"}],"issued":{"date-parts":[[2023,10,13]]},"URL":"https://portal.ips.gov.py/sistemas/ipsportal/archivos/archivos/1697214573.pdf","note":"Bilan consolidé 31-12-2022 / 31-12-2021 : 83 Reservas especiales, 831 Reservas técnicas, 83102 Fondo de Jubilaciones y Pensiones"},
 {"id":"py-ley-98-1992","type":"legislation","title":"Ley N° 98/92 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50, aprobado por Ley N° 375/56","authority":"Congreso de la Nación Paraguaya","issued":{"date-parts":[[1992,12,31]]},"URL":"https://portal.ips.gov.py/sistemas/ipsportal/archivos/archivos/1737376516.pdf","note":"Art. 7 (ejercicio financiero, reservas técnicas, fondo de previsiones), art. 27 ; compilation IPS, p. 134 de 412"},
 {"id":"py-ley-427-1973","type":"legislation","title":"Ley N° 427/1973 que modifica y amplía las leyes N° 375 del 27 de agosto de 1956 y 1085 del 8 de setiembre de 1965, del Instituto de Previsión Social","authority":"Congreso de la Nación Paraguaya","issued":{"date-parts":[[1973]]},"URL":"https://baselegal.com.py/docs/fc5d9776-3013-11eb-a564-525400c761ca","note":"Cite « Ley No. 444 del 2 de enero de 1967 » ; relais Baselegal, texte non vérifié sur le Registro Oficial"}
]
```

## Notions à glossaire

- « precio tope » / « precio referencial » (Hambre Cero, Res. CONAE 053/2024 Anexo 1) ; « ración » ; « almuerzo / desayuno / merienda / colación / cena » ; « VCT » (valor calórico total) ; « Cocinando en las Escuelas » vs « Plato servido (Catering) » ; « PAE-H0 » (Programa de Alimentación Escolar Hambre Cero) ; « Registro Único del Estudiante (RUE) ».
- « Reservas Técnicas », « Fondo Común de Jubilaciones y Pensiones », « Fondo de Previsiones » (Ley 98/1992 art. 7) ; « Fondo de Reserva » (étiquette comptable de l'Anuario IPS) ; « Reservas Especiales » (cuenta 83, bilan consolidé IPS).

## Lacunes

- Hambre Cero : **aucun montant par élève** dans un texte officiel ; le coût « 18.000 ₲ » du MDS (presse) n'a pas de pièce officielle. Prix réellement **adjugés** (≤ plafond +5 %) par gouvernorat : dans les contrats / résolutions d'approbation de projets (Res. CONAE 055-072/2024, 011-021/2025 : montants par gouvernorat, non lus). Res. CONAE 054/2024 (« se amplía la Res. 053 ») et Res. MDS 289/2025 (quantité de rations) : le Wayback a renvoyé une page HTML (pas le PDF) ; à reprendre. « Diseño Hambre Cero » : PDF Wayback illisible (en-tête cassé) ; à reprendre.
- Res. CONAE 053/2024 : formule exacte du passage « precio establecido en el Anexo 1 » (p. 5-6) non confirmée sur l'image (OCR coupé).
- PGN 2026 (Ley 7609) : tableau par programme (montant FONAE / Hambre Cero) non repéré dans le PDF versé (le texte de loi seul).
- Fondo de Reserva : composition par placement (liquidités, titres, immeubles) non lue ; date de **première** constitution du Fondo non établie (la Ley 98/1992 art. 7 donne seulement la règle de dotation par le superávit).
- DL 444/1967 et DL 103/1956 : texte primaire non lu.
- Ley 125/1991 : modifications 1992-2004 non exhaustives.

## Recherches infructueuses (fiches rejouables)

- **py-fiche-dl444-1967** (proposée) — objet : Decreto-Ley 444 du 02-01-1967 (aporte patronal 0,50 % IPS, médecine préventive). Où : BACN, Gaceta Oficial 1967, leyes.com.py, morinigoyasociados, compilation IPS 361 p., Wayback. Requêtes lancées (26-12-2026) : URL morinigoyasociados exacte (404) ; Wayback `available` morinigoyasociados (vide) ; `1600696993.pdf` Wayback 20201023032404 (tronqué, index sans le DL 444) ; leyes.com.py (403) ; digestolegislativo (522) ; Baselegal Ley 427/1973 (référence seulement). Couverture : copies Wayback tronquées ; Gaceta : index pauvre avant 2000. Silence ≠ inexistence.
- **py-fiche-ley125-modifs-1992-2004** (lot V 4a mise à jour) — ajout : BACN Wayback 20261124000241 (texte seul), Baselegal « Modificado por » (2004, 2013 seulement). Voir le point 5.
- **py-fiche-hambre-cero-montant-eleve** (proposée) — objet : montant officiel par élève ou par ration. Où : PGN 2025-2026 (annexes), IFP 2025/2026, résolutions CONAE 2024-2026, Res. MDS, portail `hambrecero.gobiernodelparaguay.gov.py` (Wayback). Requêtes : PGN 2026 (texte de loi : négatif) ; IFP 2025 Tabla 23, IFP 2026 Tabla 27 (montants globaux) ; Res. CONAE 053/2024 Anexo 1 (positif : prix plafonds) ; 001/2025 ; 022/2025. Couverture : normativas jusqu'à Res. CONAE 004/2026 (liste du 15-01-2026 et du 15-09-2026), textes de 2024 non lus : 054/2024, MDS 289/2025.
- **Technique à verser au guide de recherche** : (1) la page « Normativas » du portail du programme est listable via Wayback (`/web/<ts>/…/normativas/` puis `id_/` pour chaque PDF) ; (2) les Wayback de certains PDF sont tronqués à 1 MiB (`x-archive-orig-x-crawler-content-length` dans l'en-tête) : `mutool clean` récupère les pages complètes de la partie capturée ; (3) les pages BACN en Wayback sont servies en **zstd** (`zstd -dc`).

## Corpus versé (26-12-2026, via `ppg-capture`, provenance au `provenance.csv` de `mds/`)

`mds/conae-resolucion-053-2024-lineamientos-pae-h0-v2.pdf` (6,1 Mo, 48 p. scannées) ; `mds/conae-resolucion-001-2025-tope-5pct-precios.pdf` (1 p. scannée) ; `mds/conae-resolucion-022-2025-pgn-2025.pdf` (2 p., texte natif) ; `mds/hambre-cero-informaciones-generales-2025.pdf` (10 p.). Origine : Wayback (`/web/20260915185051id_/` et `/web/20260115113753id_/`) du site officiel du programme. Non versés : copies de travail du bilan IPS (déjà au corpus), compilation IPS 361 p. tronquée.

## Reports

Res. CONAE 054/2024 et Res. MDS 289/2025 (PDF réel) ; « Diseño Hambre Cero » ; résolutions d'approbation des projets par gouvernorat (prix adjugés) ; annexe budgétaire du PGN 2026 ; texte primaire DL 444/1967 et DL 103/1956 ; liste des modifications de la Ley 125/1991 (1992-2004) ; composition par placement du Fondo de Reserva IPS ; relecture sur l'image de la p. 5-6 de la Res. CONAE 053.
