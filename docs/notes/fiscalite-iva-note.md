# Note documentaire — chapitre « Value added tax (IVA) » (volume fiscalite)

Passe du 2025-12-18 (budget 40 min). Statut des faits : **V** = texte ouvert et lu ; **V-secondaire** = texte lu sur un relais non officiel (le contenu est celui du texte, mais la version officielle n'a pas été ouverte) ; **NV** = non vérifié (indice de recherche seulement).

Accès : les sites DNIT (`dnit.gov.py`) refusent les requêtes `curl` et `web_fetch` de cette session (échec de connexion) ; les textes ont été lus sur BACN (Biblioteca y Archivo del Congreso Nacional), MEF, impuestospy.com. Aucun PDF n'a été versé dans `corpus/` (consigne : un seul fichier créé) : voir « Reports et lacunes ».

## 1. Faits sourcés

### 1.1 Texte fondateur actuel : Ley N° 6380/2019 (Libro II, Título I, arts. 80-106)

Source : Ley N° 6380 « De modernización y simplificación del sistema tributario nacional », BACN, https://www.bacn.gov.py/leyes-paraguayas/9332/ley-n-6380-de-modernizacion-y-simplificacion-del-sistema-tributario-nacional — **V** (texte intégral du Libro II lu). Mention BACN : « Fecha de Promulgación : 25-09-2019 ; Fecha de Publicación : 25-09-2019 ». Sanction : Diputados 10-07-2019, Senado 12-09-2019 (formule finale lue). Clé : `ley6380_2019`.

| Point | Article | Contenu (lu) |
|---|---|---|
| Fait générateur | art. 80 | « 1. La enajenación de bienes. 2. La prestación de servicios, excluidos los de carácter personal que se presten en relación de dependencia. 3. La importación de bienes. » |
| Définitions | art. 81 | Enajenación (onerosa o gratuita, avec transfert de propriété ; inclut leasing, cession de parts/actions, usage personnel du propriétaire) ; servicio ; **servicios digitales** (81.2.i) ; importación. |
| Contribuables | art. 82 | Personnes physiques pour services personnels/professionnels hors salariat et location d'immeubles (1.a) et pour l'entreprise unipersonnelle (1.b) ; entités privées ; succursales/EP ; entités publiques à activité commerciale ; importateurs habituels et occasionnels ; structures juridiques transparentes ; contribuables de l'INR ; successions indivises. |
| Naissance de l'obligation | art. 83 | Livraison, encaissement ou échéance (le premier) ; règles spéciales (importation : numérotation de la déclaration douanière, 83.5 ; services depuis l'étranger : paiement ou échéance, 83.6). |
| Territorialité | art. 84 | Services digitaux « prestados en territorio nacional » si utilisés au Paraguay (critères IP, SIM, adresse de facturation, compte bancaire, banque émettrice : 84.5) ; transport international : 25 % du fret réputé exécuté dans le pays (84.7). |
| Base | art. 85 | Prix accrédité ; **vente d'immeuble : 30 % de la valeur de l'opération** (85.3) ; location : loyer mensuel (85.2) ; importation : valeur en douane + droits et autres impôts hors IVA (85.7), majorée de 30 % pour l'importateur occasionnel (paiement définitif) ; 30 % de la valeur des biens affectés aux services personnels lors de leur vente (85.9). |
| Liquidation | arts. 86-88 | Mensuelle : IVA Débito − IVA Crédito. IVA Crédito (art. 88) : achats, importations, retenues ; proportionnalité si opérations taxées/non taxées ; **« hasta el 30 % del IVA Crédito correspondiente a la adquisición de autovehículos »** pour les prestataires de services personnels ; excédent reporté, **sans droit à remboursement** (hors exportateurs, art. 101). |
| Conditions de déduction | art. 89 | Affectation aux opérations taxées, dépense réelle, justificatif conforme. |
| **Taux** | **art. 90** | a) 5 % location d'immeubles exclusivement pour logement ; b) 5 % vente d'immeubles ; c) 5 % vente/importation de la canasta familiar : arroz, fideos, aceite vegetal, yerba mate, leche, huevos, harina, sal yodada ; d) 5 % produits agricoles, horticoles, fruitiers (listes nominatives) ; e) 5 % produits d'élevage (bétail vivant, viandes et abats, laines, cuirs… non transformés) ; f) 5 % médicaments à usage humain enregistrés auprès du ministère de la Santé ; **g) 10 % « para todos los demás casos »**. Dernier alinéa : le pouvoir exécutif peut « incrementar, así como fijar tasas diferenciales, inclusive dentro de cada inciso, entre el 5 % y el 10 % » pour a), b), c), e), f) (pas pour d)). |
| Exonérations | art. 100 | 1) ventes : devises et valeurs mobilières, cession de créances, biens d'équipement nationaux (Ley 60/1990), livres et journaux, revues culturelles, ordinateurs portables des programmes éducatifs, dons aux fondations éducatives/sportives, jeux de hasard (Ley 1016/1997), **combustibles dérivés du pétrole**, réorganisations, apports en capital ; 2) exportations ; 3) services : intérêts de valeurs, dérivés, fret international d'exportation, dépôts bancaires/coopératives, fonctionnaires d'ambassades, **enseignement** (f, g), transport public de voyageurs (h) ; 4) importations correspondantes, bagages, corps diplomatique, bus (Plan de renouvellement) ; 5) associations/entités religieuses/partis sans but lucratif (avec activités exclues) ; 6) équipements des établissements éducatifs ; 7) coopératives/mutuelles. |
| Remboursement exportateur | arts. 101-103 | Crédit des exportateurs remboursable (plafond : taux maximal × valeur en douane) ; **pas de remboursement** pour les produits agricoles à l'état naturel et leurs dérivés primaires (101 al. 3) ; délai max. 90 jours ouvrables. |
| Agents de perception | art. 97 | Banques, processeurs de paiement, etc. perçoivent l'IVA sur les **services digitaux de l'étranger** ; retenue définitive sur les contribuables INR. |
| Régimes spéciaux | art. 104 | Exécutif : régimes spéciaux ; régime de tourisme d'achats pour étrangers non résidents. |
| Retenues | art. 136 | À partir de la 4ᵉ année de vigence, retenue à compte IVA plafonnée à 10 % de l'impôt facturé. |
| Entrée en vigueur | art. 154 | « dentro del plazo que establezca el Poder Ejecutivo, dentro de los noventa días de su promulgación ». Fixée au **1ᵉʳ janvier 2020** pour l'IVA par l'art. 4 du Decreto 3107/2019 (voir 1.2). |
| Abrogation | art. 153 | Abroge « Libro I, III y IV de la Ley N° 125/1991 » (le Libro III contient l'IVA et l'ISC) et « Capítulo III y IV de la Ley N° 2421/2004 ». |

**Régime des prestataires de services personnels** : la loi ne fixe que la règle de l'art. 88 (30 % du crédit sur les autovéhicules). Le détail (liste des dépenses, 30 % alimentation) vient du décret (1.2 et 3.1) — **le rapport l'attribue à tort à la loi**.

### 1.2 Décret réglementaire : Decreto N° 3107/2019 (et non 3182/2019)

- Decreto N° 3107, Asunción, 19-12-2019, « Por el cual se reglamenta el Impuesto al Valor Agregado (IVA) establecido en la Ley N° 6380/2019 ». Texte lu sur https://impuestospy.com/impuestos/decreto-n-3-107-2019 — **V-secondaire** (l'en-tête, les considérants, arts. 1-5 de l'acte et l'Anexo arts. 10-26 ont été lus). Autre emplacement : https://baselegal.com.py/docs/723e7a4f-2988-11ea-a1fb-525400c761ca/text (NV, non ouvert) ; BACN joint les décrets à la fiche de la loi.
- Art. 1 : réglemente le Libro II ; art. 2 : **abroge le Decreto 1030/2013** ; art. 4 : entrée en vigueur **1ᵉʳ janvier 2020**, sauf l'obligation de perception sur services numériques de fournisseurs étrangers (1ᵉʳ juillet 2020), « postergada » au 1ᵉʳ janvier 2021 par Decreto 3667/2020 art. 3 (mention annotée sur le relais).
- Anexo art. 19 (version d'origine) : liste de 8 dépenses déductibles pour prestataires de services personnels **sans alimentation** ; art. 23 : composition de la canasta (arroz sans additifs, fideos, aceites, yerba mate après sapecado, leche fluide, huevos en cáscara, harinas de blé/maïs/manioc, sal yodada) ; art. 24 : poissons à 5 %, fruits de mer à 10 % ; art. 25 : formulations magistrales assimilées aux médicaments.
- **Erreur de la consigne et du rapport à signaler** : le Decreto 3182/2019 est celui de l'**IRE** (lu : « Reglaméntase el Impuesto a la Renta Empresarial », en vigueur 1-1-2020) ; le Decreto 3184/2019 est celui de l'IRP (cité par BaseLegal) ; l'IVA est le 3107/2019.

### 1.3 Modifications du décret IVA (postérieures à 2019)

| Texte | Date | Objet | Statut |
|---|---|---|---|
| Decreto 3667/2020, art. 3 | 2020 | report au 1-1-2021 de la perception sur services numériques étrangers | NV (cité par l'annotation du Decreto 3107 sur impuestospy) |
| Decreto 5584/2021 | 30-06-2021 | modifie l'art. 37 de l'Anexo (retenue IVA des inscrits au Registre de l'exportateur ; transport de produits agricoles) | V-secondaire (en-tête et considérants) |
| Decreto 6738/2022 | 09-03-2022 | modifie de nouveau l'art. 37 de l'Anexo | V-secondaire (date et objet seulement) |
| **Decreto 8175/2022** | 07-11-2022 | **réécrit l'art. 19 de l'Anexo** (voir ci-dessous) | V-secondaire (texte intégral lu) https://impuestospy.com/impuestos/decreto-n-8175-2022 |

Decreto 8175/2022, art. 1, nouvel art. 19 de l'Anexo (« persona física prestadora de servicios personales y profesionales que no esté en relación de dependencia ») : 11 catégories ; **« 2) Alimentos, incluidas las bebidas no alcohólicas… hasta el treinta por ciento (30 %) del IVA Crédito incluido en los comprobantes »** ; 1) santé personnelle (médicaments, médecine prépayée) ; 4) électricité/eau/télécom : **50 % si usage mixte** ; **« 5) Arrendamiento de oficina. En el caso de que, además arriende el inmueble para uso particular, podrá deducir hasta el cincuenta por ciento (50 %) »** ; 6) entretien/rénovation du bureau ; 7) matériel, serveurs, équipement informatique ; 8) vêtements professionnels ; 9) publicité et marketing ; 10) sous-traitance ; 11) pièces et assurances des véhicules ; art. 2 : les déductions doivent se rapporter aux revenus du contribuable ; art. 3 : en vigueur le lendemain de la publication à la Gaceta Oficial. Considérant : « con el objetivo de aclarar dudas y controversias en cuanto a su alcance ».
→ « 100 % de déductibilité sur loyers en 2025 » du rapport : **non retrouvé comme texte de 2025**. La règle correspondante est dans le Decreto 8175/2022 (100 % si le bureau est utilisé exclusivement pour l'activité ; 50 % si usage mixte ; le cabinet Vouga le résume ainsi, https://www.vouga.com.py/en/vat-deductions-are-extended-for-individuals-who-provide-services-independently/ — **NV**, extrait de recherche seulement). Aucun décret ou loi de 2025 trouvé.

Hors périmètre du chapitre, vu en passant (COVID, **V-secondaire**) : le Decreto 6441/2021 (09-12-2021) modifie l'art. 2 du Decreto 3781/2020 (régime de liquidation IVA à l'importation de biens destinés au tourisme d'achats, Decreto 1931/2019), en citant « l'état d'urgence » sanitaire. Aucune mesure COVID spécifique de taux ou d'exonération IVA trouvée dans cette passe.

### 1.4 Lois modificatives de la Ley 6380 touchant l'IVA

- **Ley N° 7067** « Que modifica el artículo 100 numeral 3) inciso h) de la Ley N° 6380/2019 », BACN, https://www.bacn.gov.py/leyes-paraguayas/11881/ley-n-7067-modifica-el-articulo-100-numeral-3-inciso-h-de-la-ley-n-63802019-de-modernizacion-y-simplificacion-del-sistema-tributario-nacional — **V**. Promulgation 10-07-2023, publication 13-07-2023. Nouveau texte : exonération des « servicios de transporte público de pasajeros nacionales, ya sean urbanos, metropolitanos o de corta, media y larga distancia » (au lieu de la limite de 100 km aller-retour de la loi d'origine). **Procédure** : adoptée par Diputados (05-10-2022) et Sénat (23-03-2023) ; « objetado totalmente » par le Decreto du Pouvoir exécutif N° 9153 du 18-04-2023 ; objection rejetée par Diputados (24-05-2023) et Sénat (22-06-2023). **Étape** (élargissement d'une exonération), contre l'avis de l'exécutif.
- **« Ley N° 6494/2024 (VAT Reform) » du rapport : non confirmée, probablement erronée.** BACN liste « Ley Nº 6494 / DESAFECTA DEL DOMINIO PÚBLICO MUNICIPAL Y AUTORIZA A LA MUNICIPALIDAD DE LUQUE A TRANSFERIR A TÍTULO GRATUITO… » (extrait de recherche, **NV** sur le détail ; texte non ouvert). Cohérence de numérotation : 6380 = sept. 2019, 7067 = juillet 2023, 7355-7360 = 2024 : une loi 6494 date d'environ 2020-2021, pas de 2024. Aucune « réforme de l'IVA de 2024 » trouvée.
- Projets sur art. 90 inc. c) (canasta familiar : panificados, etc.) présents dans SILpy (`silpy.congreso.gov.py`, expedientes 147187, dictámenes 431577, 420450, résultats de recherche seulement) : **NV**, statut d'adoption inconnu. À vérifier avant toute affirmation.

### 1.5 Lignée historique

| Étape | Texte | Date | Nature | Statut |
|---|---|---|---|---|
| Prédécesseur | Decreto-Ley N° 5 du 12-01-1952 « y sus modificaciones » (impôt sur la production, d'après l'art. 118 transitoire de la Ley 125 ; **contenu non lu**) et autres décrets-lois, abrogés par l'art. 254 de la Ley 125 | 1952 → 1992 | régime remplacé | **V** pour l'abrogation (art. 254 num. 6 de la Ley 125) ; contenu du Decreto-Ley 5 NV |
| **Création** | **Ley N° 125/1991 « Que establece el nuevo régimen tributario »**, Libro III, Título 1, arts. 77-96 (« Créase un impuesto que se denominará Impuesto al Valor Agregado », art. 77) | promulgation 18-12-1991, publication 07-01-1992 (BACN) ; les lois ultérieures la citent « del 9 de enero de 1992 » ; art. 253 : normes fiscales en vigueur le 11-01-1992, avec faculté de suspendre en 1992 | **rupture** (création de l'IVA) | **V** (https://www.bacn.gov.py/leyes-paraguayas/2345/ley-n-125-establece-el-nuevo-regimen-tributario) |
| Taux initial | Ley 125, art. 91 | idem | — | **V** : « La tasa del impuesto será del 8 % (ocho por ciento). A partir de la derogación legal del impuesto a los Actos y Documentos prevista en el último párrafo del Art. 128 de la presente Ley, la tasa quedará establecida en el 10 % ». Date effective du passage à 10 % : **non établie** |
| **Étape (taux réduits)** | **Ley N° 2421/2004 « De reordenamiento administrativo y de adecuación fiscal »**, art. 6 (modifie les arts. 78-83, 85-88, 90, 91 de la Ley 125) | 5-07-2004 (date de l'URL Justia ; promulgation à confirmer) | **rupture** (introduction des taux réduits) | **V** (https://paraguay.justia.com/nacionales/leyes/ley-2421-jul-5-2004/gdoc/ ; comparaison MEF : https://www.mef.gov.py/sites/default/files/2025-08/Comparaci%C3%B3n%20Ley%20125-1991%20-%20Ley%202.421-2004.pdf) |
| Contenu 2004 | nouvel art. 91 | | | **V** : 5 % pour cession d'usage de biens et vente d'immeubles (a) ; « hasta 5 % » sur arroz, fideos, yerba, aceites, leche, huevos, viandes non cuites, harina, sel iodé (b) ; 5 % sur intérêts, commissions des prêts (c) ; 5 % produits pharmaceutiques (d) ; 10 % « para todos los demás casos » (e). L'exécutif peut, après deux ans, relever de 1 point par an les taux c) et d) jusqu'à 10 %. |
| **Rupture actuelle** | **Ley 6380/2019**, Libro II | 25-09-2019 ; en vigueur 1-1-2020 | refonte : même architecture 10/5, **liste de taux 5 % étendue** (agricole, horticole, fruits, élevage, immeubles, location-logement) ; fin du 5 % sur intérêts ; digital ; exonérations reprises | **V** (comparaison des textes de 2004 et 2019 faite ici) |
| Ajustement | Decreto 3107/2019 (remplace le 1030/2013) | 19-12-2019 | réglementation | V-secondaire |
| Ajustements | Decretos 5584/2021, 6738/2022 (art. 37) ; **8175/2022** (art. 19) | 2021-2022 | ajustements | V-secondaire |
| Étape | Ley 7067/2023 (transport public exonéré) | 10-07-2023 | élargissement d'exonération | **V** |

Contexte/exposé des motifs de 2019 et 2004 : **non recherché** dans cette passe (exposé des motifs du projet 6380 et rapports du Congrès à chercher sur SILpy ; pour 2004, MEF/SET). Époque coloniale et avant 1952 : **non traité**. Les taxes du Decreto-Ley 5 de 1952 demandent la Gaceta/Registro Oficial de 1952 (Archivo Nacional / BACN).

### 1.6 Recettes de l'IVA (source budgétaire primaire : MEF, Informe de las Finanzas Públicas, tableau « Ingresos tributarios directos e indirectos conforme a clasificación de la DNIT »)

Famille : **budgétaire/administrative** (recaudación DNIT, Administración Central, déclarations juridiques ; pas de comptabilité nationale). Mm de PYG = milliards de guaraníes. Source du tableau : « Fuente : DNIT » ; note : « Los datos de la DNIT provienen de declaraciones juradas… » ; ils diffèrent légèrement des chiffres SITUFIN (base caisse SICO, Tabla 1).

| Année | IVA (Mm PYG) | Total impôts recaudados (Mm PYG) | Part IVA (calcul) | IVA en % du PIB (source) | Source (page PDF) |
|---|---|---|---|---|---|
| 2022 | 15.178 | 29.976 | **50,6 %** | 5,2 | IFP 2024, Tabla 2, p. 22 |
| 2023 | 17.077 | 31.723 | **53,8 %** | 5,4 | IFP 2024, Tabla 2, p. 22 |
| 2024 | 19.598 | 38.273 | **51,2 %** | 5,8 | IFP 2025, Tabla 2, p. 26 |
| 2025 | 21.587 | 41.483 | **52,0 %** | 5,8 | IFP 2025, Tabla 2, p. 26 |

- IFP 2024 : https://www.mef.gov.py/sites/default/files/2025-02/Informe%20de%20las%20Finanzas%20Pu%CC%81blicas%202024.pdf (3 472 088 o ; sha256 `e356a489…8650`) — **V**.
- IFP 2025 : https://www.mef.gov.py/sites/default/files/2026-03/IFP_2025_vf1.pdf (3 610 563 o ; sha256 `916eafcd…c32c80`) — **V**.
- Total « impôts recaudados » (colonne DNIT) inclut impôts sur le commerce extérieur, ISC, multas y recargos. Le 2023 de l'IFP 2024 (17.077) et la croissance 2024 de l'IFP 2025 (+14,8 %) sont cohérents (17.077 × 1,148 ≈ 19.604).
- Un autre tableau (Tabla 1, base SITUFIN, ingresos de la Administración Central) donne pour « Impuestos sobre el valor agregado » 15.151 (2022) et 16.963 (2023) Mm PYG ; hausse 2023 : +12,0 % (IFP 2024 p. 20-21). **Ne pas mélanger** les deux bases (DNIT-déclarations / SICO-caisse) dans une même série.
- Le rapport : « VAT 48-52 % » (« 2026 Projection – BCP ») : **non citable**, projection sans source ; la fourchette est proche des parts 2022, 2024, 2025 mais **2023 (53,8 %) en sort**. Le rapport écrit « IRE… created by Law 6380 » : l'IRE remplace l'IRACIS/IRAGRO (art. 153) — hors périmètre ici.
- Série plus longue (avant 2022) : **non obtenue** (voir fiche de recherche). Pistes : IFP des années précédentes sur mef.gov.py ; DNIT « Estadísticas » (https://www.dnit.gov.py/en/web/portal-institucional/estadisticas, « Recaudación por impuestos … 2024 », accès refusé à cette session).

### 1.7 Écarts rapport / modèle / textes

| # | Élément | Rapport (07-01-2026) | Modèle OpenFisca | Textes |
|---|---|---|---|---|
| 1 | Base légale | « Law 6380/2019 ; Law 6494/2024 (VAT Reform) » | — | Loi 6380 (art. 80-106) ; décret **3107/2019** ; modificatifs réels : Ley 7067/2023, Decretos 5584/2021, 6738/2022, 8175/2022. « 6494/2024 » : non confirmée, probablement erronée. |
| 2 | Décret | — | — | La consigne propose 3107 (confirmé) ; 3182 = IRE. |
| 3 | Crédit « alimentation 30 % » | présenté comme règle de l'IVA des prestataires | — | Pas dans la loi (art. 88 : 30 % pour autovéhicules) ; vient du Decreto 8175/2022 art. 19 num. 2 ; absent du Decreto 3107 d'origine. |
| 4 | « Loyers 100 % déductibles en 2025 » | oui | — | Règle du Decreto 8175/2022 (100 % si usage exclusif du bureau ; 50 % si usage mixte, art. 19 num. 5) ; aucun texte de 2025. |
| 5 | Taux réduit 5 % | liste fidèle de l'art. 90 a-f | `tasa_reducida` : « canasta básica, medicamentos, alquiler vivienda » (5 %, daté 2020-01-01) | Le 5 % couvre aussi immeubles (vente), produits agricoles, horticoles, fruits, élevage ; **base imposable de 30 % pour la vente d'immeuble** (art. 85.3, taux effectif ≈ 1,5 % du prix) ; l'exécutif peut fixer des taux entre 5 et 10 % (art. 90 dernier al.) ; `tasa_reducida` unique ne reflète pas ces cas. |
| 6 | Date 2020-01-01 | — | sans source | Entrée en vigueur du Decreto 3107 le 1-1-2020 (art. 4) ; mais **taux 10 %/5 % existent depuis la Ley 2421/2004** (le 10 % général depuis la Ley 125) : la date 2020 est celle de la loi actuelle, pas du taux. Source à mettre : ley6380_2019 art. 90 + decreto3107_2019 art. 4. |
| 7 | Transport public exonéré | « urban and interurban » (sans limite) | — | 2019 : trajet aller-retour ≤ 100 km (art. 100.3.h d'origine) ; depuis la **Ley 7067 (13-07-2023)** : tout transport public national de voyageurs. |
| 8 | Variable `iva` sans formule | — | non implémenté | Prévoir au minimum : taux art. 90, base art. 85, déduction art. 88-89. |
| 9 | Exonérations | liste partielle (art. 100.1-4) | — | Omet 100.5-7 (entités sans but lucratif, équipement éducatif, coopératives/mutuelles) et la perception sur services digitaux (art. 97). |
| 10 | Importations exonérées « diplomates, établissements éducatifs, coopératives » | « etc. » | — | Art. 100.4 et 100.6-7 ; cohérent mais incomplet. |

## 2. Références candidates

Aucune des références du dépôt n'est remplie (`site/*/references.json` vides à la date de la passe) : toutes sont à verser. `ley6380_2019` : même clé que la note IRP. Les identifiants suivent la demande (clé proposée) ; adapter à `émetteur-réf-année` si la convention du dépôt l'exige.

```json
[
  {"id": "ley6380_2019", "type": "legislation", "title": "Ley N° 6380 De modernización y simplificación del sistema tributario nacional", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[2019, 9, 25]]}, "number": "6380", "URL": "https://www.bacn.gov.py/leyes-paraguayas/9332/ley-n-6380-de-modernizacion-y-simplificacion-del-sistema-tributario-nacional", "note": "Libro II, Título I (IVA), arts. 80-106. Promulgación y publicación 25-09-2019 (BACN)."},
  {"id": "decreto3107_2019", "type": "legislation", "title": "Decreto N° 3107 Por el cual se reglamenta el Impuesto al Valor Agregado (IVA) establecido en la Ley N° 6380/2019", "authority": "Poder Ejecutivo de la República del Paraguay", "issued": {"date-parts": [[2019, 12, 19]]}, "number": "3107", "URL": "https://impuestospy.com/impuestos/decreto-n-3-107-2019", "note": "Relais non officiel ; texte officiel à verser depuis BACN (pièces jointes de la fiche de la loi) ou Gaceta Oficial."},
  {"id": "decreto8175_2022", "type": "legislation", "title": "Decreto N° 8175 Por el cual se modifica el artículo 19 del Anexo del Decreto N° 3107/2019", "authority": "Poder Ejecutivo de la República del Paraguay", "issued": {"date-parts": [[2022, 11, 7]]}, "number": "8175", "URL": "https://impuestospy.com/impuestos/decreto-n-8175-2022", "note": "Relais non officiel."},
  {"id": "ley7067_2023", "type": "legislation", "title": "Ley N° 7067 Que modifica el artículo 100 numeral 3) inciso h) de la Ley N° 6380/2019", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[2023, 7, 10]]}, "number": "7067", "URL": "https://www.bacn.gov.py/leyes-paraguayas/11881/ley-n-7067-modifica-el-articulo-100-numeral-3-inciso-h-de-la-ley-n-63802019-de-modernizacion-y-simplificacion-del-sistema-tributario-nacional", "note": "Publicada 13-07-2023, tras objeción total (Decreto 9153/2023) rechazada por ambas Cámaras."},
  {"id": "ley125_1991", "type": "legislation", "title": "Ley N° 125 Que establece el nuevo régimen tributario", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[1991, 12, 18]]}, "number": "125", "URL": "https://www.bacn.gov.py/leyes-paraguayas/2345/ley-n-125-establece-el-nuevo-regimen-tributario", "note": "Libro III, Título 1 (IVA), arts. 77-96. Publicación 07-01-1992 (BACN)."},
  {"id": "ley2421_2004", "type": "legislation", "title": "Ley N° 2421 De reordenamiento administrativo y de adecuación fiscal", "authority": "Congreso de la Nación Paraguaya", "issued": {"date-parts": [[2004, 7, 5]]}, "number": "2421", "URL": "https://paraguay.justia.com/nacionales/leyes/ley-2421-jul-5-2004/gdoc/", "note": "Art. 6: nueva redacción de los arts. 78-91 de la Ley 125/1991 (IVA). Date à confirmer sur BACN."},
  {"id": "mef-comparacion-ley125-ley2421-2025", "type": "report", "title": "Comparación del texto de la Ley 125/91 con el texto de la Ley 2421/04", "author": [{"literal": "Ministerio de Economía y Finanzas"}], "issued": {"date-parts": [[2025]]}, "URL": "https://www.mef.gov.py/sites/default/files/2025-08/Comparaci%C3%B3n%20Ley%20125-1991%20-%20Ley%202.421-2004.pdf", "note": "Tableau comparatif 2 colonnes, 60 p. (sha256 0a031ab8…1545)."},
  {"id": "mef-ifp-2024", "type": "report", "title": "Informe de las Finanzas Públicas de la República del Paraguay 2024", "author": [{"literal": "Ministerio de Economía y Finanzas"}], "issued": {"date-parts": [[2025, 2]]}, "URL": "https://www.mef.gov.py/sites/default/files/2025-02/Informe%20de%20las%20Finanzas%20Pu%CC%81blicas%202024.pdf", "note": "Tabla 2 (p. 22) : ingresos tributarios DNIT 2022-2023."},
  {"id": "mef-ifp-2025", "type": "report", "title": "Informe de las Finanzas Públicas de la República del Paraguay 2025", "author": [{"literal": "Ministerio de Economía y Finanzas"}], "issued": {"date-parts": [[2026, 3]]}, "URL": "https://www.mef.gov.py/sites/default/files/2026-03/IFP_2025_vf1.pdf", "note": "Tabla 2 (p. 26) : ingresos tributarios DNIT 2024-2025."}
]
```

## 3. Notions à glossaire

| EN | ES (officiel) | Source canonique |
|---|---|---|
| Value added tax (VAT) | Impuesto al Valor Agregado (IVA) | ley6380_2019, Libro II |
| Output VAT / input VAT | IVA Débito / IVA Crédito | ley6380_2019 arts. 87-88 |
| VAT cost or expense | IVA Costo o Gasto | art. 91 |
| Reduced rate (5 %) / general rate (10 %) | tasa del 5 % / tasa del 10 % | art. 90 |
| Family basket | canasta familiar | art. 90 c ; decreto3107_2019 art. 23 |
| Exempt (exonerated) supplies | operaciones exoneradas | art. 100 |
| Zero-rated exports and exporter credit refund | exportación exonerada ; IVA Crédito del Exportador | arts. 100.2, 101 |
| Personal/professional services (non-employee) | servicios personales y profesionales (sin relación de dependencia) | arts. 80, 82 ; decreto8175_2022 |
| Technical balance carried forward | saldo técnico | decreto3107_2019 art. 20 |
| Digital services | servicios digitales | art. 81.2.i, 84.5, 97 |
| Withholding / perception agent | agente de retención / de percepción | art. 97 ; decreto3107_2019 |
| Casual / habitual importer | importador casual / habitual | art. 82 |
| Tax Administration (DNIT) | Dirección Nacional de Ingresos Tributarios (DNIT) | loi de création non lue : à sourcer ; (avant : Subsecretaría de Estado de Tributación, SET, citée Ley 125 art. 252) |
| Public Finance Report | Informe de las Finanzas Públicas (MEF) | mef-ifp-2024 |

Note : la création de la DNIT (fusion SET + Aduanas) est citée par un cabinet (rsa.com.py, **NV**) ; la loi correspondante n'a pas été ouverte.

## 4. Lacunes (TODO, rien d'inventé)

1. **Textes officiels** : versions officielles (PDF BACN joints à la fiche 9332 : Ley 6380 58 MB, Decreto 3182…) ou Gaceta Oficial de la Ley 6380, des Decretos 3107/2019, 3667/2020, 5584/2021, 6738/2022, 8175/2022. Les décrets ont été lus sur impuestospy.com (relais).
2. **Date de Ley 2421/2004** (promulgation) et lecture de ses arts. 78-91 *en entier* ; contenu du Decreto-Ley 5/1952 (prédécesseur) ; taux réels appliqués entre 2004 et 2019 (l'exécutif a-t-il relevé les 5 % de l'art. 91 c-d ? décrets non cherchés) ; **date exacte du passage 8 % → 10 %** et de la mise en application effective de l'IVA après le 11-01-1992 (la Ley 125 permettait la suspension en 1992) ; Ley 125 : contribuables et exonérations originels.
3. **Contexte** (exposés des motifs 1991, 2004, 2019 ; accord FMI, rapports du Congrès) : non recherché.
4. **Loi « 6494/2024 »** : texte non ouvert, identité inférée du seul intitulé BACN ; confirmer qu'aucune loi 2024-2025 ne modifie l'IVA (SILpy, BACN « leyes por año »).
5. **Projets/lois 2020-2025** : canasta (art. 90 c ; panificados), services digitaux (arts. 81.2.i, 84.5, 97 sont dans la loi d'origine ; résolutions DNIT/SET d'application non lues : p. ex. Resolución General 39/2020 citée par BaseLegal comme réglementaire de l'art. 44 du Decreto 3107, **NV**), remboursement des exportateurs, IVA sur ventes d'immeubles : non couverts.
6. **Série de recettes** : 2022-2025 seulement ; pas de série avant 2022 ni mensuelle ; pas de décomposition IVA intérieur / IVA douane (non cherchée) ; aucun chiffre BCP vérifié ; la « projection 2026 BCP » du rapport reste non sourcée.
7. **Accès DNIT** refusé depuis cette session (essai curl et web_fetch sur dnit.gov.py : « fetch failed »/code 000) ; à rejouer depuis un autre réseau.
8. **PDF à verser** : `corpus/mef/` (IFP 2024, IFP 2025, comparaison 125/2421) + `sources/mef-provenance.csv` avec les empreintes ci-dessus ; fichiers téléchargés dans `/tmp/iva/` (volatil).
9. Registre : **sources à créer** — BACN (accès par fiche de loi), MEF IFP, impuestospy.com (relais, statut `indice`), baselegal.com.py. Séries à proposer pour `catalog.yml` : « Recaudación DNIT — IVA, Mm PYG », « Total impuestos recaudados DNIT ». Dispositif `dispositifs/iva.yml` : étapes = 125/1991 (1992) → 2421/2004 → 6380/2019 (1-1-2020) → 3107/2019 → 8175/2022 → 7067/2023.

## 5. Recherches infructueuses (fiches proposées pour le backlog)

| id proposé | Objet | Où / requêtes lancées (2025-12-18) | Couverture | Résultat |
|---|---|---|---|---|
| `iva-ley-6494-2024` | « Ley 6494/2024 (VAT Reform) » | web : « Ley 6494/2024 Paraguay IVA modificación » ; « bacn Ley Nº 6494 » | résultats de recherche ; BACN non parcouru par numéro | BACN signale une loi 6494 sans rapport (désafectación Luque) ; pas de réforme IVA trouvée |
| `iva-alquiler-100-2025` | décret/loi de 2025 sur le crédit IVA des loyers | web : « IVA alquiler oficina profesionales independientes 100 % … 2025 » ; « decreto 2025 … modifica artículo 19 Decreto 3107 » | jusqu'aux résultats web de 2025 | seul le Decreto 8175/2022 ressort |
| `iva-recaudacion-longue` | série IVA avant 2022, IVA intérieur/douane | web : « DNIT recaudación 2024 IVA… », « DNIT Recaudación por impuestos IVA IRE IRP » | IFP 2024-2025 seulement ; DNIT « Estadísticas » inaccessible ; IFP antérieurs non ouverts | à rejouer sur IFP 2019-2023 (mef.gov.py) |
| `iva-ley125-vigencia-taux` | date effective de l'IVA (1992/1993 ?) et du taux de 10 % | lecture Ley 125 art. 91, 253 | texte de BACN ; Decretos d'application et Gaceta non cherchés | non tranchée |
| `iva-dnit-acces` | accès dnit.gov.py | curl, web_fetch | — | échec connexion ; documents DNIT (présentation IVA, décrets) non lus |

Aucune fiche préexistante n'a été trouvée (aucun outil de fiches dans le dépôt : `sources/`, `corpus/` absents).

Technique utile (guide de recherche) : BACN publie, sur la fiche d'une loi, la liste des décrets réglementaires joints ; BaseLegal (`baselegal.com.py/docs/<uuid>`) affiche « Regulado por / Modificado por » par article ; impuestospy.com donne le texte intégral des décrets en HTML ; MEF publie un tableau comparatif Ley 125/Ley 2421 (60 p.) ; les IFP du MEF ont un « Tabla 2 » IVA/total DNIT par an.
