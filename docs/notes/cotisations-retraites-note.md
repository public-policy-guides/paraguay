# Note documentaire — Cotisations sociales (IPS) et retraites (IPS, Caja Fiscal)

Volumes *cotisations_sociales* et *retraites*. Passe du **2026-12-18** (budget 45 min). Date de consultation de toutes les sources ci-dessous : **2026-12-18**.
Statuts : **V** = texte primaire ouvert et lu (article cité) ; **V-sec** = source officielle non législative (MEF, MTESS) lue ; **NV** = non vérifié (extrait de recherche, presse, texte non ouvert). Aucun fichier du dépôt modifié hors cette note.
Textes téléchargés dans `/tmp/cr/` (non versionné, volatile). **Les PDF de la Gaceta de 2024 et 2026 sont des scans** : lecture par OCR (tesseract `fra`, pas de pack `spa` installé) ; pour la Ley 7633, recoupé avec le texte HTML de la BACN (V). Les accents sont perdus à l'OCR, pas le sens ; les nombres ont été relus à l'image pour l'art. 2 de la Ley 7446.
**Non joignable depuis ce poste** : portail IPS (`portal.ips.gov.py`, curl HTTP 000 et `web_fetch` en échec, le 2026-12-18), DNIT, SILpy. La « tabla de aportes » de l'IPS n'a donc **pas** été ouverte : les taux sont vérifiés sur la **loi** (Ley 98/1992, Ley 5407/2015), pas sur la table.

## 0. Résultats clés

1. **Taux du régime général : 9 % salarié + 14 % employeur = 23 %**, fixés par l'art. 17 a) et b) du Decreto-Ley 1860/1950 dans la rédaction de la **Ley 98/1992, art. 2** (V, BACN). S'y ajoute un **2,5 % patronal additionnel** (collecté par l'IPS pour d'autres entités) : total employeur 16,5 %, total 25,5 %. Le **fondement légal initial du 2,5 % n'est pas établi sur pièce** (la Ley 7446, art. 7, le désigne seulement comme « aporte adicional del empleador del 2,5 % previsto en las normativas que disponen el deber del IPS de actuar como agente recaudador du MSPyBS et du MTESS »). Voir §2.3 et lacunes.
2. **Calendrier de récupération du 2,5 % : écart avec MICROPAR.** La Ley 7446 (art. 9) prévoit **5 ans, +0,5 point par an, à partir de l'exercice suivant la promulgation** (promulgation 30-12-2024 → exercice 2025). Lecture littérale : 0,5 (2025), 1,0 (2026), 1,5 (2027), 2,0 (2028), **2,5 (2029)**. L'art. 24 modifié (fonds maladie-maternité : 10 % en 2025, +0,5 point par an pendant 4 exercices) confirme l'horizon 5 ans (12 % en 2029). MICROPAR écrit « 2,5 complets en 2028 » (presse, Última Hora 26-05-2025, NV) et son paramètre `tasa_patronal_mspbs` tombe à 0 en 2028 : **incompatible avec la loi** (il resterait 0,5 en 2028).
3. **Base de calcul de la pension IPS : 36 → 120 mois** (Ley 7446, art. 2, 3 et 6) : confirmé, **à raison d'un mois par mois de vigence** ; vigence au lendemain de la publication (art. 12), publication Gaceta N° 269 du 30-12-2024. Les 36 derniers mois sont en valeur nominale, les mois antérieurs actualisés par l'IPC (art. 6 b, c) ; option transitoire de la base de 120 mois entière « à la demande de l'intéressé » (art. 6 a).
4. **Écart MICROPAR sur l'invalidité** : MICROPAR (§13) donne « 50 % + 1,5 point par 50 semaines au-delà de 150 semaines » : c'est le texte de **1992** (Ley 98, art. 61). La Ley 7446 (art. 3) dit : **50 % de la moyenne des 120 derniers mois + 1,5 point par année de cotisation au-delà de 3 ans**, jusqu'à 100 %.
5. **Caja Fiscal : la Ley 7633 est en vigueur dès sa promulgation et sa publication, le 18-03-2026** (art. 24 ; BACN : promulgation et publication 18-03-2026), et non « à partir d'avril 2026 » (MICROPAR). Taux : 16 % (secteurs excédentaires) / 19 % (secteurs déficitaires) pour l'affilié ; 10 % « Estado empleador » (art. 4). **La loi ne liste pas les secteurs déficitaires** : elle les définit par le résultat de l'exercice précédent (art. 3 f). Voir §4.3.
6. **Le « aporte del 16 % » n'est plus partout** : Ley 2345/2003, art. 1 (16 % pour tous les programmes) est **abrogé** par la Ley 7633 art. 21 a).
7. **La cotisation de 6 % des retraités au titre de la santé** (MICROPAR : « CALIBRAR hasta citar la norma ») a sa base légale : **Ley 98/1992 art. 2 (art. 17 i) du DL 1860/50) : « cuota del beneficiario de Jubilaciones y Pensiones, 6 % del monto de los respectivos beneficios »** (V). Non vérifié qu'elle n'ait pas été modifiée depuis (voir lacunes).

## 1. Lignée datée des textes (IPS)

| Date | Texte | Contenu utile | Statut |
|---|---|---|---|
| 18-02-1943 | Decreto-Ley N° 17.071 | Création de l'Instituto de Previsión Social (intitulé tel que cité dans la Ley 7446, art. 1 : « Decreto Ley N° 17.071, del 18 de febrero de 1943 de creación del Instituto de Previsión Social ») | V (citation indirecte) ; texte NV |
| 1-12-1950 | Decreto-Ley N° 1860 « por el cual se modifica el Decreto Ley N° 17.071 », approuvé par **Ley N° 375/1956** (27-08-1956 selon la Ley 98, art. 2) | Carte organique : art. 17 (ressources), 23-24 (fonds), 59-62 (prestations) | V (via les modifications) ; texte original NV (Ley 375/1956 absente du catalogue Gaceta : `aucun ley n°375/1956`) |
| 20-09-1958, 28-12-1973, 4-12-1987 | Leyes 537, 430, 1286 | Lois complémentaires (maternité ; pensions complémentaires Ley 430/73 ; Ley 1286/1987) | cités par le titre de la Ley 98 (V) ; textes NV |
| Ley 98/1992 | « Régimen unificado de jubilaciones y pensiones » ; BACN : promulgation 03-12-1992, publication 22-12-1992 ; sanction par le Sénat le 10-12-1992 (le Sénat sanctionne après la date de « promulgation » de la fiche : **incohérence de la fiche BACN**, ne pas citer la date de promulgation sans la Gaceta) ; les Leyes 3404 et 7446 la citent « de fecha 31 de diciembre de 1992 » | Art. 2 réécrit les art. 2, 6-13, 17, 23, 24, 26-28, 30, 33, 59-68, 74, 77-79, 84 du DL 1860/50 : **taux 9 %/14 %**, fonds, âges et taux de remplacement ; art. 4 réécrit les art. 14, 23, 25 de la Ley 430/73 | **V** (BACN, `bacn.gov.py/leyes-paraguayas/4394/ley-n-98`) ; Gaceta de 1992 non ouverte |
| 2003-12-24 | Ley 2345/2003 (Caja Fiscal) | voir §4 | V (Gaceta N° 250 bis du 30-12-2003) |
| 07-12-2007 | **Ley 3404/2007** (Gaceta N° 84, 30-04-2008 ; Sénat 13-11-2007, Diputados 22-11-2007) | Réécrit l'art. 25 de la Ley 430/73 (continuité volontaire, 12,5 %) | V (Gaceta, texte de l'art. 1 partiellement lu : alinéas b-e) |
| 2011 | Ley 4290/2011 (Gaceta N° 67, 06-04-2011) | « reconocimiento de servicios anteriores… y modifica parcialmente el art. 59 du DL 1860/50 » ; MICROPAR la cite pour la retraite proportionnelle | titre V (catalogue) ; **texte NV** |
| 14-09-2011 | **Ley 4426/2011** (Gaceta N° 178) ; sanction Diputados 9-06-2011, Sénat 25-08-2011 | Pension minimum : art. 1 **33 % du salaire minimum** (activités diverses), actualisé chaque année selon l'IPC (BCP) ; art. 2 s'applique aux pensions anciennes et nouvelles ; art. 3 non cumulable avec d'autres prestations IPS dépassant le minimum | **V** (OCR) |
| 2013 | **Ley 4933/2013** (Gaceta N° 217, 13-11-2013 ; catalogue : 05-06-2013) | Affiliation volontaire des indépendants, employeurs, femmes au foyer, domestiques : **art. 5 cotisation de 13 %** sur une base ≥ 1 SML « actividades diversas no especificadas » : 12,5 % au Fondo de Jubilaciones, 0,5 % à l'administration ; prestations de longue durée seulement (pas de santé, art. 1) ; vigueur 60 jours après promulgation (art. 6). Pension ordinaire à 60 ans/25 ans à 100 % **de la moyenne de la base de cotisation des 120 derniers mois** (déjà 120 mois en 2013) | **V** (OCR, art. 1, 2, 5, 6) |
| 12-10-2015 | **Ley 5407/2015** « del Trabajo doméstico » (Gaceta N° 195, 13-10-2015) | Art. 18 : affiliation obligatoire au régime général IPS ; art. 19 base = total des rémunérations perçues (pluriemploi inclus) ; **art. 20 : 9 % travailleur, 14 % employeur** ; art. 25 d) abroge les incisos e) et h) de l'art. 17 du DL 1860/50 (régime antérieur des domestiques, 2,5 % + 5,5 % sur le salaire minimum de la catégorie A) et les dispositions « travailleur doméstique » de la Ley 4933 ; art. 10 : salaire minimum domestique ≥ 60 % du SML général | **V** (OCR, art. 10, 18-20, 25) |
| **30-12-2024** | **Ley 7446/2024** (Gaceta N° 269, 30-12-2024, 7 p. ; Diputados 17-12-2024, Sénat 18-12-2024 ; promulgation 30-12-2024 par Santiago Peña et le ministre de l'Économie) ; vigueur : lendemain de la publication (art. 12) | voir §3 | **V** (Gaceta, OCR relu à l'image) |
| 18-03-2026 | **Ley 7633/2026** | voir §4 | **V** (Gaceta N° 67, OCR, et BACN HTML) |

Contexte de la Ley 7446 (à développer sur pièce) : le projet vient du **Mensaje del Poder Ejecutivo N° 180/2024** (SILpy, `silpy.congreso.gov.py/web/ley/145203`, extrait de recherche : **NV**, SILpy injoignable) ; la presse (La Nación, 30-12-2024 ; ABC 12-01-2025 et 13-05-2025) parle d'une promulgation « pilar de protección social » et de « inconsistencias » dans le nouveau calcul — **indices seulement**. L'exposé des motifs n'a pas été lu : à chercher (lacune).

## 2. Cotisations (aportes) en vigueur

### 2.1 Taux par régime, avec article

| Régime | Salarié | Employeur | Source (article) | Statut |
|---|---|---|---|---|
| Général (dépendants du privé) | **9 %** du salaire | **14 %** + 2,5 % additionnel = 16,5 % | DL 1860/50 art. 17 a) et b) (rédaction Ley 98/1992 art. 2) ; 2,5 % : Ley 7446 art. 7 et 9 (existence confirmée, base initiale NV) | V |
| État (contribution propre) | — | 1,5 % des salaires imposables (art. 17 c) de 1992) | Ley 98/1992 art. 2 | V pour 1992 ; **vigueur actuelle NV** (voir §2.4) |
| Domestiques | 9 % | 14 % | **Ley 5407/2015 art. 20** | V |
| ANDE | 6 % | 12 % | Ley 98 art. 2 (art. 17 ll et m) | V pour 1992 ; modifications ultérieures non cherchées |
| Enseignants (privé et public) | 5,5 % de la rémunération (art. 17 d) | 2,5 % (art. 17 f : écoles privées ; art. 17 p : ministère de l'Éducation) | Ley 98 art. 2 ; pour les enseignants de la Caja Fiscal : Ley 7633 art. 16 (5,5 %, obligatoire pour le Magisterio Nacional, volontaire pour docentes universitarios et Institutos de Educación Superior) | V |
| Continuité volontaire (ex-dépendants) | **12,5 %** de la moyenne des 36 derniers salaires cotisés, jamais sur moins du SML ; si > 24 mois depuis la cessation, actualisation | — | **Ley 3404/2007 art. 1**, rédaction reprise par **Ley 7446 art. 5** (qui retire le SML de l'indexation : IPC seul ; 36 mois restent) | V |
| Indépendants, employeurs, femmes au foyer (volontaires) | 13 % sur base ≥ 1 SML (12,5 % pensions + 0,5 % administration) | — | Ley 4933 art. 5 | V |
| Retraités et pensionnés (santé) | 6 % du montant de la prestation | — | Ley 98 art. 2 (art. 17 i) | V (1992) ; actualité NV |
| Cotisation de rachat de services antérieurs | 5 % (art. 17 ñ) ; art. 14 Ley 430/73 | — | Ley 98 art. 2 et 4 | V (1992) |

### 2.2 Répartition des cotisations entre fonds

- **Avant la Ley 7446** (Ley 98, art. 2) : fonds commun de pensions **12,5 %** des salaires imposables (art. 23) ; fonds maladie-maternité **9 %** (art. 24) ; administration **1,5 %** ; État 1,5 % versé à un fonds d'imprévus. Contrôle arithmétique : 12,5 + 9 + 1,5 = 23 = 9 + 14. ✔
- **Après** (Ley 7446 art. 8, nouvel art. 24) : fonds maladie **12 %** (financé progressivement : **10 %** l'exercice suivant la promulgation, +0,5 point/an les 4 exercices suivants) ; administration **1 %**. Contrôle : 12,5 + 12 + 1 = 25,5 = 9 + 16,5, c'est-à-dire que le plein effet porte le 2,5 % additionnel dans le fonds de santé de l'IPS. ✔
- **Art. 9 Ley 7446** : l'IPS reste agent de collecte et **transfère chaque mois au MSPyBS et au MTESS « la différence »** entre le 2,5 % et le pourcentage affecté à l'IPS ; les crédits budgétaires du MSPyBS et du MTESS doivent être maintenus (« garantizar la continuidad de los programas ») ; le MEF règlemente.
- Le plafond de la base : **aucun texte lu** ne fixe de plafond pour le régime général ; MICROPAR l'affirme (« no existe un tope »). **NV.**

### 2.3 Le 2,5 % additionnel : qui en bénéficiait

La loi 7446 ne les nomme pas. Presse (Última Hora, « IPS recupera aportes… ») : « 2,5 % réparti entre le SENEPA (1,5 %) et le SNPP (1 %) » ; un document IPS (FAQ employeurs, `portal.ips.gov.py/.../1516730167.pdf`, extrait de recherche) : « Aporte adicional del 2,5 % para SENEPA, SNPP y [SINAFOCAL] » avec renvoi « Art. 14 Ley 430/73 ». **Réparti entre ces entités : NV (non ouvert)**. MICROPAR signale lui-même que la presse diverge.

### 2.4 Points ouverts sur les cotisations
- **Rédaction incomplète de la Ley 7446** : les articles 8 (nouvel art. 24) et 17 bis renvoient à « el artículo 17, incisos a), b), ll), m), modificado por esta ley », mais **aucun article de la Ley 7446 ne modifie l'art. 17** (ni ne mentionne l'aporte de l'État de 1,5 %, ni le fonds d'imprévus). Donc : on ne peut pas dire sur pièce si la contribution de l'État de 1,5 % existe encore. À chercher (loi consolidée IPS ; décret réglementaire).
- Base de calcul (rémunération brute mensuelle, hors aguinaldo) et **absence de plancher d'1 SML pour les salariés** : MICROPAR (§12) ; **aucun article** lu. Pour les indépendants : plancher d'1 SML **V** (Ley 4933 art. 5). Pour les domestiques : base = rémunération réellement perçue (Ley 5407 art. 19, V).
- Le **salaire minimum** : G. 3 044 000 par mois, jornal G. 117 077, depuis le 1-07-2026 (hausse de 5 %), **Decreto N° 6225** (MTESS, communiqué du 18-06-2026, `mtess.gov.py/?p=36166`, V-sec ; Résolution MTESS N° 670/2026 de mise en œuvre, NV non ouverte). Le décret lui-même n'est pas ouvert.

## 3. Pensions IPS : paramètres en vigueur (Ley 7446/2024)

| Paramètre | Valeur | Article | Statut |
|---|---|---|---|
| Types | ordinaire, anticipée, proportionnelle, invalidité (maladie commune ou accident non professionnel), invalidité (accident du travail ou maladie professionnelle) | art. 1 (nouvel art. 59 du DL 1860/50) | V |
| Ordinaire | 60 ans et 25 ans de cotisations au Fondo Común ; **100 %** de la moyenne des **120** derniers mois de salaires déclarés et enregistrés avant la dernière cotisation | art. 2 a) (art. 60 a) | V |
| Anticipée | 55 ans et 30 ans de cotisations ; **80 %** ; **+4 points de pourcentage par année d'âge au-delà de 55, jusqu'à 59 ans** (donc 96 %) | art. 2 b) | V (texte de la fin de phrase lu à l'image) |
| Proportionnelle | retiré de l'activité, 65 ans et au moins 15 ans de cotisations reconnues ; **60 % pour 15 ans de cotisations**, « proporcional al tiempo de aportes efectivamente realizados » | art. 2 c) | V. **La règle « +4 points par année au-delà de 15 jusqu'à 100 % » (MICROPAR) n'est pas dans la Ley 7446** : source possible Ley 4290/2011 ou règlement IPS, **NV** |
| Invalidité (maladie commune) | 50 % de la moyenne des 120 mois précédant la déclaration + **1,5 point par année de cotisation au-delà de 3 ans**, jusqu'à 100 % ; si < 120 mois, moyenne des mois disponibles ; droits selon l'art. 54 du DL 1860/50 (non lu) | art. 3 a) (art. 61 a) | V |
| Invalidité (accident du travail, maladie professionnelle) | tableau : % de pertes de capacité (30 à 100 %) × ancienneté (3-5, 6-9, 10-14, 15-19, 20+ ans) ; à 100 % : 75 %, 79,5 %, 85,5 %, 93 %, 100 % du salaire moyen | art. 3 b) | V |
| ANDE | 15 ans et 60 ans : 42,5 % ; +1,5 point/an jusqu'à 57,5 %, sur 120 mois | art. 4 (art. 6 Ley 98) | V |
| Base de calcul | **période de référence : de 36 à 120 mois, un mois par mois de vigence** ; 36 derniers mois en nominal, mois antérieurs actualisés par l'IPC ; option transitoire des 120 mois | art. 6 | V |
| Fenêtre en 2026 | lecture « 36 mois en janvier 2025 » : 48 mois en janv. 2026, 59 en déc. 2026 ; **120 mois atteints début 2032** (36 + 84 mois ; MICROPAR dit « vers 2031 ») ; la loi ne fixe pas le point de départ du comptage (vigence 31-12-2024) ; l'IPS fournit une lecture (portail c=466, extrait de recherche : « de 36 a 120 meses… a razón de 1 mes por cada mes de vigencia de la ley ») | art. 6, art. 12 | arithmétique du dépôt ; lecture IPS NV |
| Pension de réversion (survivants) | 60 % de la pension du défunt (ou de celle qui lui revenait) ; ordre exclusif des ayants droit ; conditions : retraité, droit à la retraite ou ≥ 750 semaines de cotisation | Ley 98 art. 2 (art. 62 DL 1860/50), non modifié par la Ley 7446 (art. 62 absent) | V (1992) ; âges et paiement unique du conjoint < 40 ans (MICROPAR) : **non vérifié** |
| Pension minimum | **33 % du SML**, actualisée par l'IPC | **Ley 4426/2011 art. 1** | V |
| Pension maximum | « 300 jornales mínimos » (MICROPAR) | — | **NV : article non trouvé** |
| Fonds de rachat de service antérieur | 5 % (Ley 430/73 art. 14 modifié) | Ley 98 art. 4 | V (1992) |

**Les calculs « 1 an = 50 semaines », « 1 250 semaines » (25 ans), « 750 semaines » (15 ans)** : les 750 semaines de la Ley 98 art. 62 sont lues (réversion) ; l'équivalence 50 semaines/an est du dépôt (non citée par la loi).

Antécédents des pensions : avant 2025, **moyenne des 36 derniers mois**, taux 100 % (60 ans/25 ans) ou 80 % (55 ans/30 ans, +4 points par an jusqu'à 59 ans) (Ley 98 art. 2, art. 60) ; l'invalidité selon 50 % + 1,5 % par 50 semaines au-delà de 150 (art. 61). La Ley 4933 (2013) avait déjà retenu 120 mois pour les volontaires : continuité ou rupture à documenter (voir §6).

## 4. Caja Fiscal (secteur public)

### 4.1 Lignée
| Date | Texte | Contenu | Statut |
|---|---|---|---|
| 24-12-2003 | **Ley 2345/2003** « De reforma y sostenibilidad de la Caja Fiscal » (Gaceta N° 250 bis, 30-12-2003 ; Diputados 9-12-2003, Sénat 17-12-2003 ; promulgation Nicanor Duarte Frutos 24-12-2003) | art. 1 : **taux de cotisation de 16 %** pour tous les programmes gérés par la DGJP du Ministerio de Hacienda, « hasta tanto se logre el equilibrio financiero » ; art. 3 : séparation comptable programmes contributifs (administration publique, magistère, docents des universités nationales, magistrats, personnel graphique de l'État, forces armées, police) et non contributifs (vétérans du Chaco, héritiers, pensions de grâce) ; art. 5 : base = **moyenne des rémunérations imposables des 5 dernières années** ; art. 6 : pensions de réversion (65 % conjoint sans enfants ; 45 % + 20 % entre enfants ; 25 % par ascendant) ; art. 8 : revalorisation annuelle d'office selon la hausse moyenne des salaires du secteur public, plafonnée par l'IPC ; art. 9 : retraite **obligatoire à 62 ans avec ≥ 10 ans de service** ; taux de remplacement 20 % à 10 ans, +2,7 points par année, plafond 100 % ; art. 10 : retraite possible à 50 ans/20 ans de service, taux × (âge/62) ; art. 13 : **Magisterio** 28 ans de service à 87 %, 25 ans à 83 % (incluant le 5,5 % de l'assurance santé IPS) ; art. 14 : base 5 ans (10 ans si turnos/horas cátedra augmentés) ; art. 15 : retraite extraordinaire d'invalidité des enseignants (15-24 ans de service, 40 %) | **V** (texte Gaceta, lecture brute du PDF à couche texte) |
| 2004 | Ley 2527/2004 (cité par MICROPAR comme modificatoire) | — | **NV** |
| 2024 | Ley 7280/2024 « de Reforma y Modernización de la Policía Nacional » | arts. 87, 93, 94 réécrits par la Ley 7633 art. 17 | cité V ; texte NV |
| 18-03-2026 | **Ley 7633/2026** (Gaceta N° 67, 14 p. ; BACN : promulgation et publication 18-03-2026 ; sanction Sénat 11-03-2026, Diputados 17-03-2026 ; ministre : Carlos Fernández Valdovinos) | voir §4.2 | **V** |
| 26-05-2026 | Action d'inconstitucionnalité contre la Ley 7633 (gremios docentes avec la Defensoría del Pueblo) devant la CSJ | presse (ABC 26-05-2026 ; Última Hora ; La Tribuna ; Defensoría del Pueblo, 19-05-2026) ; décision de la Cour **non trouvée** | **NV (presse)** |

Contexte de l'adoption : **MEF, présentation « Sistema de Jubilaciones y Pensiones del Sector Público (Caja Fiscal) », janvier 2026** (V-sec, `mef.gov.py/sites/default/files/2026-01/PresCajaFiscal.pdf`, 21 p. ; données DGJP, SINARH et JUPE à décembre 2025) : « Todos aportan el 16 % » ; déficit cumulé 2021-2025 : **USD 1 380 M** ; **USD 801 M** pour les Forces publiques, couvert par l'impôt ; USD 579 M pour le Magistère, couvert par les excédents du programme civil ; déficit annuel 2025 : programme civil −170 M USD (Administration publique +17 ; Magistrats −6 ; Magistère −174 ; Docents universitaires −7), programme non civil −210 M (FFAA −102 ; Police −108), total −380 M ; sans réforme, « en 2028, le déficit du programme civil commencera à être couvert par l'impôt » ; étude actuarielle MEF 2024. **La mesure proposée dans cette présentation était un taux de 22 % (19 % salarié + 3 % employeur)** ; la loi adoptée retient 19 % + 10 % de l'État : écart à noter pour la rédaction.

Effectifs (MEF, déc. 2025, même présentation) : cotisants 237 853 ; retraités et pensionnés 83 437 ; ratio 2,9 ; Programme civil 182 172 / 64 018 ; Administration publique 83 697 / 20 669 ; Magistrats 3 007 / 954 ; Magistère 82 292 / 40 344 ; Docents univ. 13 176 / 2 051 ; Programme non civil 55 681 / 19 419 ; FFAA 17 315 / 8 649 ; Police 38 366 / 10 770. Âge moyen de départ : 57 ans en moyenne, 52 ans au Magistère, aux FFAA et à la Police. Famille : **budgétaire/administrative** (DGJP) ; à ne pas mélanger avec comptabilité nationale.

Paramètres **avant** la réforme (MEF, ibid., p. « Parámetros para la jubilación ordinaria ») : Administration publique 62 ans, 20-40 ans de cotisations, 47 %-100 %, base 5 ans ; Magistère : pas d'âge minimum, 25-28 ans, 83 %-87 % ; Magistrats : 50 ans, 24 ans, 94 % ; Militaires : pas d'âge minimum, 15-30 ans, 50 %-100 %, « équiparado al activo » ; Police : 10-30 ans, 30 %-100 %, équiparado.

### 4.2 Ley 7633/2026 : paramètres (article)
| Paramètre | Valeur | Article | Statut |
|---|---|---|---|
| Champ | programmes contributifs civil et non civil de la Ley 2345 et régimes spéciaux ; administré par la DGJP du MEF | art. 1, 2 | V |
| Cotisation de l'affilié | **16 %** (secteurs excédentaires) ; **19 %** (secteurs déficitaires) de la rémunération imposable | art. 4 a) | V |
| Contribution de l'État employeur | **10 %** de la rémunération imposable de tous les affiliés ; compte comme part de l'État le total des crédits budgétaires annuels (santé des actifs, gratification annuelle spéciale, couverture du déficit) divisé par le nombre d'affiliés, **même si ce total dépasse 10 %** ; le MEF publie chaque année le montant et son équivalent en % de la masse salariale | art. 4 b) | V |
| Plafond de la rémunération imposable | rémunération du Contralor General (objets de dépense 111 et 113) | art. 5 | V |
| Revalorisation | DGJP, d'office, **selon la variation du salaire minimum légal** ; l'actualisation de chaque bénéficiaire ne peut dépasser **25 % du SML** | art. 6 | V (remplace l'art. 8 de la Ley 2345 : salaires du secteur public plafonnés par l'IPC) |
| Réversion temporaire | conjoint < 57 ans ou union < 10 ans : pension de 3 ans maximum | art. 7 | V |
| Incompatibilité retraite + pension d'héritier | option pour le plus avantageux | art. 8 | V |
| Remboursement | 90 % des cotisations, ajustés sur le SML, sauf secteurs déficitaires | art. 11 | V |
| Magistère, docents univ., Institutos de Educación Superior, magistrats | retraite ordinaire à **partir de 53 ans** ; taux : 25 ans de cotisations : 78 % (53 ans), 79 % (54), 80,8 % (55), 82,2 % (56), 83,6 % (57), 85 % (≥ 58) ; +1 point par année de cotisation jusqu'à 30 ans : 83 %, 84 %, 85,8 %, 87,2 %, 88,6 %, **90 %** ; les femmes de l'enseignement : 1 an de service en plus par enfant né pendant l'enseignement, maximum 2 enfants | art. 12 | V |
| Transition enseignants | ≥ 20 ans de cotisations à l'entrée en vigueur : option entre la loi nouvelle et l'art. 13 de la Ley 2345 | art. 13 | V |
| Transition magistrats | ≥ 20 ans de cotisations **et 58 ans** à l'entrée en vigueur : option entre la loi et l'art. 1 du DL 23/1954 ; l'option expire si non exercée dans 6 mois | art. 14 | V |
| Base de calcul Magistère | moyenne des **5 dernières années** ; **10 ans** si augmentation de turnos/horas cátedra dans ce laps ; régime transitoire : 5/15 ans ou 5/10 ans selon les cas ; directeurs/coordinateurs : 5 ans | art. 15 | V |
| Base docents univ., Institutos, magistrats | art. 5 de la Ley 2345 : moyenne des 5 ans | art. 15 al. final | V |
| Assurance santé IPS des enseignants | 5,5 % de la rémunération ou de la pension ; obligatoire pour le Magistère, volontaire pour docents univ. et Institutos | art. 16 | V |
| Police nationale | **55 ans, 25 ans de cotisations** ; taux de 75,0 % (25 ans, 55 ans) à 90,0 % (30 ans, ≥ 60 ans) ; base 5 dernières années ; fin de l'équiparación avec les actifs (art. 21 e, f) | art. 17 (nouv. art. 93 de la Ley 7280/2024) | V (BACN pour la dernière colonne « 60 o más ») |
| Forces armées | 55 ans, 25 ans de cotisations ; même grille que la Police ; transition : ceux entrés sous la Ley 1115/1997 peuvent conserver le bénéfice « à partir de 15 ans de service » | art. 18 | V |
| Droits acquis | maintien du régime sous lequel le droit a été consolidé ; option irrévocable pour la loi nouvelle | art. 19 | V |
| Nouveaux affiliés et simples expectatives | soumis à la loi nouvelle | art. 20 | V |
| Abrogations | Ley 2345 : art. 1, 8, dernier alinéa de l'art. 9, 13, 14, 16, 21 ; DL 23/1954 art. 1, 3 ; etc. ; Ley 2762/2005 abrogée | art. 21, 22 | V (BACN, pour la liste exacte ; l'OCR avait lu « 1.-16 ») |
| Entrée en vigueur | promulgation et publication Gaceta | art. 24 | V |
| Règlement | Poder Ejecutivo | art. 23 | V — **décret réglementaire non trouvé** |

### 4.3 Écarts avec MICROPAR (§14)
- « **vigentes desde abril de 2026** » : la loi dit promulgation et publication (18-03-2026, art. 24). Si le MEF a appliqué les nouvelles cotisations à partir de la paie d'avril, **la source est à trouver** (circulaire DGJP, NV).
- « Aporte 19 % pour magisterio, magistrados, docentes universitarios, **Fuerzas Armadas y Policía** » : la loi ne nomme pas les secteurs ; elle les qualifie par le résultat de l'exercice précédent (art. 3 f). D'après le tableau MEF 2025 (Administration publique +17 M USD ; tous les autres secteurs en déficit), **inférence** : 16 % pour l'Administration publique, 19 % pour les cinq autres. **NV (à confirmer par le décret réglementaire ou une circulaire du MEF)**. Note : les « Personal de Blanco » (médecins, infirmiers) sont regroupés avec l'Administration publique dans le tableau MEF.
- « 10 ans de base lorsque les incréments… » : exact **seulement pour le Magistère** (art. 15) ; pour les autres sectores art. 5 de la Ley 2345 (5 ans). MICROPAR renvoie à « cotejar con el texto en BACN » : fait.
- « docentes con más de 20 años de servicio pueden optar por el régimen anterior » : exact pour les enseignants (art. 13, « 20 ou plus de cotisations ») ; pour les magistrats, 20 ans **et** 58 ans (art. 14).
- « 53 ans/25 ans pour magisterio, magistrados y docentes universitarios, 78-90 % » : V (art. 12). Police et FFAA : 55 ans/25 ans, 75-90 % : V (art. 17, 18). Âge de 53 ans à noter : l'Administration publique n'est pas dans l'art. 12 (reste la Ley 2345 art. 9-10 : 62 ans obligatoire ; 50 ans/20 ans avec coefficient âge/62).
- « L'État employeur 0 % jusqu'en mars 2026 » : la Ley 2345 ne prévoit pas de cotisation employeur ; le financement du déficit passe par le budget (art. 1 de la Ley 2345 : « partida presupuestaria »), V.

## 5. Autres prestations salariales (§15 MICROPAR) — non vérifiées dans cette passe
Aguinaldo (Código del Trabajo, Ley 213/1993 art. 243-248, modifiée par la Ley 496/1995) et bonificación familiar (art. 261-266) : **non ouverts** dans cette passe ; le texte BACN de la Ley 213 est disponible (`bacn.gov.py`, « Ley Nº 213 / Código del Trabajo »). Le chiffre de G. 144 952 / G. 152 200 de la bonificación : le SML de juillet 2026 (G. 3 044 000, V-sec) × 5 % = G. 152 200 ✔ (arithmétique) ; G. 144 952 = SML antérieur × 5 % (SML avant juillet ≈ 3 044 000 / 1,05 ≈ 2 899 048 : valeur déduite, **NV**).

## 6. Continuités et ruptures
- 1943 → 1950-1956 → 1992 : l'IPS passe d'une création à une carte organique (DL 1860/50), puis à un **régime unifié** (Ley 98/1992) qui fixe 9 % + 14 % : ces taux n'ont **pas changé depuis 1992** pour le régime général (les textes de 2013-2024 n'y touchent pas : Ley 5407 les reprend pour les domestiques).
- 1992-2024 : base de pension à 36 mois ; 2013 : 120 mois pour les volontaires (Ley 4933) ; 2024 : 120 mois généralisés, progressivement (Ley 7446).
- Le 2,5 % additionnel passe de recette collectée pour d'autres entités à ressource IPS (2025-2029 selon la lecture littérale), le taux employeur restant 16,5 %.
- 2003 → 2026 (Caja Fiscal) : taux unique de 16 % (art. 1 Ley 2345) → 16/19 % + État 10 % ; âges minimaux introduits pour le Magistère (53 ans), magistrats (53 ans) et fin de l'« équiparación » pour les forces publiques ; revalorisation indexée sur le SML (art. 6) au lieu des salaires du secteur public sous plafond IPC.
- Époque coloniale : sans objet pour ce volume. Antécédents républicains de la Caja Fiscal : la Ley de Organización Administrativa du 22-06-1909 (art. 241, 248, 260-262, 264 abrogés par la Ley 2345 art. 18 g ; art. 246 n° 5 par la Ley 7633 art. 21 i) et des décrets-lois de 1937-1954 (DL 11308/37, 7648/45, 11071/45, DL 23/1954) sont cités dans les abrogations ; **textes non lus**.

## 7. Références candidates

Clés proposées au format du dépôt (`ley6380_2019`, etc.) ; aucune des clés ci-dessous n'existe encore dans `references.json` (vérifié le 2026-12-18 : seules des clés fiscales y figurent).

```json
[
  {"id": "ley7446_2024", "type": "legislation", "title": "Ley N° 7446 por el cual se sustituyen, modifican e incorporan varias disposiciones del régimen legal del Instituto de Previsión Social", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[2024, 12, 30]]}, "container-title": "Gaceta Oficial de la República del Paraguay", "number": "269", "URL": "https://www.gacetaoficial.gov.py/index/getDocumento/90196", "note": "Gaceta N° 269, 30-12-2024; detalle: https://www.gacetaoficial.gov.py/index/detalle_publicacion/90194"},
  {"id": "ley7633_2026", "type": "legislation", "title": "Ley N° 7633 que establece medidas para la reforma del sistema de jubilaciones y pensiones del sector público (De la reforma de la Caja Fiscal)", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[2026, 3, 18]]}, "container-title": "Gaceta Oficial de la República del Paraguay", "number": "67", "URL": "https://www.bacn.gov.py/leyes-paraguayas/12960/ley-n-7633-2026-que-establece-medidas-para-la-reforma-del-sistema-de-jubilaciones-y-pensiones-del-sector-p-blico-de-la-reforma-de-la-caja-fiscal", "note": "Gaceta N° 67, 18-03-2026: https://www.gacetaoficial.gov.py/index/getDocumento/94775"},
  {"id": "ley2345_2003", "type": "legislation", "title": "Ley N° 2345 de reforma y sostenibilidad de la Caja Fiscal. Sistema de jubilaciones y pensiones del sector público", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[2003, 12, 24]]}, "container-title": "Gaceta Oficial de la República del Paraguay", "number": "250 bis", "URL": "https://www.gacetaoficial.gov.py/index/getDocumento/22721", "note": "Publicada el 30-12-2003"},
  {"id": "ley98_1992", "type": "legislation", "title": "Ley N° 98 que establece el régimen unificado de jubilaciones y pensiones y modifica las disposiciones del Decreto-Ley N° 1860/50", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[1992, 12, 22]]}, "URL": "https://www.bacn.gov.py/leyes-paraguayas/4394/ley-n-98", "note": "Publicación 22-12-1992 según BACN; la fecha de promulgación de la ficha BACN (03-12-1992) es incoherente con la sanción del 10-12-1992"},
  {"id": "ley4933_2013", "type": "legislation", "title": "Ley N° 4933 que autoriza la incorporación voluntaria de trabajadores independientes, empleadores, amas de casa y trabajadores domésticos al seguro social - Fondo de jubilaciones y pensiones del IPS", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[2013, 11, 13]]}, "container-title": "Gaceta Oficial de la República del Paraguay", "number": "217", "URL": "https://www.gacetaoficial.gov.py/index/getDocumento/14566"},
  {"id": "ley3404_2007", "type": "legislation", "title": "Ley N° 3404 que modifica el artículo 25 de la Ley N° 430/1973, modificado por el artículo 4° de la Ley N° 98/1992", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[2008, 4, 30]]}, "container-title": "Gaceta Oficial de la República del Paraguay", "number": "84", "URL": "https://www.gacetaoficial.gov.py/index/getDocumento/15824", "note": "Fecha de la ley: 07-12-2007 (catálogo Gaceta)"},
  {"id": "ley4426_2011", "type": "legislation", "title": "Ley N° 4426 que establece un haber mínimo jubilatorio y de pensiones para los asegurados del Instituto de Previsión Social", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[2011, 9, 14]]}, "container-title": "Gaceta Oficial de la República del Paraguay", "number": "178", "URL": "https://www.gacetaoficial.gov.py/index/getDocumento/7161"},
  {"id": "ley5407_2015", "type": "legislation", "title": "Ley N° 5407 del trabajo doméstico", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[2015, 10, 13]]}, "container-title": "Gaceta Oficial de la República del Paraguay", "number": "195", "URL": "https://www.gacetaoficial.gov.py/index/getDocumento/29931"},
  {"id": "ley4290_2011", "type": "legislation", "title": "Ley N° 4290 que establece el derecho a solicitar reconocimiento de servicios anteriores en el Instituto de Previsión Social y modifica parcialmente el artículo 59 del Decreto-Ley N° 1860/50", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[2011, 4, 6]]}, "container-title": "Gaceta Oficial de la República del Paraguay", "number": "67", "URL": "https://www.gacetaoficial.gov.py/index/getDocumento/8182", "note": "Texto no leído"},
  {"id": "mef-pres-caja-fiscal-2026", "type": "report", "title": "Sistema de Jubilaciones y Pensiones del Sector Público (Caja Fiscal)", "author": [{"literal": "Ministerio de Economía y Finanzas, Dirección General de Jubilaciones y Pensiones"}], "issued": {"date-parts": [[2026, 1]]}, "URL": "https://www.mef.gov.py/sites/default/files/2026-01/PresCajaFiscal.pdf", "note": "Presentación, 21 p.; datos a diciembre 2025 (SINARH, JUPE); estudio actuarial MEF 2024"},
  {"id": "mtess-decreto6225-2026", "type": "webpage", "title": "Gobierno dispone reajuste del salario mínimo en 5% y entrará en vigencia desde julio (Decreto N° 6225)", "author": [{"literal": "Ministerio de Trabajo, Empleo y Seguridad Social"}], "issued": {"date-parts": [[2026, 6, 18]]}, "URL": "https://www.mtess.gov.py/?p=36166"}
]
```

Aucune de ces entrées n'est dans `references.json` à ce jour. Les PDF de la Gaceta (ZIP→PDF direct), de la BACN et du MEF sont à verser à `corpus/` avec ligne de provenance (non fait ici : note seule, consigne).

## 8. Notions à glossaire (anglais / espagnol, source canonique pressentie)

- Social insurance contributions / **aportes** (obrero, patronal), Ley 98/1992 art. 2 (art. 17 DL 1860/50).
- Insurance fund / **Fondo Común de Jubilaciones y Pensiones** ; **Fondo de Enfermedad-Maternidad** ; **Fondo de Administración General** (Ley 7446 art. 8).
- **Haber jubilatorio** (pension amount), **base reguladora / promedio de los últimos 120 meses** (Ley 7446 art. 2, 6).
- **Jubilación ordinaria / anticipada / proporcional / por invalidez** (Ley 7446 art. 1).
- **Continuidad en el seguro** (Ley 3404/2007 ; Ley 7446 art. 5).
- **Haber mínimo jubilatorio** (Ley 4426/2011 art. 1).
- **Caja Fiscal** ; **Dirección General de Jubilaciones y Pensiones (DGJP)** (Ley 7633 art. 1) ; **sectores deficitarios / superavitarios** (art. 3) ; **aporte del Estado en carácter de contribución patronal** (art. 4 b) ; **tasa de sustitución** ; **remuneración imponible** ; **derecho adquirido / mera expectativa** (art. 3) ; **haber de retiro** (militares, policías).
- **Agente recaudador** (IPS pour le MSPyBS et le MTESS, Ley 7446 art. 7, 9).
- **Seguro social obligatorio** (Ley 5407 art. 18).

## 9. Reports et lacunes

1. **Portail IPS** : la tabla de aportes (déc. 2025) et la page « c=466 » n'ont pu être ouvertes (injoignable). **À rejouer** avec un autre accès (Wayback a répondu 429). Les taux ont été vérifiés sur la loi, ce qui est préférable, mais la table reste la source opérationnelle.
2. **Ley 7446 : exposé des motifs et lecture IPS du comptage mensuel** (Mensaje 180/2024, SILpy 145203 injoignable). À chercher : version consolidée IPS, éventuelle résolution du Consejo de Administración et **décret/règlement MEF prévu par l'art. 9**. Aucune recherche de décret réglementaire n'a abouti (rien trouvé via `reperes-py-gaceta trouver`, qui ne sait chercher que par numéro).
3. **Contribution de l'État de 1,5 %** (Ley 98, art. 17 c) et fonds d'imprévus : existence actuelle NV (§2.4).
4. **Fondement du 2,5 %** (SENEPA, SNPP, Sinafocal ; Ley 430/73 art. 14 ? ; lois propres du SNPP/Sinafocal/SENEPA) : à ouvrir ; répartition selon la presse seulement.
5. **Retraite proportionnelle** : texte de la Ley 4290/2011 (art. 4 sur art. 59 DL 1860/50) non lu ; règle « 60 % + 4 points/an » de MICROPAR non retrouvée.
6. **Retraite maximale « 300 jornales »** (MICROPAR) : article non trouvé. **Plafond/plancher de la base de cotisation du salarié** : non trouvés.
7. **Âges/droits à l'invalidité** (art. 54 DL 1860/50) et **réversion** (conditions du conjoint < 40 ans et paiement unique de 3 pensions annuelles, MICROPAR) : non vérifiés ; le texte lu (art. 62 de 1992) donne 60 % mais pas ces détails.
8. **6 % retraités** : actualité à vérifier (carte organique codifiée).
9. **Caja Fiscal** : (a) décret réglementaire de la Ley 7633, (b) liste officielle des secteurs déficitaires pour 2026, (c) date d'application effective de 19 %/10 % dans la paie, (d) décision de la CSJ sur l'inconstitutionnalité (presse seulement), (e) textes non lus : Ley 2345 art. 2, 4, 5, 11 et 12 (invalidité, réversion détaillée), Ley 2527/2004, Ley 4493/2011, Ley 1115/1997, Ley 7280/2024, DL 23/1954, Ley 3856/2009.
10. **Autres caisses** (Bancaria, Municipal, ANDE, Itaipu, Parlamentaria, Ferroviaria) : non abordées (lois organiques propres à chercher ; MICROPAR §14).
11. **Aguinaldo et bonificación familiar** (§5) : non faits ; SML antérieur à juillet 2026 non retrouvé.
12. **Tableau des taux de remplacement des anciennes Caja Fiscal (policiers, militaires, avant 2026)** : lu seulement via le résumé MEF, pas via les textes (Ley 222/1993 art. 75 ; Ley 1115/1997 ; art. 12 de la Ley 4493/2011).
13. **Statistiques IPS** (assurés, cotisants, retraités, montants) : non cherchées (annuaire statistique IPS) ; **pas de série** proposée.
14. **Corpus Gaceta de 2024/2026 sans couche texte** : réutiliser l'OCR de cette note (`fra`) ou installer `spa` (le pack tessdata espagnol manque sur ce poste) pour toute recherche plein texte.

## 10. Recherches infructueuses : fiches proposées pour le backlog

| id proposé | Objet | Où / requêtes lancées | Couverture |
|---|---|---|---|
| `ips-tabla-aportes-2025` | Table officielle des aportes IPS (déc. 2025) et page c=466 | `curl`/`web_fetch` sur `portal.ips.gov.py/sistemas/ipsportal/contenido.php?c=466` et `…/archivos/archivos/1516730167.pdf` : échec réseau ; `web.archive.org/web/2025/…` : HTTP 429 (2026-12-18) | aucune lecture |
| `reglamentacion-ley7446-art9` | Règlement MEF de l'art. 9 (2,5 %) et éventuel décret d'application de la Ley 7446 | recherche web « 2,5 % IPS agente recaudador SENEPA SNPP SINAFOCAL » ; web « Ley 7446 120 meses » ; Gaceta : `reperes-py-gaceta trouver` n'indexe que par numéro connu | rien trouvé ; Gaceta 2025-2026 non parcourue |
| `reglamentacion-ley7633` | Décret réglementaire de la Ley 7633 (art. 23) | recherche web « Ley 7633 reglamentación decreto » : rien ; BACN fiche 7633 : pas de décret associé | non trouvé ; Gaceta après 18-03-2026 non parcourue |
| `csj-inconstitucionalidad-ley7633` | Issue de l'action devant la CSJ | recherche web mai 2026 : seulement le dépôt de l'action (ABC, Última Hora, Defensoría) | jusqu'à ~2026-05-27 (presse) |
| `ley98-1992-gaceta` | Gaceta de la Ley 98/1992 (promulgation exacte) | `reperes-py-gaceta trouver --tipo ley --numero 98 --anho 1992` : « aucun » ; BACN texte lu | gaceta 1992 hors catalogue ; fiche BACN incohérente sur la date |

Techniques utiles à consigner dans le guide de recherche : (1) `reperes-py-gaceta trouver` fonctionne pour des lois de 2003 à 2026 (pas pour 1956 et 1992) ; (2) `getDocumento/<id>` renvoie ici **directement un PDF** (pas un ZIP) ; (3) les PDF de 2024 et 2026 sont des scans, ceux de 2003-2013 ont une couche texte partielle (ordre de lecture brouillé : utiliser `pdftotext` sans `-layout`) ; (4) la BACN donne le texte HTML complet (`bacn.gov.py/leyes-paraguayas/<id>/…`) : le plus fiable pour les tableaux ; (5) la recherche de la BACN par `?search=` ne filtre pas ; passer par une recherche web ciblée.
