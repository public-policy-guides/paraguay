# Recherches : lot P (IPS : tabla de aportes, anuarios, compilation légale, MTESS 507/2024), 2026-12-26

Chapitre visé : `cotisations_sociales/_ips.qmd`. Aucun .qmd ni `references.json` modifié.
Copies : `~/data/policy-guides-sources/paraguay/corpus/ips/` (PROVENANCE.md, sha256) ; `corpus/mtess/resolucion-mtess-507-2024-arp.pdf`.
Statuts : **V** = lu sur la pièce primaire (page citée) ; **V-sec** = relais ; **NV** = non vérifié.

## 0. Accès (techniques nouvelles, à verser au guide de recherche)
- Portail IPS : lisible par `https://r.jina.ai/<URL>` (PDF convertis en texte ; graphiques perdus). Binaire PDF non obtenu.
- **Images du portail : `https://wsrv.nl/?url=portal.ips.gov.py/...jpg`** (proxy d'images public) renvoie l'image entière. La capture jina (`screenshot`) des .jpg échoue ; le `pageshot` de la page coupe les tableaux.
- Pages utiles : c=372 (tabla de aportes, 4 images), c=289 (**Anuarios estadísticos 2014-2025**, liens PDF), c=280 (informes de gestión, renvoie à c=289, au PEI/POI et à un Observatorio Tableau : public.tableau.com/app/profile/instituto.de.prevision.social.paraguay), c=466 (Ley 7446/2024).
- Correction de la consigne : **c=466 n'est pas la tabla de aportes** ; elle présente la Ley 7446/2024 (calcul de la jubilación). La tabla est sur c=372.

## 1. Tabla de aportes en vigueur (Q1)
Source : 4 images de c=372, « Tabla N° 1-4 de bases mínimas imponibles y porcentajes de aportes al IPS », en-tête « BASE MINIMA IMPONIBLE (BMI) – RESOLUCIÓN MTESS N° 670/2026 », Dirección de Aporte Obrero Patronal (images mises en ligne le 07-08-2026 selon l'en-tête HTTP). Copies `ips-tabla-aportes-2026-178613{5176,5214,5562,5597}.jpg`. Statut : **V** (document IPS de vulgarisation, pas une norme).
- **Tabla 1, régime général (salud + jubilación y pensión)** : trabajador **9 %**, empleador **16,5 %**, total **25,50 %** ; base mínima imponible « cotizante general » **G. 3.044.000** (30 jours, jornal 117.077), c.-à-d. le SML de la Rés. MTESS 670/2026 (Tabla 2 : « SML: G. 3.044.000 »). Bases propres : aprendices/menores 1.826.400 ; ganadero 2.283.001 ; jornalero/zafrero 2.107.386 (18 j) ; estibador marítimo 1.200.133 (10 j) ; chofer cobrador 3.996.788 ; MIPYMES 80 % 2.435.200. **Microempresario : 23 %**, sur « mayor salario de su trabajador – no menor al SML ». Magisterio privado : « base horas cátedras ».
- **Aucun plafond** n'apparaît dans les 4 tables (constat d'absence dans ce document, pas preuve juridique).
- **Aguinaldo** : la Tabla 1 recopie la définition de la « carta orgánica » : salaire = remunération totale… « exceptuando los aguinaldos ». Texte : DL 1860/50 **art. 76 a)** (compilation IPS, p. 25) — **V**. Même règle pour le temps partiel : Decreto 2817/2019, art. 9 : « Se excluyen del cálculo de la base imponible, únicamente el aguinaldo y las asignaciones familiares » (compilation, p. 362) — **V**.
- **Tabla 2, temps partiel (Ley 6339/2019)** : 9 % / 16,5 % sur le salaire minimum proratisé (16 à 32 h/semaine) + « complemento patronal Fondo de Salud » (189.662 à 105.365 G.).
- **Tabla 3, régime spécial (jubilación y pensión seulement)** : travailleurs indépendants, employeurs, représentants/directeurs/gérants, **amas de casa : 13 %** sur 3.044.000 (395.720 G.) ; « continuidad en el beneficio » **12,5 %** sur la moyenne des 36 derniers salaires, ≥ 1 SML. Fondement cité : **Ley 4933/2013** et **Resolución C.A. N° 062-014/2013** (texte de la résolution non lu : NV).
- **Tabla 4, régime spécial salud** : 10,50 % (ascendientes ; base 2 SML = 6.088.000) ; Résolution C.A. 040-033/2012 du 22-05-2012 (NV, non lue).
- **Fondement légal des taux (V, compilation IPS)** : DL 1860/50 art. 17 réécrit par **Ley 98/1992 art. 2** (p. 123-124) : a) trabajadores **9 %** ; b) empleadores **14 %** ; c) **aporte del Estado 1,5 %** des salaires ; d) magisterio 5,5 % ; i) jubilados 6 % ; n) continuidad 12,5 %… ; art. 23 : Fondo Común de Jubilaciones y Pensiones = **12,5 %** des salaires ; art. 24 : Fondo Enfermedad-Maternidad 9 %, Administración 1,5 %, Imprevistos = l'apport de l'État 1,5 %.
- **Les 2,5 points patronaux supplémentaires (14 → 16,5 %)** : **Ley 7446/2024** (30-12-2024), **art. 7** insère l'**art. 17 bis** : « El aporte adicional del empleador del 2,5 % previsto en las normativas que disponen el deber del IPS de actuar como agente recaudador del MSPyBS y del MTESS » devient ressource du Fondo Enfermedad-Maternidad ; **art. 9** : affectation progressive à l'IPS en 5 ans (+0,5 p.p./an), l'IPS reversant le reste au MSPyBS et au MTESS ; **art. 8** : Fondo Enfermedad-Maternidad porté à 12 % (10 % puis +0,5/an), Administración 1 % (compilation p. 411-412) — **V**. Composantes d'origine des 2,5 % repérées : Ley 432/1973, 0,5 % « sobre la cuota patronal » pour le paludisme (p. 101), prorogée par **Ley 2311/2003** jusqu'au 31-12-2008 (p. 168) ; Ley 253/1971 (SNPP), **art. 28 : 1 % des salaires** à la charge des employeurs privés, versé à l'IPS (p. 60). Le reste (≈1 % ; Ley 1652/2000 art. 7 f, SINAFOCAL ?) et les prorogations après 2008 : **NV**.
- **Indécidable ici** : la résolution du Consejo de Administración qui « fonde » la tabla. La tabla cite la Rés. MTESS 670/2026 (salaire minimum), pas une résolution du Consejo ; les taux viennent de la loi. La Rés. MTESS 670/2026 elle-même : non lue (NV).
- L'apport de l'État (1,5 %) n'apparaît pas dans la tabla (document destiné aux cotisants).

## 2. Statistiques IPS (Q2) — Anuario Estadístico Institucional (IPS, Dirección de Planificación)
Éditions 2014-2025 en ligne (c=289) ; lues : 2014, 2015, 2016, 2017, 2020, 2023, 2024, 2025. Rien avant 2014 sur le site. Pages = numéros imprimés repérés dans le texte jina (à recontrôler sur le PDF).
### 2.1 Effectifs (V, Anuario 2025)
- p. 21, « Histórico población protegida cotizantes y beneficiarios », **données de décembre** ; « Titular » = cotisants, « Beneficiario » = ayants droit (familles) :
  Titulares 2016 743.852 ; 2017 783.321 ; 2018 792.121 ; 2019 818.910 ; 2020 813.250 ; 2021 843.605 ; 2022 888.736 ; 2023 914.151 ; 2024 983.803 ; **2025 1.043.644**. Beneficiarios 2025 597.418 ; total 1.641.062.
- p. 22, cotisants par régime (déc.) : Régimen General 556.056 (2016) → 801.982 (2025) ; Régimen Especial 173.729 → 236.110 ; No contributivo 14.067 → 5.552. (Écart de 6 en 2018 entre p. 21 et p. 22 : 792.121 / 792.127, tel quel.)
- Le Régimen Especial inclut des **jubilados cotisants pour la santé** (p. 19 : JUBILADO 43.382 ; Ley 98/92 18.763 ; Magisterio oficial 37.533…) : « cotizantes » ≠ actifs. Ne pas raccorder au MTESS (Boletín : 2024) sans note de concordance.
- **Employeurs** : nombre non trouvé dans le texte jina (peut-être en graphique) : lacune.
- **Pensions** (p. 28-30) : bénéfices de jubilación y pensión, décembre 2025 : **112.637**, montant mensuel **₲ 434.543.350.157** ; jubilación ordinaria 49.562 ; proporcional 17.925 ; fallecimiento 18.766. Altas 2016-2025 (p. 34).
- Couverture (p. 23) : 25,7 % de la population ; 52 % de la PEA occupée obligée (4e trim. 2025 ; source EPHC-INE).
### 2.2 Cotisations et dépenses : deux familles, ne pas mélanger
- **(a) Comptabilité patrimoniale, « Estado de resultados », poste 5.1.2 « Cont. a la Seguridad Social »** (tous fonds, accrual, ₲) — V :
  2014 : 4.413.394.902.063 (Anuario 2014, ER au 31-12-2014) ; 2015 : 4.611.403.884.592 (Anuario 2015) ; 2017 : 5.201.379.090.528 (Anuario 2017, p. 125) ; 2018 : 6.171.744.837.248 ; 2019 : 6.274.311.342.476 ; 2020 : 7.407.996.307.305 (Anuario 2020, p. 124) ; 2021 : 6.836.644.311.057 ; 2022 : 8.459.539.488.184 ; 2023 : 9.190.697.388.591 ; 2024 : 9.396.993.953.666 ; **2025 : 11.156.921.870.150** (Anuario 2025, p. 140). 2016 : non relevé (lacune). Attention : 2023 contient aussi en « Actualizaciones » un « Ajuste Aporte s/Contrib. a la Seguridad Social » de 1.562.896.556.850 (hors 5.1.2) ; la baisse 2020→2021 est à expliquer avant usage.
- **(b) Budgétaire (recaudación, caisse), rubro 120/122 « Contribuciones a la Seguridad Social »** — V : Anuario 2015, « Ingreso por origen de cuenta » (Dirección Financiera, source SICO) : 2014 **4.023.392.308.609** (employeurs 2.276.381.276.180 ; assurés 1.747.011.032.429) ; 2015 **4.609.669.487.128** (employeurs 2.719.867.503.070 ; assurés 1.889.801.984.058). Anuario 2016 : rubro 120 recaudado 2016 **4.660.328.974.402** (budget 4.959.596.793.014). L'écart 2014 entre (a) 4.413 et (b) 4.023 Mm montre que ce sont deux concepts.
- **Par fonds (jubilaciones / salud)** : pas de ventilation des recettes trouvée. Dépense : **Actividad 3 « Gestión para jubilados y pensionados »**, obligado (Anuario 2025, p. 138) : 2016 2.288,5 ; 2017 2.114,2 ; 2018 2.409,6 ; 2019 2.679,5 ; 2020 3.020,5 ; 2021 3.361,6 ; 2022 3.845,0 ; 2023 4.480,3 ; 2024 **4.965,3** ; 2025 **5.482,1** Mm ₲ (pagado aussi donné). Le 4.965 de 2024 recoupe l'« egresos 4,965 billones » cité par Última Hora (note donnees-ips-caja-fiscal) : V maintenant pour la dépense. Fondo de Reserva (p. 139) : 17.809.996.704.998 (2025).
- Recaudación 2025 par activité / tranche de salaire (p. 24) : graphiques seulement (non lus).

## 3. Affiliés volontaires (Q3)
- **Correction** : l'affiliation volontaire relève de la **Ley 4933/2013** (« incorporación voluntaria de trabajadores independientes, empleadores, amas de casa y trabajadores domésticos al seguro social – Fondo de Jubilaciones y Pensiones », compilation p. 286), pas de la Ley 3404/2007, qui modifie l'art. 25 de la Ley 430/1973 (**continuidad** dans l'assurance, p. 192) — V.
- Anuario 2025, p. 19 (décembre 2025, Régimen especial) : trabajadores independientes **1.028** ; amas de casa **225** ; empleadores **33** ; representantes del empleador **27** ; propietarios 21 ; continuidad en el beneficio **2.391** — V (chiffres) ; l'assimilation de ces lignes aux « voluntarios Ley 4933 » est une lecture (catégories identiques à la Tabla 3), à confirmer.

## 4. Compilation « Índice – Decretos y leyes » (Q4)
`archivos/1737376516.pdf` = compilation IPS de **412 p.** (mise en ligne 20-01-2025) : index p. 1-7 puis textes intégraux, jusqu'à la Ley 7446/2024 (p. 404-412). Copie `ips-compilacion-decretos-leyes-1737376516.jina.md`. V :
- DL **17.071 du 18-02-1943** (création ; « en algunas disposiciones dice 18.071/43 », p. 47) : non reproduit.
- **DL 1860 du 01-12-1950** (p. 7-27 ; art. 17 d'origine p. 13 : travailleurs 5 %, patrons 10 %, État « uno y medio por ciento (5 %) » [sic] ; art. 20 base minimale = jornales mínimos ; art. 76 a) salaire hors aguinaldos, p. 25). Decreto 10.810/1952 (règlement, p. 28).
- **Ley 375 du 27-08-1956** (approuve le DL 1860 ; datée aussi 26-08-1956/1957 dans d'autres textes), p. 47. **Ley 537 du 20-09-1958** (magisterio), p. 48. Ley 1085/1965 (p. 52), Ley 427/1973 (p. 62), Ley 430/1973 (p. 77), **Ley 432/1973** (sanción 19-12-1973 ; 0,5 % du 01-04-1974 au 31-03-1979), p. 101 ; Ley 1286/1987 (p. 115) ; **Ley 98 du 31-12-1992** (p. 119 ; art. 2 réécrit l'art. 17, p. 123-124) ; Ley 2263/2003 (p. 164) ; **Ley 2311/2003** (prorogation au 31-12-2008 ; Diputados 25-09-2003, Senadores 06-11-2003), p. 167-168 ; Ley 3404/2007 (p. 192) ; Ley 4290/2011 (p. 240) ; Ley 4933/2013 (p. 286) ; Ley 5655/2016 (p. 309) ; Ley 6339/2019 et Decreto 2817/2019 (p. 352-362) ; Ley 6508/2020 ; Ley 7446/2024 (sanción : Diputados 17-12-2024, Senadores 18-12-2024 ; datée 30-12-2024), p. 404.
- Il n'existe **pas de texte consolidé** de la carte organique : la compilation juxtapose les lois ; l'art. 17 en vigueur = version Ley 98/1992 + art. 17 bis (Ley 7446/2024). Prorogations de la Ley 432/73 après 2008 : non trouvées dans la compilation (grep « 432 ») : NV.

## 5. MTESS (Q5)
- **Resolución MTESS N° 507/2024** — V (copie relais ARP, PDF signé numériquement 30-06-2024 et 01-07-2024 ; 23 p.) : « Por la cual se reglamenta el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado en todo el territorio de la República », Asunción, junio de 2024 ; reglamenta le **Decreto N° 1909 du 17-06-2024** (+4,4 % au 01-07-2024) ; art. 1 : salaire minimum mensuel actividades diversas no especificadas **G. 2.798.309**, jornal 107.627. Lien d'origine sur mtess.gov.py non obtenu.
- Boletín Estadístico de Seguridad Social, éditions < 2024 : **non cherché** (temps).

## Références candidates
```json
[
 {"id":"ips-anuario-estadistico-2025","type":"report","title":"Anuario Estadístico Institucional 2025","author":[{"literal":"Instituto de Previsión Social"}],"publisher":"IPS, Dirección de Planificación","issued":{"date-parts":[[2026]]},"URL":"https://portal.ips.gov.py/sistemas/ipsportal/archivos/archivos/1778069942.pdf"},
 {"id":"ips-compilacion-leyes-2025","type":"book","title":"Índice – Decretos y leyes (compilación del régimen legal del IPS)","author":[{"literal":"Instituto de Previsión Social"}],"issued":{"date-parts":[[2025,1,20]]},"URL":"https://portal.ips.gov.py/sistemas/ipsportal/archivos/archivos/1737376516.pdf"},
 {"id":"ips-tabla-aportes-2026","type":"webpage","title":"Tabla de bases mínimas imponibles y porcentajes de aportes al IPS (Resolución MTESS N° 670/2026)","author":[{"literal":"Instituto de Previsión Social, Dirección de Aporte Obrero Patronal"}],"issued":{"date-parts":[[2026,8,7]]},"URL":"https://portal.ips.gov.py/sistemas/ipsportal/contenido.php?c=372"},
 {"id":"py-ley-7446-2024","type":"legislation","title":"Ley N° 7446/2024 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social","issued":{"date-parts":[[2024,12,30]]},"URL":"https://portal.ips.gov.py/sistemas/ipsportal/archivos/archivos/1744037521.pdf"},
 {"id":"py-ley-4933-2013","type":"legislation","title":"Ley N° 4933/2013 que autoriza la incorporación voluntaria de trabajadores independientes, empleadores, amas de casa y trabajadores domésticos al Seguro Social – Fondo de Jubilaciones y Pensiones del IPS","issued":{"date-parts":[[2013]]}},
 {"id":"py-mtess-res-507-2024","type":"legislation","title":"Resolución MTESS N° 507/2024 por la cual se reglamenta el reajuste de los sueldos y jornales mínimos de trabajadores del sector privado","issued":{"date-parts":[[2024,6,30]]},"URL":"https://www.arp.org.py/images/ima2022/Resolucin_MTESS_N_507_Salarios_Mnimos.pdf"}
]
```
Vérifier avant versement : clés déjà présentes pour la Ley 98/1992, le DL 1860/1950, la Ley 7446/2024 (citée en lot N) dans `references.json`. Les anuarios 2014-2024 : une clé par édition citée (`ips-anuario-estadistico-AAAA`).

## Notions à glossaire
« base mínima imponible (BMI) » (Tabla IPS) ; « aporte obrero-patronal » (Dirección de Aporte Obrero Patronal) ; « continuidad en el beneficio/seguro » (Ley 430/1973 art. 25, mod. Ley 7446/2024 art. 5) ; « incorporación voluntaria » (Ley 4933/2013) ; « régimen general / régimen especial » (Anuario) ; « cotizante titular / beneficiario » (Anuario) ; « Fondo Común de Jubilaciones y Pensiones », « Fondo de Enfermedad-Maternidad » (DL 1860 art. 23-24).

## Reports
- Lire les Anuarios 2018, 2019, 2021, 2022 (liens c=289) pour 5.1.2 de 2016 et les ventilations ; contrôler les pages sur les PDF (binaire non obtenu).
- Rés. MTESS 670/2026 (BMI 2026) ; Rés. C.A. 062-014/2013 et 040-033/2012 (portail : resoluciones_periodos.php).
- Textes qui composent les 2,5 % patronaux (Ley 1652/2000 art. 7 f ; prorogations de la Ley 432/73 après 2008).
- Observatorio IPS (Tableau public) : séries mensuelles, non ouvert.
- Boletín Estadístico de Seguridad Social MTESS < 2024 : non cherché.
- Ventiler les cotisations par fonds : chercher dans les estados financieros / Informe actuarial FCJP 2024-2100 (toujours non obtenu).

## Lacunes
- Cotisations IPS 2010-2013 (anuarios absents du site) ; 2016 en famille (a) ; recettes par fonds ; nombre d'employeurs ; plafond (aucun dans les tables ; pas de texte qui l'abolit ou l'établit lu).
- Résolution du Consejo fondant la tabla : indécidable (la tabla ne cite que la Rés. MTESS 670/2026).
- Erreur à signaler dans la consigne/le backlog : voluntaires = Ley 4933/2013, non Ley 3404/2007.
