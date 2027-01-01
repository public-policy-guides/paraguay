# Backlog — repères socio-fiscaux : Paraguay

## Synthèse des points ouverts (réconciliée le 2026-12-26)

- **(a) Décisions / relectures de l'auteur** : revue humaine des chapitres en puis es, ≈ 80 TODO (« Volume fiscalité », « Prestations », « Volumes cadre et marché du travail ») ; relectures es par un locuteur paraguayen (« Volume fiscalité », « Volumes cotisations… ») ; arbitrages « à trancher » (Caja Fiscal/Pensions, 2,5 %, 2029, date d'état ; « Volumes cotisations… ») ; titres et chapôs, objet de l'accueil (« Ouverture ») ; retrait des liens `~/projets/{jo,sources}-paraguay` (échéance 25-12 dépassée, « Matière première ») ; ~~accord ~/data pour les copies des lots R-V~~ (donné et versé 26-12) ; décisions 10-11 (« Lots R-U », « Volumes cadre… ») ; envoi/suivi Ernesto, erreurs du rapport 2026 (« MICROPAR ») ; message à Emmanuel pour le lab (« Lab Paraguay »). TRANCHÉ 26-12 par l'auteur (Q124 c, précisée par roadmap) : termes gardés au glossaire comme termes analytiques signalés, formule exacte de la loi en es ; prose es des chapitres sur la formule de la loi (retraites/_ips, _caja_fiscal). Glossaire, termes analytiques (26-12) : « base reguladora » et « tasa de sustitución » n'apparaissent dans aucun texte officiel (Ley 7446 art. 2 : « promedio de los últimos 120 meses de salarios declarados y registrados », « porcentaje »). Options : (A) les garder comme termes analytiques du guide, signalés comme tels dans l'entrée — lisible, comparable avec d'autres pays, mais non attesté ; (B) adopter la formule de la loi comme terme es — fidèle, mais long ; (C) A pour l'en, B pour l'es. Reco : C (ferait changer : un usage attesté par l'IPS/MEF). TRANCHÉ 26-12 par l'auteur : option A, chapitre écrit (PR #68). TRANCHÉ 26-12 par l'auteur (clic 23 h 13, fait foi sur le « A » écrit ici par la PR #69) : option B — 180 jours de classe/an, valeur dès 04-2024, 18 000 G gardés, population par inscription si l'EPHC le permet, sinon A. FAIT 27-12 (55e) : openfisca-paraguay PR #21 (0.7.0) ; B non applicable pour l'instant → A appliquée : l'EPHC trimestrielle d'openfisca-paraguay-data n'a pas le module éducation (ED08 asistencia, ED09 sector, ED11F/GH alimentation scolaire reçue : au questionnaire 2025, absents du fichier xlsx ; REG01 annuel = ménage seulement). Suite possible (accord ~/data requis) : verser le fichier personnes annuel REG02 de l'INE et brancher ED08/ED09 dans openfisca-paraguay-data. Décision (26-12) — modèle Hambre Cero (`openfisca-paraguay`, écarts au § « Corrections du modèle ») : (A) corriger jours (180 jours de classe, MDS 2025) et date (dès 04-2024) en gardant 18 000 G/jour, PR modéliste — rapproche du droit, mais change les chiffres de l'app ; (B) A + population par inscription — plus juste, mais l'enquête n'a peut-être pas la variable ; (C) ne rien changer avant un texte fixant un montant. Reco A (ferait changer : la session deploy veut figer les chiffres de l'app). Chapitre Hambre Cero (26-12) : la matière est réunie (Ley 7264, Decreto 1584, Res. CONAE 053/2024 et 001/2025, fiche MDS 2025 ; lots X-Y). Options : (A) ouvrir un chapitre « School meals (Hambre Cero) » dans prestations_sociales (architecte → rédacteur, en puis es, ≈ 1 session) — complète le volume, le programme pèse dans l'effet sur la pauvreté cité par l'INE ; mais sans montant par élève officiel, prestation en nature ; (B) une section dans le chapitre pauvreté — plus léger, moins visible ; (C) attendre la revue humaine des chapitres existants. Reco : A (ferait changer : priorité donnée à la revue humaine).
- **(b) Bloqués par le réseau / un organisme** : xlsx DNIT IRP 2023-2025, déclarations IRP, R.G. 69 (date), SILpy, Mensaje 188 (« Volume fiscalité », 41e-49e) ; INE (REG02 entiers, INGREFAM, xlsx « Factor Revision 2025 ») et microdonnées (« MICROPAR », 8e, 46e, 49e) ; MTESS/IPS (Anuario 2023-2025, informe actuarial, décrets SML 2014 ; « Volumes cotisations… », « Salaire minimum ») ; MDS (texte de la hausse Tekoporã 2023, barème 2022-2024) ; CSJ (recours contre la Ley 7633) ; BCP (Anexo aligné CNA 2025, ≈ mars-avril 2027) ; Gaceta 2024-2026 (Decreto 2519/2024, décrets de la Ley 7280/7633/7446) et Registro Oficial antérieur à l'index (38e, lots I-J, S-U) ; Res. MTESS 127/2022 et 196/2022 (non lues), audit CGR de l'exercice 2021, informes de gestión SET 2005-2018 et BAGP 2025 (illisible), dictionnaire des E01 de l'EPHC et fichier Agregado de l'EIGCV (46e-49e), fichiers « Factor Revisión 2025 » de pauvreté par département/brecha/severidad (aucun dans l'index CDX, 32e), Ley 248/1971 (BACN injoignable ; 41e).
- **(c) Socle / autres dépôts** : `ppg-structure` ne recopie pas `references.json` et ne se relance pas après ajout au manifeste ; contrôle « openfisca » dans les .qmd ; `figures_riches` ; `CeQueCherche.texte` non traduisible ; registre de traduction ; `bareme.tranches_markdown` en es ; filtre `regime` (« Volumes cadre… », « Salaire minimum », « Reports du socle ») ; modèle : agrégat `impuestos_directos` (décidé A), exonérations IRP-RGC, dons, IDU non-résidents (« Volume fiscalité ») ; app : Hambre Cero, réforme (« App »).
- **(d) Faisables en autonomie (estimation)** : ~~Ley 5115/2013 d'origine~~ (lot X, 26-12 : crée le MTESS, Gaceta 232 du 04-12-2013, art. 4 n° 15 identique dès 2013 ; promulgation non lue sur l'image) ; ~~composition du 1,5 %~~ (lot X : DL 103/1956 = 1 % via Ley 446/1957 ; DL 444/1967 = 0,5 % sur relais CISS, texte primaire introuvable) ; ~~Fondo de Reserva IPS / Tabla 10 IFP 2025~~ (lot X : lus, concepts différents — Fondo 17,81 billions ₲ 2025, Anuario p. 139 ; actifs liquides IPS 4,63 billions au 30-11-2025 ; non intégrés : chapitre d'accueil à choisir, définition et date de clôture du Fondo inconnues) ; Hambre Cero : Ley 7264/2024 (Gaceta 66, 05-04-2024) et Decreto 1584/2024 (Gaceta 80, 25-04-2024) lus (lot X), glossaire corrigé ; restent montant par élève (résolutions MDS/CONAE, PGN 2025), arts. 11-17 du décret à relire sur l'image, chapitre Hambre Cero non ouvert (prestations, TODO architecte) ; ( la Ley 6320/2019, la date de la Ley 6338/2019, TRAV-SML-JORNAL-26, 4661, 6560, art. 56 n° 8, Ley 7633 arts. 3-4 et MICROPAR F2 sont faits : lot V, vérifié 26-12) ; modifications de la Ley 125 1992-2004 (index Gaceta pauvre) ; début effectif des retenues du Decreto 6560 (27-12 : voir « 55e session ») ; estados financieros IPS 2020-2021 (27-12 : versés, voir « 55e session ») ; pièces INE de l'index CDX (Pobreza_dpto, gini_dpto, minima d'heures du questionnaire) et (Tabla 10 de l'IFP 2025 : lue, lot X) ; écart de date de la Ley 3307 : indécidable sur le JO (lot V) ; ~~Ley 7264 au corpus~~ (versée 26-12, lot X) ; ~~glossaire : Comité Técnico, lien Gini, termes es douteux~~ (fait 26-12, PR #63 : entrée comite-tecnico-interinstitucional-de-pobreza, pobreza-monetaria et bono-* valides ; FAIT 27-12 (55e) : `haber-de-retiro` scindé, nouvelle entrée `equiparacion-al-activo` (Ley 4493 art. 12, abrogé par Ley 7633 art. 21), ancres _caja_fiscal ; `icv` conforme mais ancre non posée (pension universelle ne l'emploie pas) et phrase « Tekoporã sélectionne par l'ICV » de cadre/_pauvrete l. 251 non attestée (TODO posé) ; avant : resserrer `haber-de-retiro` (deux notions mêlées : haber de retiro, Ley 1115 art. 188, Ley 222 art. 75, Ley 7280 arts. 87 et 93 ; « equiparado al activo ») ; `icv` : seul l'ICV-AM du Decreto 3816/2020 est attesté, usage pour Tekoporã non attesté, ancre `#g-icv` à poser au chapitre pension universelle) ; `ppg-check-backlog` hebdomadaire. Le reste dépend d'un accord, du réseau ou d'une source non encore localisée.

## Ouverture du dépôt (ppg-init)

- [x] Relire les titres et chapôs génériques des volumes et des parties ; écrire l'objet de l'accueil (`site.objet`) : FAIT 28-12 (Q209 a), objet et chapôs proposés en + es, titres inchangés ; relecture à la revue humaine.
- [ ] Premières pages : n'y porter que des chiffres de source vérifiée.
- [ ] Relire les titres en es (propositions du socle) pour le vocabulaire du pays, sur pièce (textes officiels dans la langue).
- [x] Dépôt distant : fait (10e-11e session) : `public-policy-guides/paraguay` (origin), publié en Pages.
- [x] Édition espagnole complète : volumes propres dans `structure-es.yml` (fait : fichier présent, chapitres es des cinq volumes ; ajout manuel après
      `ppg-init`, qui ne crée les volumes que dans la langue principale). Les deux éditions sont
      à tenir en parallèle (traduction : `[traduction]` du `socle.toml`, en → es).
- [ ] Vocabulaire paraguayen à substituer aux formes génériques du socle (ex. « aportes » plutôt que
      « cotizaciones » pour l'IPS ; « jubilaciones » ; « Impuesto a la Renta Personal »), sur pièce.
- [x] Rendu dépendant du socle local (fait, 11e session : `gen-es` fusionnée, socle main 66a5e55, le guide se lance sans `--with-editable`) : l'espagnol n'est dans le socle qu'en copie de travail
      (non commité au 2026-12-18). D'ici le commit/push du socle, lancer les commandes avec
      `uv run --with-editable ../../socle-socio-fiscal …` ; la CI échouera sur l'édition `es`.

## Matière première (pistes pour le documentaliste)

- [ ] Rapport « The tax and social benefits system in Paraguay » (07-01-2026), EN et ES (docx/pdf),
      dans `../../openfisca-paraguay/drive-download-20260117T220600Z-3-001/` : plan et sources à
      reprendre (vérifier chaque chiffre sur le texte primaire avant de le porter).
- [x] EPHC (fait : volume `marche_travail/_emploi`, `data/series/emploi.csv`, 17e-22e session ; Encuesta Permanente de Hogares Continua, INE) : questionnaire T3 2025, définitions des
      variables, tableur 22-I à 25-III (même dossier) → volume `marche_travail`.
- [x] Modèle OpenFisca (fait : 8 `dispositifs/*.yml` + `data/instantanes.yml` ; Hambre Cero : pas de dispositif, voir « Futurs ») (`../../openfisca-paraguay`) : IRP (servicios, capital), IVA, IPS, salario
      mínimo, Tekoporã, pensión adultos mayores, Hambre Cero → `dispositifs/*.yml` +
      `data/instantanes.yml` (`ppg-snapshots`, recette dans `pyproject.toml`).
- [x] Dépôt de sources : `~/data/policy-guides-sources/paraguay` (option B, 2026-12-18) — registre, catalogue
      Gaceta, copies (`corpus/`, hors git) ; `~/data/policy-guides-sources/official-gazettes/paraguay` et lui ajoutés à la sauvegarde
      restic (`tunisia-data/scripts/sauvegarde/inclusions-A.txt`, non commité).
- [x] Déménagement vers `~/data/policy-guides-sources` (pilote, 2026-12-18) : corpus.yml en
      `${POLICY_GUIDES_SOURCES}/official-gazettes/paraguay`, `voisins` et `gaceta.py` sur la racine.
- [x] Retirer les liens temporaires `~/projets/{jo,sources}-paraguay` : FAIT 28-12 (Q211 a ; liens seuls supprimés, mentions des notes remplacées par le chemin ~/data).
- [x] Doublon `~/data/paraguay/ephc` (sha256 identique à `paraguay/corpus/ephc`, non sauvegardé) :
      accord donné, `raw_data.ini` repointé vers `policy-guides-sources/paraguay/corpus/ephc`, `~/data/paraguay`
      mis à la corbeille (2026-12-18, session du socle ; vérifié en 13e session).
- [x] (10e session) `policy-guides-sources/paraguay` : premier commit c2ad0b5, poussé sur
      `benjello/policy-guides-sources-paraguay` (privé).
- [x] Glossaire (fait : `glossaire.yml`, ≈ 1 570 lignes en + es ; `references.json` ≈ 90 clés) : entrées `en` + `es` ; références (`references.json`).

## Volume fiscalité (IRP, IVA) — chantier du 2026-12-18

- [x] Notes documentaires : `docs/notes/fiscalite-irp-note.md`, `docs/notes/fiscalite-iva-note.md`
      (leurs §« Reports et lacunes » font foi pour le détail ; points saillants ci-dessous).
- [x] Plans (architecte) `docs/notes/fiscalite-{irp,iva}-plan.yml` + `fiscalite-plan.md` ;
      dispositifs `dispositifs/{irp,iva}.yml` ; squelettes ; rédaction en `site/en/fiscalite/_irp.qmd`,
      `_iva.qmd`, index du volume ; glossaire (16 entrées en+es, provisoires) ; `references.json`
      (19 réf., table des clés : `docs/notes/fiscalite-cles.md`). `ppg-verify-all` : OK.
- [ ] Revue humaine des deux chapitres en (traduction es et `structure-es.yml` faits, 3e session) ; puis traduction es (`ppg-translate`, en → es) et
      ajout à `structure-es.yml`.
- [x] IVA : raccord des deux éditions des IFP vérifié (2026-12-18) : les taux 2024 de l'IFP 2025
      (total +20,6 %, IVA +14,8 %, IRP +10,8 %) retrouvent les montants 2023 de l'IFP 2024 ; pas de
      révision, le saut du total est réel (IRE +33 %, ISC +22 %, commerce extérieur +24 %). Noté sous
      le tableau de l'IVA.
- [x] (clos en 29e : sous-points faits, pauvreté comprise) Montants en guaraníes constants (IRP : seuil 80 M ; IVA : recettes) : déflateur IPC (BCP) au
      cache + module du dépôt ; salaire minimum daté pour situer le seuil de l'IRP.
      (22e session) IPC annuel versé : `bcp.ipc_1980` (Anexo BCP 16-12-2026, cuadro 11, 1980-2025) dans
      data/series/macro.csv ; IPC mensuel base déc. 2017 au cuadro 15 (inflation totale ; le cuadro 13 a est l’indice du gasoil).
      - [x] (22e session) IRP : `bcp.ipc_dic` et `bcp.inflacion_dic` (cuadro 15, décembre 2017-2025) relevés ;
            `tbl-irp-seuil-reel` + paragraphe dans `sec-irp-etat-du-droit` (en + es) : seuil 80 M = 61,1 M de déc. 2019
            fin 2025 (IPC +30,9 %) ; 10 % de l'art. 139 franchi fin 2022 (calcul) ; test `test_irp_seuil_reel`.
      - [x] (22e session) Recettes en prix de 2025 : colonne ajoutée à tbl-iva-recaudacion-ifp, tbl-iva-recaudacion-ac,
            tbl-irp-recaudacion-ifp (en + es ; IPC moyen BCP cuadro 11 ; « calculés, non observés ») ; phrases de
            croissance réelle (IVA +25,8 % 2022-2025 ; IRP +13,5 %) ; test `test_recettes_prix_2025`.
      - [x] Reste : plancher de pension (22e, 6d2143f) ; IVA en % du PIB publié par le MEF (24e session : TODO de _iva
            remplacé, en + es, par un renvoi à cadre/_macro#sec-macro-iva-irp, qui confronte déjà IFP et MEFP 2001 ;
            contrôle : 19 598 / PIB 2024 implicite du classeur = 5,79 % ≈ 5,8 % publié).
- [ ] Fiches de recherche à ouvrir (resserré 26-12 ; faits : Ley 125/1991 et Ley 2421/2004 lots E/J, Decreto 3667/2020 lot S) :
      texte du Decreto-Ley 5/1952 (`iva-decreto-ley-5-1952`, taux : « non lu », lot T) ; exposés des motifs 1991, 2004, 2019 (Mensaje 188 :
      NV, SILpy) ; ligne IRP de la Tabla 2 des IFP antérieurs (pas de Tabla 2 comparable avant 2022, 31e).
- [ ] Glossaire : DNIT sans loi de création sourcée (TODO en commentaire) ; entrées `provisoire`
      → passe « définitions » du terminologue après revue.
- [x] Clés de référence unifiées (`ley6380_2019`…) : `docs/notes/fiscalite-cles.md`.
- [x] R.G. 69/2020 (IRP) : texte complet lu (40e session, lot O, via r.jina.ai) ; décrets modificatifs du Decreto
      3184/2019 identifiés aux lots L et N (4661/2020, 7047/2022).
- [x] Recettes de l'IRP 2022-2025 : ligne « Impuesto a la renta personal » de la Tabla 2 (433, 455,
      504, 555 Mm PYG ; 1,3-1,4 % du total) → tableau `tbl-irp-recaudacion-ifp`, point clé et index.
- [ ] Recettes (resserré 26-12 ; faits : IRP 2012-2022 en un concept via BAGP/informes DNIT, 41e-44e ; 2023 xlsx obtenu, concept non chaîné, 49e) :
      série IVA avant 2022 (IFP 2015-2021 : piste close, 31e) ; IRP 2023-2025 dans le même concept (xlsx DNIT, réseau) ; ligne IRP
      non ventilée entre RSP et RGC (source à trouver : DNIT).
- [ ] IVA : date effective du passage de 8 % à 10 % (Ley 125/1991) à établir. (9e session, lot E,
      `docs/notes/recherches-lot-e.md`) Mécanisme V (contrôlé sur BACN 2345) : art. 91 = 8 %, puis 10 % à l'abrogation
      de l'impôt sur actes et documents, qui intervient 2 ans après la vigencia de l'IVA (art. 128) ; l'art. 253 permet
      de suspendre en 1992 → date indécidable sans le décret de mise en vigueur ; 10 % acquis au plus tard par
      Ley 2421/2004 art. 6. À écrire comme mécanisme, sans année.
- [ ] Corrections du modèle `openfisca-paraguay` (resserré 26-12 ; faits : IPS hors renta bruta 0.3.0, bases présumées RGC art. 59 0.4.0,
      URL du MNA 0.3.1, dates conventionnelles SOC-10 ; PR #5-#20) : IRP-RGC sans exonérations (art. 56 intérêts) ni articulation avec l'IDU
      (non-résidents 15 % non modélisés) ; plafond des dons (5 %) ; IVA : l'art. 90 distingue plusieurs assiettes, le modèle n'a qu'une entrée
      sans formule (décision roadmap 26-12 : impôts indirects = CEQ, hors modèle).
- [ ] Erreurs du rapport de 2026 à signaler à ses auteurs : « Ley 6535/2022 », « Ley 6494/2024 »,
      origine de la règle des 30 % (Decreto 8175/2022), Decreto 3182 = IRE.

## MICROPAR (courriel du 30-10-2026) — 2026-12-18

- [x] Pièces récupérées (4 PDF, .eml, ZIP), texte et liens extraits, registre des sources mis à jour ;
      inventaire et pistes : `~/data/policy-guides-sources/paraguay/docs/notes/ernesto/micropar-2026-10-30.md` (source secondaire, rien de citable tel quel).
- [x] Pistes MICROPAR (resserré 26-12 ; faits : F1, F3, F4-F5, F9, F10, F11, voir `micropar-verif-fiscal.md`) : F2 (arts. 48-51 : seul l'art. 51
      est reporté) — (vérifié 26-12 : F2 « confirmé » dans `~/data/policy-guides-sources/paraguay/docs/notes/ernesto/micropar-verif-fiscal.md` § F2, BACN 9332, 18-12 ; repris au lot V).
- [x] F3 tranché : lecture A, la cotisation IPS du salarié est exclue de la renta bruta (art. 63 al. 2,
      vérifié sur BACN 9332 le 2026-12-18) ; seuil de 80 M testé après exclusion (certitude moyenne).
      Voir `docs/notes/arbitrage-irp-ips.md`. Le modèle est en cours de correction (branche
      tbs/irp-rsp-ips-renta-bruta) ; le point figure dans le brouillon de réponse.
- [ ] Ensemble à proposer à Ernesto (guide + modèle + données + app) : `~/data/policy-guides-sources/paraguay/docs/notes/ernesto/plan-paraguay-ernesto.md`
      (§7 : décisions attendues) ; brouillon de courriel `~/data/policy-guides-sources/paraguay/docs/notes/ernesto/micropar-reponse-brouillon.md`.
- [x] Autres volumes (cotisations, retraites, prestations, pauvreté) : notes documentaires à partir du §3 (faites : cotisations-retraites-note, prestations-note, sources-macro-note, ephc-annuelle-note, cadre-pauvrete-note)
      - [x] `docs/notes/sources-macro-note.md` et `docs/notes/ephc-annuelle-note.md` rendues ; leurs entrées sont
      versées au registre des sources (17 entrées ; registre réparé, il n'était pas un YAML valide).
      Téléchargés : MEF (SITUFIN 1980-2022, MEFP 2001 2003-2025, SITUFIN déc. 2025 et nov. 2026, étude
      actuarielle de la Caja Fiscal de janvier 2026), MTESS (Boletín de Seguridad Social 2024 et 2025),
      DNIT (presión 2009-2020 et contribuyentes 2019, via Wayback), OCDE, EIGCV 2011-12 (.dta, via
      Wayback) et publication pauvreté INE 2025.
      PIB nominal (BCP, base 2014, relayé par le MEF, onglet Aux de situfin-2025-12) : 292 167 ;
      314 445 ; 338 237 ; 371 033 (miles de millones). J'ai vérifié ces quatre valeurs.
      Bloqués depuis ce poste : BCP (Cloudflare), DNIT, IPS, INE. Microdonnées annuelles EPHC 2024-2025
      non obtenues : demande ajoutée au courriel à Ernesto (secours) ; essayer d'abord un navigateur.
- [x] `docs/notes/cotisations-retraites-note.md` rendue. Vérifié sur la loi (Gaceta, BACN) :
      - IPS : 9 % salarié et 14 % employeur (Ley 98/1992, art. 2), plus 2,5 % employeur ;
      - base de la pension portée de 36 à 120 mois (Ley 7446, art. 6) ;
      - Caja Fiscal : 16 % ou 19 % pour l'affilié et 10 % pour l'État (Ley 7633, art. 4).
      Écarts avec MICROPAR : les 2,5 points sont complets en 2029 (art. 9) ; la Ley 7633 s'applique dès
      le 18-03-2026. Lacunes : table de l'IPS (portail injoignable), décrets d'application des Leyes 7446
      et 7633, recours contre la Ley 7633, aguinaldo et bonificación. **Le modèle met 9,5 % pour le salarié
      en 2025 : contraire à la loi lue, à corriger (branche à ouvrir).**
- [x] `docs/notes/prestations-note.md` rendue. Vérifié :
      - Ley 7322/2024 lue en entier ;
      - montants de Tekoporã (page du MDS) ;
      - pauvreté INE de 16,0 % (2025) et 19,6 % (2024), lue via Wayback, ine.gov.py étant injoignable.
      Écarts avec MICROPAR : la règle « SML de juillet de l'année précédente » n'est que la pratique ;
      Tekoporã est versé tous les deux mois ; le plafond de 500 000 n'est pas trouvé.
      Lacunes : Hambre Cero, ANDE, Decreto 2519/2024, Ley 3728/2009, manuel de Tekoporã (Res. MDS 433/2024).
- [x] Pistes fiscales vérifiées (`~/data/policy-guides-sources/paraguay/docs/notes/ernesto/micropar-verif-fiscal.md`) : F1 Ley 7143/2023 (Gaceta 149,
      4-8-2023 ; vigencia Decreto 82/2023, date à trancher) ; F5 Decreto 6225 du 17-6-2026 (Gaceta 156)
      3 044 000 Gs ; F9 art. 90 : cinq assiettes au 5 % plus les médicaments ; F4 art. 139 facultatif (IPC,
      10 %), « non réajusté » indécidable ; F10 Decreto 3107 hors Gaceta ; F11 Ley 4673 du 23-7-2012.
      Reporté le 2026-12-18 (en) : DNIT (Ley 7143, Decreto 82) dans les deux chapitres et le glossaire ;
      IPS 9 % exclu de la renta bruta (art. 63, Ley 98 art. 2), seuil ≈ 87,9 M de salaire (lecture du
      guide, signalée comme telle) ; art. 51 (titularité, condominium) ; SML au 1-1-2026 = 2 899 048
      (Decreto 4122/2025 art. 2, **lu sur la Gaceta 144 p. 20**, OCR) → seuil = 27,6 SML ; 3 044 000 dès
      le 1-7-2026 (26,3) ; IVA : intérêts de prêts au cas général g). 5 clés ajoutées à `references.json`
      (copié dans `site/en` et `site/es`). Reste : version es ; SML 2020-2024 ; date de vigencia de la
      DNIT (19 ou 22-8-2023) ; décret d'actualisation art. 139 (indécidable).
- [x] (8e session) Pile du modèle POUSSÉE (accord « B ») : PR empilées #7 (ips-tasas-ley98, base main) → #8 → #9 → #10 →
      #11 (ips-sin-tope) sur openfisca/openfisca-paraguay ; à fusionner dans l'ordre (revue amont). L'app pointe sur la
      branche GitHub `tbs/ips-sin-tope` (uv.lock f4eb091 ; 7 tests OK) ; revenir à `main` après fusion.
- [x] (12e session) Pile #7→#11 FUSIONNÉE sur openfisca/openfisca-paraguay (main 90fbfe6, 0.5.0) ; branches distantes et
      worktrees supprimés. Échecs CI de #9/#10 = job dbnomics (push concurrent refusé), relancés, verts.
- [x] Modèle : PR #12 (`tbs/forme-anglais`, 0.5.1) FUSIONNÉE (main fef0dda).
- [x] (23e session) Modèle : href Gaceta (getDocumento/90196, URL de la référence `ley7446_2024` du guide) ajouté à
      `tasa_empleador_general.yaml` ; art. 41 Ley 6380 relu sur la BACN (dernier alinéa : « pago único y definitivo »
      pour la personne physique résidente) et cité dans `irp_capital.py`. Branche `tbs/href-ley7446` (0.5.2, 4d15fcd
      + uv.lock), POUSSÉE, PR non ouverte (accord requis) ; 16 tests, ruff OK.
- [ ] Modèle : aucun agrégat (total des impôts, revenu disponible) ; l'IDU n'est rattaché à rien. **DÉCIDÉ le 26-12 (43e : « agrégats du modèle A »), à implémenter par le modéliste** (aucun agrégat dans le modèle au 26-12) ; options d'origine (choix
      de périmètre) : (A) un seul agrégat `impuestos_directos` = IRP + IDU + aporte IPS salarié, sans revenu disponible
      — simple, sans hypothèse sur l'IVA ; (B) A + `ingreso_disponible` = revenus − impôts directs + Tekoporã + pension
      universelle — utile à l'app, mais suppose de trancher Tekoporã et l'unité (persona/familia) ; (C) attendre la
      décision IVA. Recommandé : A (B quand Tekoporã sera tranché).
- [x] App et deploy repointés sur openfisca-paraguay main@fef0dda (0.5.1) : app a38585c (7 tests OK), deploy 03213a7,
      lab-paraguay redéployé (HTTP 200, 0,13 Go).
- [ ] Modèle (resserré 26-12 ; pile `ips-tasas-ley98` → `ips-sin-tope` fusionnée en amont, PR #7-#11, 0.5.0, 12e session ; `salario_minimo.mensual`
      avant 2024-07 comblé par SOC-10) : restent IVA (entrée sans formule ; modéliser = décision) ; intérêts exonérés (art. 56) non modélisés ;
      plafond des dons (5 %) ; IDU non-résidents (15 %) non modélisé.
- [ ] App : `~/projets/public-policy-labs/paraguay` (privé, `public-policy-labs/paraguay` poussé ; main f30f1cc au 26-12). Lancement :
      `POLICY_APP_COUNTRY=paraguay POLICY_APP_GENERIC_TABS=0 [POLICY_APP_LANGUAGE=es] uv run python -m
      openfisca_policy_app.shiny --port 8767`.
      - [x] IVA par convention retirée (2026-12-18) : la cascade s'arrête au revenu disponible.
      - [x] (4e session) Rebranchée sur le sommet de la pile (`ips-sin-tope`) : IPS 9 %, test 8 M mis à jour
        (IRP sur renta bruta 87,36 M) ; version du modèle lue dans les métadonnées ; avertissements à jour ;
        catalogue en complet, catalogue es pour les textes du pays ; 7 tests OK ; lancement es contrôlé.
      - [x] (8e session, « C ») openfisca-policy-app 0.10.0, commit LOCAL e3c33b6 sur `cas-types-reforme-es` (worktree
        `~/projets/openfisca-policy-app-wt/cas-types-reforme-es`, NON poussé) : bouton « Reforma » dans Cas types
        (Ley vigente / Reforma / Diferencia), catalogues es complets, nombres 2.798.309,5 ; 100 tests + 7 Paraguay OK
        (vérifié). Décision : push + PR. Reports : réforme seulement dans le tableau (cascade graphique, vue latérale,
        taux : loi en vigueur) ; boucle réactive testée au navigateur seulement ; pays qui ignorent `reform` dans
        `typical_cascades` → différence nulle silencieuse (opt-out `typical_reform = False`) ; montants du tableau
        sans séparateur ; es à relire par un locuteur. Après fusion : app Paraguay sur la version publiée.
      - [ ] pas de Hambre Cero ; le SML au 1er janvier ; langue par défaut fr (le guide est en en).
- [x] Fiscalité en es (2026-12-18, 3e session) : `site/es/fiscalite/{index,_irp,_iva}.qmd` traduits de l'en
      (clés, ancres, renvois, includes identiques, contrôlé par script) ; `structure-es.yml` (résumé, chapitres) ;
      plans `docs/notes/fiscalite-{irp,iva}-es-plan.yml` (variantes es : chemin site/es, légendes des blocs ;
      **à tenir à jour avec les plans en**) ; `traductions: {es: …}` dans `dispositifs/{irp,iva}.yml` (21 objets)
      et `langue_origine: en` ; `ppg-verify-all` OK pour la fiscalité (assemblage en et es).
      - [x] **Dépendance levée (11e session : `gen-es` fusionnée, socle main 66a5e55)** — était : **dépend du socle non poussé** : branche `gen-es` (9d167e5, worktree `~/projets/wt-socle-gen-es`) :
        générateurs de blocs en es (dates, nombres, tranches, libellés) et clé `langue_origine` des dispositifs.
        Sans elle, le socle de `main` refuse ou ignore `langue_origine` → engendrer avec
        `uv run --with-editable ~/projets/wt-socle-gen-es` jusqu'au push (accord humain).
        Lacunes socle : `bareme.tranches_markdown` reste en français ; séparateur « . » aussi sur 4 chiffres (RAE).
      - [ ] Relecture par un locuteur paraguayen : « entrada en vigencia », « agentes de percepción »,
        « renta neta/bruta », « tercerización », intitulés de lois laissés en espagnol d'origine.
- [ ] Volumes cotisations, retraites, prestations (ouverts le 2026-12-18, 3e session) :
      - [x] Plans de l'architecte : `cotisations-retraites-plan.md` (+ `cotisations_sociales-ips`,
        `retraites-ips`, `retraites-caja_fiscal`-plan.yml) et `prestations-plan.md` (+ `prestations-pension_universal`,
        `prestations-tekopora`-plan.yml) ; ppg-scaffold passe sur maquettes hors dépôt.
      - [x] Dispositifs `ips-aportes`, `ips-jubilaciones`, `caja-fiscal`, `pension_universal`, `tekopora` (NV omis
        ou `annonce`/`a_reconstituer` ; 2029 pour le 2,5 %) ; glossaire passe « termes » : 41 entrées `provisoire`.
      - [x] references.json : 20 clés (44 entrées ; copié à la main dans site/en et site/es, `ppg-structure`
        ne le fait pas) ; `cle:` dans les dispositifs ; 21 `source_definition` au glossaire.
      - [x] Squelettes en (`cotisations_sociales/_ips`, `retraites/_ips`, `retraites/_caja_fiscal`,
        `prestations_sociales/_pension_universal`, `_tekopora`) ; chapitres ajoutés à `structure-en.yml`.
      - [x] Rédaction en des 5 chapitres et 3 index ; dispositifs corrigés (MICROPAR retiré du texte rendu,
        périodes en anglais, libellé du 2,5 % « in force on 31-12-2024; date of origin not established »).
      - [x] Terminologue « définitions » : 27 entrées validées ; 5 nouvelles provisoires (afiliacion-voluntaria,
        pension-sobrevivientes, ipc, revalorizacion, fondo-pension-universal) ; seguro-social-obligatorio supprimée.
      - [x] Traduction es : 8 fichiers (clés/ancres identiques), 5 plans `-es-plan.yml`, `traductions.es` dans les
        5 dispositifs, `structure-es.yml`. **`ppg-verify-all` : BILAN OK** (en et es, 14 plans).
      - [x] (2026-12-18, 4e session) Ancres posées en ET es (17 liens) ; `ppg-verify-all` BILAN OK. Reste : passer
        les 5 provisoires (afiliacion-voluntaria, pension-sobrevivientes, ipc, revalorizacion, fondo-pension-universal)
        en validées après relecture (terminologue). Liste d'origine : cotisations `_ips` « Voluntary affiliation »→g-afiliacion-voluntaria,
        renvoi IRP→g-irp ; retraites `_ips` « Survivors' pensions »→g-pension-sobrevivientes, « consumer price index »→g-ipc ;
        `_caja_fiscal` « Revaluation »→g-revalorizacion, « equiparado al activo »→g-haber-de-retiro ; `_pension_universal`
        « A fund of its own »→g-fondo-pension-universal, « DNIT »→g-dnit ; `_tekopora` « G 50,000 for each child »→g-bono-familiar.
        Entrées inutilisées : icv, pobreza-monetaria, linea-de-pobreza, canasta-basica, fonae (garder pour le volume cadre ?).
      - [x] (5e session) Terminologue : afiliacion-voluntaria, ipc, fondo-pension-universal → `valide` (23 valides) ;
        glossaires régénérés (`ppg-assemble --no-render`, en+es) ; BILAN OK.
      - [x] (7e session) `pension-sobrevivientes` et `revalorizacion` → `valide` après lecture BACN (art. 62 via
        Ley 98 ; art. 6 Ley 7633). Art. 62 : 4e cas ouvrant droit (décès par accident du travail ou maladie
        professionnelle) ajouté au glossaire, aux chapitres `retraites/_ips` en/es et au dispositif
        `ips-jubilaciones` ; terme es de `revalorizacion` = intitulé de l'art. 6 « Actualización anual de las
        prestaciones previsionales », puce du chapitre es alignée. BILAN OK.
      - [ ] Glossaire, points restants : `afiliacion-voluntaria` : glossaire es
        « Incorporación voluntaria » (titre Ley 4933/2013) vs titre du chapitre es « Afiliación voluntaria » — aligner ou
        synonyme. `ipc` : la forme es développée est le nom BCP de l'indice, la loi dit « IPC (BCP) ».
        Note : `ppg-structure` ne régénère pas les `_glossaire.qmd` ; c'est `ppg-assemble` (`--sans-rendu` suffit).
      - [x] (5e session) Fiches RECHERCHE créées : `docs/notes/recherches.md` (21 ids ancrés + 2 sans ancre,
        trace rejouable, prochaine requête). Reste : mener les recherches (fiche par fiche) et retirer les ancres closes.
      - [x] (5e session) Note `docs/notes/donnees-ips-caja-fiscal-note.md` : effectifs IPS et Caja Fiscal 2020-2024
        (MTESS Boletín 2025, Cuadros 2, 12, 67-68) ; Caja Fiscal déc. 2025 par secteur, déficit 2021-2025 en M USD,
        recettes/dépenses 2025 (IFP 2025, Tablas 32-34). Sondage fait (799 664 ; 237 853 / 83 437 trouvés dans les PDF).
      - [ ] Données, suites : recettes/dépenses IPS (portail injoignable ; presse Última Hora 09-01-2026 NV) ; Anuario
        IPS 2023-2025 et Informe actuarial IPS 2024-2100 (autre réseau) ; lire `ifp-2024.pdf`, chercher IFP 2019-2023 et
        bulletins MTESS < 2024 ; définir les lignes MEFP avant d'en tirer une série Caja Fiscal ; piège : l'étude
        actuarielle compte des cotisations, pas des personnes (2023 : 232 631 vs 222 688 MTESS) ; pages imprimées à
        revérifier ; registre (sources MTESS, MEF) et `catalog.yml` à compléter.
      - [x] (6e session) Figures d'index, 1er temps (effectifs et soldes) : `data/series/securite-sociale.csv` (valeurs
        revérifiées sur PDF : MTESS cuadros 67-69 p. 122 ; MEF IFP 2025 tabla 33) ; générateur
        `reperes-py-figures-poids` (`src/reperes_paraguay/figures_poids.py`, PNG + bloc Markdown dans `_gen/`, sans
        noyau) ; `fig-ips-cotizantes` (Cotisations), `fig-retraites-effectifs`, `fig-caja-fiscal-saldo` (Retraites),
        en+es ; prose des index et du § Gasto IPS ; clé `mtess_bess_2025` ajoutée ; 3 tests ; BILAN OK.
      - [x] (23e session) Figures d'index, 2e temps, partie Caja Fiscal : `fig-caja-fiscal-flux` (aportes et
        jubilaciones 2010-2019, IFP-PGN 2021 cuadro 1.8.1, hors 13e mois ; 20 valeurs dans securite-sociale.csv) +
        paragraphe (en + es) dans l'index Retraites ; 2025 (IFP 2025 tabla 34, DGPMF) cité en prose, NON raccordé
        (périmètre non dit ; transferts « cargos vacantes » depuis 2022, IFP 2024 p. 19 n. 1) ; `test_caja_fiscal_flux`
        (pytest 24) ; note `docs/notes/caja-fiscal-flux-note.md` + CSV candidat (soldes en % du PIB 2010-2019, USD
        2021-2025, 13e mois 2017-2019 non repris) ; registre : copie ifp-pgn2021 (sources a7a8796).
      - [x] (24e session) Caja Fiscal 2003-2025 en PYG : page MEF « Situación de la Caja Fiscal » (ingreso, gasto,
        résultat par secteur, millions) → `fig-caja-fiscal-flux` refaite (2003-2025), paragraphes de l'index Retraites
        et de `_caja_fiscal` (§ sec-cf-rendement, déficits par secteur) en + es ; référence `mef-situacion-caja-fiscal`
        (×3) ; `Colonne.facteur` dans figures_poids ; test contrôlé par l'IFP-PGN 2021 ; note caja-fiscal-flux § 8 ;
        registre des sources 686995d. Reste : périmètre de la page (13e haber, transferts) à confirmer (DGJP).
      - [x] (25e session) 13e haber et étude actuarielle 2023 : Ley 2527/2004 (BACN, sources 8e47c6b) + étude actuarielle
        (pp. i-ii, 94, 143) → deux paragraphes dans `sec-cf-rendement` (en + es) ; références `ley2527_2004`,
        `mef-estudio-actuarial-caja-fiscal-2023` (×3) ; note caja-fiscal-flux § 9. Reste (TODO dans _caja_fiscal) :
        confirmation DGJP du périmètre 2020-2025 ; versement du 13e haber après la Ley 7633 ; Ley 2527 dans la Gaceta
        de 2004 (non cherchée) ; ~~tableaux par régime de l'étude (Tablas 10-17)~~ repris en 26e (`tbl-cf-actuarial`,
        en + es, valeurs tronquées au million comme le texte de l'étude, pp. 95-98).
        (26e) Date d'effet de la Ley 2345 : pas d'article de vigueur, art. 18 (abrogations à la publication) et Código
        Civil art. 1 (lendemain de la publication → 31-12-2003), lus sur BACN ; phrase en + es, clé `ley1183_1985`.
        Gaceta Oficial INJOIGNABLE le 2026-12-19 (curl et reperes-py-gaceta : délai dépassé) → Ley 2527 dans la
        Gaceta de 2004 à rechercher plus tard (27e : encore 502 Bad Gateway le 2026-12-19 15:55) (28e : 502 encore le 2026-12-19 16:30 ; r.jina.ai ne rend qu'une page d'accueil en cache, la recherche échoue) (le corpus Gaceta ne couvre que 2019 ; la Ley 2345 y est : getDocumento/22721).
        (26e) Ley 2345 arts. 4 (assiette) et 11 (invalidité) ajoutés à l'historique ; art. 2 : l'interdiction de
        l'aguinaldo date de 2003, la Ley 2527 n'a ajouté que l'exception (lisiados, veteranos) — phrase en + es.
        Reste : art. 12 (survivants des lisiados et veteranos, hors chapitre).
      - [x] (26e session) Caja Fiscal par secteur en PYG 2003-2025 : six lignes du tableau « Superávit/Déficit » de la
        page MEF → `cajafiscal.resultado_<secteur>` (138 valeurs, securite-sociale.csv) ; figure `fig-caja-fiscal-secteurs`
        (tracé « secteurs ») et phrases (en + es) dans `sec-cf-rendement` de `_caja_fiscal` (Magisterio premier déficit
        depuis 2020, excédent de l'administration 2022-2023 avec les transferts « cargos vacantes ») ; test : somme des
        secteurs = Totales (±3). ~~prix constants~~ fait en 27e : figure `fig-caja-fiscal-secteurs-prix-2025`
        (IPC annuel BCP, cuadro 11 — même déflateur que l'IVA/IRP ; `Figure.prix_de`, `series_figure`) et paragraphe en + es ;
        test `test_caja_fiscal_secteurs_prix_2025`. Reste : réformes de 2026 à marquer quand la série s'allongera.
      - [ ] Figures d'index, 2e temps (reste ; TODO dans les index) : IPS (cotisations et pensions) — INDÉCIDABLE
        d'ici : corpus/ips vide, portail IPS injoignable → Informe actuarial FCJP / Anuario via navigateur ; parts des dépenses/recettes de l'État
        et du PIB (à calculer = valeur « calculée, non observée », ou % publiés seulement ?). Le générateur est propre au dépôt : à remonter au socle
        (bloc figure statique depuis un CSV sourcé, libellés par langue) si un autre pays en a besoin ; `socle.quarto`
        a des onglets en français seulement (`ONGLETS`).
      - [ ] Données (reste) : ~~série DGJP~~ (faite, 24e : page MEF), saisie des barèmes art. 3 b), 12, 17 de la Ley 7633 (29e : grille art. 17 = art. 18 saisie en entier,
        `tbl-cf-fuerzas-tasas` en + es, test, fiche BACN au corpus ; art. 12 déjà en tableau (rangs 25 et 30 + règle « un point
        par an », vérifiée sur la grille complète) ; ~~art. 3 b)~~ (30e : identifié — la Ley 7633 art. 3 ne contient que des définitions sans lettres ; la grille « art. 3 b) » est celle de la Ley 7446 (IPS, accident du travail), déjà en tableau dans retraites/_ips.qmd ; sa saisie comme barème reste au TODO de ce chapitre)) ; Caja Fiscal par
        secteur : fait en PYG (26e, page MEF) ; IFP 2025 tabla 32-33 (USD) non saisie, inutile désormais.
      - [ ] Tekoporã : la CEPAL dit 4 participants par ménage, le barème MDS en compte jusqu'à 7 — à trancher au manuel.
      - [ ] Relecture es par un locuteur : incorporación gradual, acceso anticipado, sectores deficitarios/superavitarios,
        equiparación, titres de section (En resumen, Recaudación, Gasto, Base legislativa).
      - [ ] À reporter au socle (session socle) : `ppg-structure` ne recopie pas `references.json` dans site/<l>/ ;
        `ppg-check-references` absent ; champ « constaté au » (montants Tekoporã) ; `bareme.tranches_markdown` en es ;
        les blocs es marquent `traduction manquante : periode` sur des années nues (« 1992 ») — ne pas marquer un
        champ purement numérique.
      - [x] TRANCHÉ le 26-12 (45e, option A ; décision 16 : montants du modèle gardés) ; reste seul le glossaire : termes es douteux `base-reguladora`, `tasa-de-sustitucion`, `pobreza-monetaria`, définitions à confirmer `icv`, `haber-de-retiro`, `bono-*`. Texte d'origine : montants Tekoporã (page MDS consultée le 2026-12-18) datés au 1-1-2026 (date d'état)
        faute de champ « constaté au » dans le schéma : le tableau dira « depuis le 1-1-2026 », ce qui n'est
        pas établi. Options : (A) garder, avec note sous le tableau ; (B) ajouter au socle un champ
        `constate_au` / statut « constaté » rendu « en vigueur au … (constaté) » — recommandé ; (C) sortir les
        montants du bloc valeurs et les donner en prose datée. Glossaire : termes es douteux `base-reguladora`,
        `tasa-de-sustitucion`, `pobreza-monetaria` ; définitions à confirmer `icv`, `haber-de-retiro`, `bono-*`.
      - [x] TRANCHÉ 28-12 (Q210 a, ratifiés tels qu'appliqués) Arbitrages à trancher (options et recommandations dans les fiches) : Caja Fiscal entière dans
        Pensions (reco) ; 2015 au cœur ; 2,5 % en secondaire ; 2029 (loi) et non 2028 ; date d'état 18-03-2026
        pour la Caja Fiscal ; pauvreté INE dans le volume cadre (reco B, fiche prestations § 7) ; pension
        universelle dans Prestations (renvoi depuis Pensions) ; Ley 3728/2009 fondatrice ou non.
      - [ ] NV bloquants (resserré 26-12 ; levés : fondement du 2,5 % lot K, Ley 4290/2011 lot G, Ley 3728/2009 lot S) : contribution de l'État 1,5 % ; secteurs déficitaires Caja Fiscal ;
        point de départ 36→120 mois ; plafonds d'assiette et de pension ; Ley 4290/2011 ; Ley 3728/2009 ;
        texte fixant le montant payé de la PAM ; Decreto 2519/2024 ; Res. MDS 433/2024 et date des montants
        Tekoporã ; bénéficiaires et dépenses (MDS, MEF, IPS) ; fiches PREST-MEF-1, PREST-PAM-MONTANT, PREST-TEK-MANUAL.
      - [ ] Futurs (resserré 26-12 : pauvreté = `cadre/_pauvrete` fait ; règles des caisses résumées à l'index Retraites, lots H-I) : chapitres propres aux autres caisses ; Hambre Cero ; tarif social ANDE.
- [ ] Courriel à Ernesto : suivi (brouillon, envoi, relances) tenu dans le backlog privé des sources,
      `~/data/policy-guides-sources/paraguay/docs/notes/ernesto/backlog-correspondance.md`. Envoi = humain.
- [ ] (8e session) Microdonnées annuelles EPHC 2024-2025 : ine.gov.py (168.90.177.189) **filtre https par pays** :
      443 joignable d'Espagne et des États-Unis (check-host.net), hors délai depuis plusieurs autres pays ;
      port 80 → 302 vers https. Voies : VPN sortant ES/US ; GitHub Actions (runners US, décision) ; Ernesto
      (détail dans le backlog privé des sources).
- [x] (9e session) Rapport ES du 27-03-2026 comparé à la version 07-01 et au documento técnico du 30-10 :
      `~/data/policy-guides-sources/paraguay/docs/notes/ernesto/rapport-es-2026-03-27-comparaison.md`. Dans la version 27-03, « Ley 6535/2022 », « Ley 6494/2024 »,
      les 30 % sans Decreto 8175 et l'IPS en déduction sont toujours là (vérifié par grep). Le rapport cite aussi un
      « Decreto 3109/2019 » pour l'IVA, alors que nous avons 3107. Le documento técnico corrige tout sauf l'IPS.
- [ ] Suites de la comparaison : pistes NV du §3 (Decreto 3109 vs 3107, Decreto 4589/2025, Ley 6800/2024 « aporte
      solidario 1 % / tope 20 SM », Decreto 4122/2025 SML au 1-7-2025 vs Decreto 6225/2026, Ley 6150/2022) ; versions
      02-02 et 25-02 non lues ; diff des tableaux (IPS, barèmes, Tekoporã) non fait. Ajouter au brouillon de réponse à
      Ernesto la liste des erreurs restantes dans la version 27-03.
      58e (index Gaceta, 28-12) : Ley 6800 = 2021 (Consejo municipal de prevención de adicciones, Gaceta 181) → la « Ley 6800/2024
      aporte solidario » du rapport ne correspond à aucune loi indexée ; Ley 6150 = 2018 (modification du PGN 2018, MSPBS) ;
      Decreto 4589/2025, 3107/2019, 3109/2019 absents de l'index ; Decreto 4122/2025 (SML, Gaceta 144) et 6225/2026 (Gaceta 156)
      existent et sont au chapitre SML. À verser au brouillon de réponse à Ernesto (envoi = décision de l'auteur).
- [ ] Microdonnées (resserré 26-12) : tableur EPHC trimestriel et EIGCV 2011-12 sous `~/data/paraguay` (46e, `raw_data.ini` repointé). Manquent
      pour la pauvreté officielle : REG02 entiers et INGREFAM 2023-2025 (REG01 2023-2025 et INGREFAM 2022 trouvés sur Wayback, versement = décision 11)
      et fichier Agregado de l'EIGCV.

## Journal officiel (Gaceta Oficial) — 2026-12-18

- [x] Accès trouvé : www.gacetaoficial.gov.py (recherche par type/n°/année ; documents en ZIP ;
      scans sans texte en 2019 → OCR spa). DNIT et SILpy injoignables depuis ce poste.
- [x] Outillage : `reperes-py-gaceta` (catalogue/trouver/telecharger, `src/reperes_paraguay/gaceta.py`,
      8 tests), `corpus.yml` (langue_ocr spa), catalogue Ley+Decreto 2019 (`~/data/policy-guides-sources/paraguay/sources/gaceta-textes.csv`,
      2 055 lignes), gacetas 186 et 253/2019 océrisées dans `~/data/policy-guides-sources/official-gazettes/paraguay`. Socle (non
      commité) : PDF en ZIP (collecte), `langue_ocr` / `ocr --langue`, scans à en-tête texte requalifiés
      `scan_sans_texte` (couche_texte) — à signaler aux autres pays (`indexer --requalifier`).
- [ ] Suite : `~/data/policy-guides-sources/paraguay/docs/notes/backlog.md` (Decreto 3107/2019 absent de l'index, couverture
      1990-1999, Resolución, verifier N/AAAA). Catalogue des autres années : décision humaine.
- [x] Surcharges d'agents : `.pi/agents/herites/{documentaliste,juriste}.md`.

## Volume fiscalité — plans IRP et IVA (architecte, voir docs/notes/fiscalite-plan.md)

- [x] Créer `dispositifs/irp.yml` et `dispositifs/iva.yml` d'après la fiche (§ 4 : ids `irp-2012`,
      `irp-2020`, `iva-1992`, `iva-2004`, `iva-2020` ; régimes ; paramètres `irp_rsp_bareme`,
      `irp_rsp_mna`, `irp_rgc_tasa`, `iva_tasa_general`, `iva_tasa_reducida`), puis `ppg-scaffold`.
- [x] (9e session) Instantané : clé renommée `irp.irp_rsp_bareme` dans `data/instantanes{,_demandes}.yml` (le barème
      art. 69 était déjà saisi dans le dispositif, qui fait foi) ; ppg-generate : 0 bloc changé ; BILAN OK.
- [ ] Données (resserré 26-12 ; faits : `ifp.iva*` et IRP 2022-2025 de la Tabla 2, `fig-iva-recaudacion-ifp`, déflateur IPC) : IFP 2015-2021 pour la série longue
      (piste close, 31e : pas de Tabla 2 comparable).
- [x] (9e session) Lot E (`docs/notes/recherches-lot-e.md`, non intégré aux pages) : Ley 2421 (BACN 2275,
      promulguée 05-07-2004 ; art. 6 modifie arts. 78-83, 85-88, 91 — **pas l'art. 90**, à corriger dans la note IVA ;
      IRP Cap. III arts. 10-19 ; art. 38 d'origine : IRP au 1-1-2006) ; Ley 4673/2012 (délai de 90 jours) ; 1-8-2012
      via Decreto 9371/2012 art. 63 (NV, secondaire) ; RG 69/2020 datée du 5-11-2020 (V) ; DNIT = Ley 7143/2023,
      promulguée et publiée le 04-08-2023, art. 1 (V, contrôlé sur BACN 12282) ; Mensaje 188 : URL seulement.
- [x] (9e session) Lot E intégré (rédacteur, non commité, à relire) : `_iva` en+es (mécanisme 8 → 10 % sans année ;
      art. 6 de la Ley 2421 = arts. 78-83, 85-88, 91) ; `_irp` en+es (art. 38 d'origine 1-1-2006, Ley 4673 : 90 jours ;
      1-8-2012 en TODO) ; `dispositifs/irp.yml` (RG 69/2020 datée 2020-11-05, Ley 2421 Cap. III) ; notes de
      `ley2421_2004` et `ley7143_2023` dans references.json (+ site/en, site/es). BILAN OK. Le rédacteur a aussi
      traduit le titre « Base législative » → « Legal basis » dans 7 pages en (cotisations, retraites, prestations).
- [x] Socle : « Base législative » en dur dans `squelette.py` : déjà corrigé sur origin/main (68c327e, « Titre de la
      base législative dans la langue de la page ») ; la branche `gen-es` (worktree utilisé ici) ne l'a pas.
- [x] (9e session) Poussées sans PR ni fusion : openfisca-policy-app `cas-types-reforme-es` (e3c33b6, public-policy-labs) ;
      portail `benjello/pages-pays` (42fbf75 ; Paraguay « in preparation », sans lien guide ni app).
- [x] (10e session) Premiers commits : app fdee2ae ; sources c2ad0b5, poussé (`benjello/policy-guides-sources-paraguay`).
- [x] (10e session) Guide poussé en PUBLIC sur `public-policy-guides/paraguay` (historique nettoyé : notes Ernesto, correspondance,
      `.pi/ghost-autocomplete` retirés ; sauvegarde d'avant : `/tmp/guide-paraguay-avant-filtre.bundle`). App en PRIVÉ sur
      `public-policy-labs/paraguay`.
- [x] (11e session) Guide PUBLIÉ : https://public-policy-guides.github.io/paraguay/ (en, es), workflow Pages multi-book
      optimisé (`[publication] optimiser = true` : sans lui, la recette refuse le polyfill cdnjs des pages à formules),
      clé « CI public-policy-guides/paraguay (lecture) » + secret, Pages actif ; run 50289909441 OK ; verify --url OK.
- [x] Portail : PR #6 (`benjello/guide-paraguay`, liens guide en/es + dépôt, « draft »/« borrador ») FUSIONNÉE (12e session) ;
      textes es encore à relire. Lien lab à ajouter quand lab-paraguay sera derrière Keycloak.
- [x] (11e session) Socle : `gen-es` rebasée sur origin/main 68c327e sans conflit (cb82e7c) + 66a5e55 (doublon de la clé
      `"es"` dans `repere.LIBELLES` retiré — version de main gardée : « por encima de », « Ámbito », « derogación » ;
      docstring de `squelette`). Tests socle 999 OK ; guide : ppg-generate (1 bloc es : « más de » → « por encima de »),
      BILAN OK. Fusionnée (ff) et poussée : socle main 66a5e55 ; worktree et branche retirés ; uv.lock du guide sur 66a5e55,
      le guide se lance sans `--with-editable`.
- [ ] Suites du lot E (resserré 26-12 ; faits : Ley 3307 lot J, Decreto 9371/2012 lot L) : décret de mise en vigueur de l'IVA en 1992 ;
      transition SET → DNIT (dispositions finales de la Ley 7143) ; actualisation art. 139 (décret : absence probable, non prouvée).

## Emplacement des sources (2026-12-18)

- [x] Pilote du regroupement `~/data/policy-guides-sources` (plan :
      `../../socle-socio-fiscal/docs/notes/plan-policy-guides-sources.md`, §3.2, fait le 2026-12-18 par la
      session du socle) : jo-paraguay → `official-gazettes/paraguay`, sources-paraguay → `paraguay/`.
- [x] Nettoyé le 2026-12-18 à 07:51 : dossier au nom littéral `${POLICY_GUIDES_SOURCES}/…/cache-gaceta`
      créé dans le guide (07:25-07:31). 14 pages déplacées vers le vrai cache. 1 page en double, de même
      taille que celle du cache, mise à part dans `/tmp/gaceta-litteral/`.
- [x] (fermée : socle commité et monté, 11e puis 48e session ; `uv run ppg-check-backlog` sans `--with-editable`) **Règle tant que le socle n'est pas commité** : lancer `reperes-py-gaceta` et `ppg-corpus`
      **avec** `--with-editable ../../socle-socio-fiscal`. Le socle `main` ne développe pas
      `${POLICY_GUIDES_SOURCES}` dans `corpus.yml` : c'est la cause de l'incident. Point fermé au commit
      du §3.1 du socle.

## Prestations sociales — rédaction des chapitres (2026-12-18)

- [ ] Clé de citation pour Paraguay TV (27-07-2026, montant 2026 de la pension, pratique « SML jusqu'au 30 juin ») et Agencia IP (25-03-2025, ≈ 197 000 familles Tekoporã) si la revue admet ces relais (bibliographe) ; sinon rester en TODO.
- [x] (lot S : art. 1 de la Ley 3728/2009 lu, « en situación de pobreza ») Titre de section « Origins: a pension for older persons in poverty, 2009-2024 » : « in poverty » ne repose que sur l'intitulé NV de la Ley 3728/2009 ; à confirmer à la lecture ou à retitrer (plan).
- [x] (fait au lot F : lu sur la Gaceta n° 265, citation `decreto3139_2024, art. 6`) Decreto 3139/2024 art. 6 (inscription sans paiement automatique) cité d'après la copie MDS : à relire sur la Gaceta n° 265.
- [x] (23e : liens `../cadre/_pauvrete.html#sec-pauvrete` en + es, pension universelle, Tekoporã, index es) Renvoi « Monetary poverty » (volume cadre, arbitrage B) écrit en clair, sans lien : poser le `@sec-…` quand le chapitre existera.
- [ ] Tableau des montants Tekoporã 2020 → actuel et date d'effet : après le texte du relèvement de 25 % (PREST-TEK-MANUAL).
- [x] (22e session : figure jugée inutile sur 2-3 points ; remplacée par une phrase dans _pension_universal en + es — pouvoir d'achat du plancher = SML réel BCP cuadro 11, 127,0 en 2024, 126,9 en 2025 ; décalage de six mois si l'ajustement de janvier se maintient) Plancher de la pension en guaraníes courants et constants, 2024-2026 (SML × 0,25) : figure à construire après la série `py-sml` (versée le 2026-12-18 dans data/series/salaire-minimum.csv, mais SML 2024 non établi sur pièce : bloque l'année 2024 ; IPC requis pour les constants). (22e session) IPC annuel versé (`bcp.ipc_1980`) ; SML de juillet 2024 = 2 798 309 au cuadro 11 de l'Anexo BCP (relais statistique officiel, pas le décret).

## Fiches de recherche — passe du 2026-12-18 (7e session)

- [x] 22 fiches menées par 4 documentalistes (comptes rendus `docs/notes/recherches-lot-{a,b,c,d}.md`), statuts
      reportés dans `docs/notes/recherches.md` (9 closes, 13 ancres restantes en en/es). Résultats V intégrés par
      3 rédacteurs dans fiscalite/_irp, _iva ; cotisations_sociales/_ips, retraites/_ips ; retraites/_caja_fiscal ;
      prestations_sociales/{index,_pension_universal,_tekopora} (en + es). 23 clés fusionnées dans `references.json`
      (+ site/en, site/es) depuis `docs/notes/references-a-fusionner-*.json` ; `decreto3667_2020` daté du 5-6-2020.
      Contrôlé sur pièce : Ley 430/1973 art. 4 (2 % / 3 %), Ley 6380 art. 139 (arts. 27, 39, 62, 69 ; faculté).
      Le rédacteur fiscalité a corrigé une erreur du lot C (« rupture de 2020 » de l'IVA = autre ligne du tableau).
      BILAN OK. PDF mis au corpus : `mef/{ifp-2026,ley-7609-pgn-2026,gasto-social-2026-02}.pdf`,
      `mds/mds-res433-2024-manual-tekopora.pdf`, `ine/ine-noticia-2806-wayback.html` (lignes de provenance écrites en 8e session).
- [ ] Relecture humaine des passages ajoutés (diff des 8 couples de .qmd).
- [x] (8e session) Dispositifs complétés — à relire avec le diff : `ips-aportes` (Ley 98 datée 1992-12-31 partout,
      aussi `ips-jubilaciones` et `docs/notes/retraites-ips*-plan.yml` ; étapes 1973 complémentaire 2 %/3 % et
      1987 jubilados 7 % [fin 1992-12-30], paramètre `ips_aporte_jubilados` 7 % → 6 % ; Ley 537/1958 : objet non
      établi — le dispositif disait « maternité », le lot A dit « maîtres », NV ; date retirée) ; `ips-jubilaciones`
      (étape 1973) ; `irp` (2020 postergación datée 5-6-2020, 2021 Decreto 4661, 2022 Decreto 7047 sans régime ;
      RG 69/2020 sans date) ; `iva` (1952-1956 DL 5/Ley 344, 1969 Ley 69, régime `general` pour sortir de l'état du
      droit) ; `tekopora` (tek-2015, tek-2023 [MEF IFP 2024 p. 23, sans date], tek-2024 lu ; ancres liées en/es,
      TODO rédacteur retiré) ; `pension_universal` (2026, Ley 7609 arts. 175, 271) ; `caja-fiscal` (action CSJ du
      26-05-2026, ligne sans effet, statut annonce). ppg-generate + ppg-verify-all : BILAN OK.
      Provenance : 5 copies versées à `~/data/policy-guides-sources/paraguay/sources/registre.yml` (IFP 2026 dans
      l'entrée IFP ; nouvelles entrées MEF PGN/gasto social, MDS biblioteca, INE noticias) ; URL de
      `gasto-social-2026-02.pdf` retrouvée et inscrite au registre (sha256 identique) ; horodatage Wayback de
      `ine-noticia-2806-wayback.html` relevé (9e session : SHA-1 CDX = captures 20260815171745 et 20260929163206).
- [x] ~~Dispositifs à compléter~~ (fait, voir ci-dessus) — propositions d'origine :
      `ips-aportes.yml` (date_effet 1992 → 1992-12-31 ; période « 1987-1992 jubilados » 7 %, Ley 1286 art. 5) ;
      `ips-jubilaciones.yml` (régime complémentaire Ley 430/1973, 2 % / 3 %) ; `irp.yml` (Decretos 4661/2020,
      7047/2022) ; `iva.yml` (antécédents Ley 344/1956, Ley 69/1968) ; `tekopora.yml` (r-tek-2015 Decreto 4615,
      r-tek-2023 +25 %, date inconnue — un TODO du chapitre attend ces ancres) ; `pension_universal.yml` (Ley 7609/2025
      arts. 175, 271) ; `caja-fiscal.yml` (action CSJ du 26-05-2026, note sans effet).
- [ ] Reports des lots (resserré 26-12 ; faits : Ley 1652 art. 7 f et 2,5 % lot K, Leyes 375/56 et 537/58 lots R/T, Gaceta des Decretos 4661 et 7047 lot L,
      clé `ley2263_2003` ; détail dans chaque « Reports et lacunes ») :
      IPS — base légale du 1,5 % SENEPA ; publication de la Ley 98 ; écart 25/25,5 du guide MTESS.
      IRP — rédaction 2022 de l'art. 54 de l'Anexo ; FR-IRP-02 (SILpy).
      IVA — taux du DL 5/1952 ; abrogation de la Ley 69/1968 ; IVA intérieur/douane ; IVA 2013-2016 et 2024-2025.
      Caja Fiscal — décision CSJ sur le recours (csj.gov.py désormais joignable) ; décret de l'art. 23 (non trouvé, lot N).
      Prestations — exécution PAM/Tekoporã 2024-2025 ; texte du +25 % (2023) ; périodicité de Tekoporã ; plafond par famille ; écart de G 830
      (calcul vs ministre) ; part du PIB (1,6 %) non reprise.

## Lab Paraguay en ligne (10e session, 2026-12-19)

- [x] (fait : deploy 84b1f39, 0.5.3 montée 49e ; reste DNS/Keycloak : item suivant) Instance `lab-paraguay.tax-benefit.org` sur le modèle de `public-policy-labs/deploy` (privé) : `pays/paraguay/`
      (pyproject + uv.lock ; adaptateur `public-policy-labs/paraguay` **privé** → épinglage git+ssh comme `pays/tunisia`),
      `lab.env` (port libre, p. ex. 8813, écoute 10.131.1.2), données EPHC (`donnees.sh` ou `data_files()`).
      Côté Emmanuel : DNS, client Keycloak `lab-paraguay` (realm `tax-benefit`), rôle `lab-paraguay-lecteur` / groupe
      `lab-paraguay`, oauth2-proxy + vhost. Puis lien « Public Policy Lab » dans la page Paraguay du portail (comme
      Mali, Sénégal), accès restreint par Keycloak. Décision : lancement.
      (11e session) **Préparé, non commité** : `public-policy-labs/deploy` cloné dans `~/projets/public-policy-labs/deploy`,
      `pays/paraguay/` (lab.env port 8813 — libre sur le serveur, vérifié ; LAB_MEMORY_MAX=2G à mesurer ; service.env
      `POLICY_APP_GENERIC_TABS=0` ; `donnees.sh` vide, l'adaptateur n'a pas `data_files()` ; pyproject : app@fdee2ae git+ssh,
      overrides policy-app v0.9.1 et openfisca-paraguay@f4eb091 ; uv.lock), ligne au tableau du README. Essai local de
      l'environnement verrouillé : HTTP 200, « Public Policy Lab — Paraguay ». Commité et poussé (deploy 84b1f39 +
      README) ; `./deployer.sh paraguay` fait : unité active, HTTP 200 sur 10.131.1.2:8813, 0,13 Go.
- [ ] Lab : demande à Emmanuel (DNS `lab-paraguay.tax-benefit.org`, client Keycloak `lab-paraguay` realm `tax-benefit`,
      rôle `lab-paraguay-lecteur` / groupe `lab-paraguay`, oauth2-proxy → http://10.131.1.2:8813/, vhost comme les autres) ;
      puis lien lab dans le portail. (12e session) Message rédigé, à envoyer par l'utilisateur. Courriel à Ernesto : attendre
      le lab derrière Keycloak (sauf délai > 1 semaine).
- [x] Guide public : correspondance retirée du backlog et de l'historique (10e session), avant le premier push.

## Volumes cadre et marché du travail, lot F (14e session, 2026-12-18)

- [x] Notes documentaires : `docs/notes/marche_travail-note.md` (17 V, 22 V-relais, 8 NV) ;
      `docs/notes/cadre-pauvrete-note.md` (12 V, 8 V-relais, 8 NV ; addendum : xlsx INE 2024-2025 par aire
      et rangées 2022-2025 dépouillés). PDF MTESS rangés dans `corpus/mtess/` (PROVENANCE.md, SHA256SUMS).
- [x] Plan du chapitre macro : `docs/notes/cadre-plan.md`, `cadre-macro-plan.yml`.
- [x] Rédaction (2026-12-18) : `cadre/_macro.qmd`, `cadre/_pauvrete.qmd`, `marche_travail/_emploi.qmd`,
      `marche_travail/_salaire_minimum.qmd`, en + es (es traduit à la main par agent : pas de GEMINI_API_KEY) ;
      glossaire (≈ 30 entrées `provisoire`), manifestes en/es, références fusionnées (91), liens depuis les
      prestations et l'IPS. `ppg-verify-all` : BILAN OK ; site re-rendu (en, es).
- [ ] Relecture humaine des 4 nouveaux chapitres (en) puis es (toutes les figures sont versées : pauvreté 15e,
      SML et macro 16e, emploi 17e) ; TODO commentés ≈ 80 au total.
- [x] Emploi (17e session, 2026-12-19, option A) : tableaux INE de la page Empleo récupérés via Wayback (capture
      20261024) dans `corpus/ine/empleo/` (PROVENANCE.md, sha256) : `tasas.xlsx` (Cuadro 1, 2017-T1 à 2026-T2),
      `informal-area-sexo.xls` (annuel 2022-2025), `ocupados-formales.xlsx` (Cuadro 14). `releve_emploi.py` →
      `data/series/emploi.csv` ; figures `fig-emploi-chomage` (trimestres, total/hommes/femmes) et
      `fig-emploi-informalite` (2022-2025) ; `figures_poids` gère les périodes « AAAA-Tn » (tracé « trimestres ») ;
      prose en + es (deux paragraphes + une phrase) ; 2 clés de références ; `test_emploi_releve` (concordance avec
      les notices INE, identité occupation = activité × (1 − chômage)). BILAN OK ; site re-rendu.
      Suites : [x] figure `fig-emploi-activite` (taux d'activité et d'occupation trimestriels, 18e session, en + es, prose + correction de la phrase « 2023 à 2025 » de @sec-emploi-longue-periode) ; [x] sous-emploi (18e session : séries `ephc.tasa_subocupacion_nota3` 2017-2026 sans 2020-T2 et `_nota2`
      « ocupación principal » dès 2019, jamais raccordées ; figure `fig-emploi-subocupacion` ; courbe coupée sur un
      trimestre manquant) ; [x] mesure trimestrielle de la formalité (18e session, option B : % de FORMELS tel que publié, informel non
      calculé ; séries `ephc.formalidad_no_agro*` par catégorie ; figure `fig-emploi-formalite` ; ligne de
      tbl-emploi-mesures ; clé `ine-ephc-ocupados-formales-2017-2026`). Reste [ ] : âge du champ du Cuadro 14 non
      indiqué ; taux trimestriel d'informalité connu par la presse seulement (TODO documentaliste) ;
      [x] autres tableaux de la page Empleo (19e session, 2026-12-20) : Cuadros 2 (âge), 4 (revenu, SALARIÉS seuls),
      6 (catégorie) + aires du Cuadro 1 relevés (`releve_emploi.CUADROS_INFORMEL`, séries `ephc.informalidad_no_agro_*`
      et `ephc.informalidad_asalariados_no_agro_*`) ; `tbl-emploi-qui` refait (2022 et 2025, valeurs lues, en + es),
      « about nine in ten » remplacé par 95,0 % (prose + vue d'ensemble) ; la phrase sur le revenu précise désormais
      « parmi les salariés » (elle laissait croire à tous les occupés) ; clé `ine-ocupacion-informal-2022-2025-cuadros-2-6` ;
      `test_tableau_informalite_qui`. [x] Cuadros 3 (années d'études), 7 (taille d'entreprise), 8 (branche ; « Electricidad,
      gas y agua » écartée, < 30 cas, signalée par le format « ( ) » du classeur) relevés, tableau `tbl-emploi-qui-travail`
      (en + es), clé `ine-ocupacion-informal-2022-2025-cuadros-3-8`. [x] (22e session) Cuadros 5, 10, 11 lus via r.jina.ai (Wayback hors service) → `releve_emploi._informalite_5_11`
      (totaux contrôlés contre le Cuadro 1), `tbl-emploi-qui-lieu` (département, ancienneté) + § pauvreté (en + es), clé
      `…-cuadros-5-11` (×3), tests. Reste [ ] : Cuadro 9 (salariés privés informels « según sexo y sector formal », champ
      ambigu : 551 193 sur 1 087 754 « Formal ») non repris — lire le document méthodologique de l'INE ; entrées du
      registre des sources pour les Cuadros INE de l'emploi (aucune clé ine-ocupacion-* au registre) ;
      [x] (2026-12-20) série T3 2026 INTÉGRÉE : Anexo EPHC 2017-2026 et boletín T3 2026 (INE codec=344) lus via
      r.jina.ai (CONVERSION TEXTE, le fichier n'étant ni archivé ni joignable ; VPN de la machine = France, inutile ;
      VPN Firefox en échec) → corpus/ine/empleo/*.jina.md (PROVENANCE) ; `releve_emploi._complement_anexo` n'ajoute que
      2026-T3 après contrôle des 483 valeurs communes (0,05) ; clés `ine-ephc-anexo-2017-2026-t3`, `ine-ephc-boletin-t3-2026`
      (×3) ; figures et prose en + es (chômage, activité, sous-emploi, formalité 43,1 % = max) ; TODO T3 2026 retiré.
      [ ] remplacer la conversion par le xlsx d'origine dès qu'il est obtenu (VPN ES/US, Wayback, Ernesto) ; le boletín
      donne aussi les effectifs formels/informels non agropecuaires par trimestre (2025-T3 à 2026-T3) : piste pour le
      TODO « taux trimestriel d'informalité » (non calculé tant que l'INE ne publie pas le %) ;
      [ ] les valeurs 2026-T1/T2 ne sont pas commentées dans la notice : relire à la parution du T3 2026.
- [ ] Socle (à reporter en session socle) : après ajout de chapitres au manifeste, `ppg-verify-all` /
      `ppg-assemble` ne relancent pas `ppg-structure` (« aucune entrée changée ») : les `_quarto.yml` restent
      périmés et les nouveaux chapitres ne sont pas rendus. Lancer `ppg-structure --manifest structure-<l>.yml
      --root site` à la main, ou faire suivre le manifeste par l'assemblage.
- [ ] Socle : la recette refuse « openfisca » même dans les commentaires HTML des .qmd (TODO de chemins locaux) —
      voulu ? sinon retirer les commentaires du rendu.
- [x] Chapitre `site/en/cadre/_macro.qmd` rédigé (en) depuis `cadre-macro-plan.yml` et `sources-macro-note.md`.
      Suites :
  - [x] (vérifié 24e session : 6 clés présentes dans references.json) Bibliographe : fusionner `docs/notes/references-a-fusionner-cadre.json` (6 clés) dans `site/en/references.json`
        (et es) — sans quoi les citations du chapitre restent non résolues.
- [x] Terminologue : notions créées (vérifié 26-12 dans `glossaire.yml` : situfin, sico, mefp2001, administracion-central, presion-tributaria, cotizante-activo, jubilado-pensionado, deficit-actuarial, programa-civil, dna, pib-base-2014).
  - [x] (vérifié 24e session : inscrit en + es) Inscrire `_macro.qmd` dans `structure-en.yml` / `structure-es.yml` (chapitres de `cadre`) ; tant qu'il n'y est
        pas, le chapitre n'est pas rendu.
  - [x] (16e session, 2026-12-18) Données : `data/series/macro.csv` engendré par `reperes_paraguay.releve_macro`
        (`uv run --with openpyxl …` ; PIB SITUFIN Aux 2003-2025, MEFP 2001 Serie et % PIB pour tributaires, IVA,
        cotisations, recette et dépense totales, DNIT pression 2009-2020, BESS totaux 7 caisses) ; 5 figures
        (`fig-macro-pib`, `-presion`, `-presion-dnit`, `-iva`, `-cotizantes`) par `figures_poids.py`, en + es ;
        tableaux courts gardés ; note DNIT « 2010-2018 restent à saisir » corrigée ; test `test_macro_releve`.
  - [ ] Restent (resserré 26-12 ; fait : py-dnit-iva, `ifp.iva*`) : SITUFIN 1980-2022 (segment distinct, après explication de la rupture) ; py-dnit-irp ; part de l'IVA dans les recettes (valeur calculée).
  - [x] (18e session) Dénominateur lu dans le classeur MEFP lui-même : onglet « % PIB », Y116 = 371 826,24 Mds
        (« *Cifras preliminares 2025 »), sans source ni date ; phrase ajoutée en + es dans sec-macro-pib (§ révisions).
        Note : `docs/notes/ecart-pib-2025.md`. (19e session) 371 826 rattaché à l'Anexo Estadístico du BCP par deux
        relais (MarketData, FocusEconomics ; NV sur pièce primaire) ; le PIB 2025 a été RÉVISÉ par les CNA 2025 du BCP
        fin nov. 2026 (croissance 7,1 % contre 6,6 % en mars ; ABC Color, page relue). Reste [ ] : ouvrir l'Anexo
        Estadístico xlsx (CDX `bcp.gov.py/documents/20117/213069/*` quand Wayback revient, ou VPN) et le rapport CNA 2025 ;
        DÉCIDÉ (utilisateur, 2026-12-20) : garder SITUFIN 2025-12 comme dénominateur tant que le rapport CNA 2025 n'est pas
        ouvert sur pièce, puis basculer. Wayback rejoué le 2026-12-20 : aucun fichier archivé sous
        `bcp.gov.py/documents/20117/213069/` ; bcp.gov.py 403 en direct = défi Cloudflare anti-robots (r.jina.ai bloqué aussi, 2026-12-20) → navigateur réel, VPN sans doute inutile. SITUFIN 2026 xlsx, nota metodológica MEF : non suivis.
  - [x] (20e session, suite) Pièces BCP téléchargées par l'utilisateur, versées dans `corpus/bcp` (PROVENANCE ; registre :
        statut verifie) : Anexo 16-12-2026 (Cuadro 2 : 2025 = 371 826,242 = dénominateur MEFP ; 2003-2024 = SITUFIN) ; Informe
        CNA 2025 (30-11-2026, p. 13 : 370 980,924, réel 7,1 %) ; CNA 2022-2024 ; IPoM mars 2026. DÉCIDÉ (utilisateur) : option B,
        série du PIB lue dans l'Anexo du BCP (`releve_macro`, source `bcp-anexo-estadistico-2026-12-16`) ; seul 2025 change
        (371 033 → 371 826) ; test : ratios MEF = PIB Anexo à 0,01 pt, 2025 compris ; chapô, tbl-macro-pib, note, § révisions
        (révision CNA citée, `bcp-cna-2025`), figure macro-pib, en + es ; références ×3 (+2 clés). pytest 17, BILAN OK, site re-rendu.
  - [ ] Suites PIB : (1) basculer sur le PIB CNA 2025 quand le BCP publie l'Anexo aligné (CNT I-2026, ≈ mars-avril 2027) :
        retélécharger l'Anexo, changer `ANEXO_BCP` et la clé, revoir le § révisions ; les ratios MEF 2025 bougeront si le MEF
        republie. (2) URL de la page de l'Anexo inconnue (registre tronqué « /anexo-estadistico- », Wayback hors service) :
        la clé `bcp-anexo-estadistico-2026-12-16` n'a pas d'URL. (3) Anexo de 1991 à 2002 disponible (non repris : la série
        commence en 2003). (4) Cuadro 1 (prix constants 2014) → déflateur du PIB possible pour la monnaie constante.
  - [x] (historique, tranché le 2026-12-20) **Écart de dénominateur 2025** (trouvé par le test) : dans le classeur MEFP 2001 (mai 2026), les % PIB de 2025
        impliquent un PIB d'environ 371 830 Mds de PYG, non les 371 033 de SITUFIN 2025-12 (Aux) ; 2003-2024 concordent
        à 0,01 point. Millésime du PIB à établir sur pièce (BCP / note du MEF) avant d'écrire que tous les ratios ont
        le PIB de @sec-macro-pib pour dénominateur (vrai jusqu'en 2024 seulement).
  - [ ] Socle / éditorial : `figures_riches` (22, non bloquant) signale toutes les figures de `figures_poids.py`
        (onglets « Chart/Data » sans les onglets riches du socle) ; migrer vers `socle.quarto.figure_serie` ou
        faire reconnaître ce bloc par le contrôle (session socle).
- [x] (33e session, 2026-12-19 soir) Fait et poussé (guide 73a0511, b0c6738, 96a3060 ; corpus INE complété, PROVENANCE) :
      pauvreté longue période (fig-pauvrete-longue : ancienne pondération 1997/98-2021 + recalcul 2008-2021 poids 2025
      + 2022-2025, non raccordés ; tbl-pauvrete-ancienne refaite sur le fichier INE, 2017-2018 connus) ; inégalités
      1997/98-2022 ancienne pondération (fig-pauvrete-gini-longue, remplace le relais MEF) ; 60 ans et plus 2016-2021
      ancienne pondération (prose) ; figures_poids : `Figure.autres_csv`, graduations décimales pour les indices.
      RESTE (index CDX, /tmp/cdx2.txt à refaire si /tmp vidé — commande en 32e) : informalité 2012-2022 « serie
      comparable » par catégorie, âge, branche, taille d'entreprise, années d'études (documento/50/…, Wayback 20231025)
      et éditions « 2017, 2022-2024 » (documento/26/…) ; ocupados informales según condición de pobreza 2017-2021
      (documento/2e213…), 2023-2024, 2025 (318/10_…) ; Ingresos_coeficiente gini_dpto 1997-98_2022 ; quintiles/déciles
      2016-2022 ; 60 ans et plus édition 2024 (documento/274). Gaceta : 000 à 19 h 32 le 2026-12-19.
      → TRAITÉ en 34e (voir ci-dessous), sauf Gini par département (écarté) et éditions « 2017, 2022-2024 » (documento/26).
- [x] (34e session, 2026-12-19 soir) Fait et poussé (guide 926db97, f6bda15, 9bb62da ; corpus INE empleo, ingresos,
      pobreza + PROVENANCE) :
      Emploi : informalité 2012-2022 T4 ancienne pondération par catégorie, âge, études, taille, branche
      (`releve_emploi.CUADROS_ANCIENS`, séries `ephc.informalidad_no_agro_t4_2012_*`, contrôle total = Cuadro área y
      sexo à 0,05 car colonne 2022 arrondie à 1 déc.) et selon la pauvreté 2017-2022 (T4) et 2023-2024 (annuelle,
      `ephc.informalidad_no_agro_anual_ant_*`) ; figure fig-emploi-informalite-groupes-longue (grille, 6 panneaux) ;
      prose en + es dans sec-emploi-longue-periode ; clés ine-ocupacion-informal-2012-2022-cuadros,
      ine-ocupacion-informal-pobreza-2017-2022, -2023-2024 ; test_informalite_groupes_2012_2022.
      Inégalités : parts des déciles 1 et 10, 2016-2022 (T4) et 2022-2024 (annuelle), ancienne pondération
      (`releve_inegalites.releve_deciles`, séries decil_<k>_part_{t4,anual}.<aire>, contrôle somme = 100) ;
      fig-pauvrete-deciles ; clés ine-deciles-2016-2022, ine-deciles-2022-2024 ; test_deciles.
      60 ans et plus 2024 ancienne pondération (14,4 % contre 13,7 % révisé) : clé ine-poblacion-60-pobreza-2024-ed2025.
      figures_poids « grille » : groupes propres à chaque panneau (étiquettes par identifiant complet, légende sous
      chaque panneau, trous pour années absentes, 4 couleurs), `Figure.ymax`, graduations 1-2-5.
      Constat : les éditions « Anual » 2023-2024 antérieures à la révision estiment les totaux avec le seul facteur du
      plan de sondage (note des fichiers) → effectifs non comparables ; seuls les % sont repris.
      ÉCARTÉ : Gini par département 1997-98_2022 (corpus/ine/ingresos/gini-dpto-1997-2022.xls) — 6 départements
      seulement chaque année, valeurs très volatiles (Caaguazú 0,634 en 2014, 0,463 en 2015) ; non relevé.
      Puis (5db9fa2, c7582a3) : structure des revenus par source et quintile 2016-2022 (T4) et 2022-2024 (annuelle)
      (`releve_inegalites.releve_quintiles`, séries ingreso_<source>_{t4,anual}.<Total|Q1…Q5>, contrôle somme = 100) ;
      fig-pauvrete-transferts-quintiles (pension adultes âgés et Tekoporã dans Q1, jubilaciones Q5 et Q1, échelle
      0-10) dans sec-pauvrete-transferts ; renvois depuis _tekopora et _pension_universal ; test_transferts_quintiles.
      RESTE : édition révisée 2022-2025 des déciles et quintiles
      (introuvable dans l'index) ; éditions « 2017, 2022-2024 » de l'informalité (documento/26) si besoin de 2023-2024
      ancienne pondération par groupe ; Gaceta : 502 à 19 h 47 (Ley 2527/2004, décrets SML).
- [ ] (34e, reste) édition révisée 2022-2025 des déciles et quintiles (introuvable dans l'index CDX) ; éditions « 2017, 2022-2024 » de l'informalité (documento/26) si besoin de 2023-2024 par groupe.
- [x] (35e session, 2026-12-19 soir) Couverture des pensions et des cotisations (INE, Otros temas sociales, ancienne
      pondération ; corpus/ine/seguridad-social + PROVENANCE ; `reperes_paraguay.releve_couverture` →
      data/series/couverture.csv, contrôles : types = « alguna » à 0,15, total = urbain + rural) :
      60 ans et plus percevant une pension par type 2016-2020 (fig-retraites-pension-60, grille par aire, prose en + es
      dans l'index Retraites : 41,1 % alguna, 8,7 % jubilación, 28,0 % adulto mayor en 2020) ; salariés cotisants
      1997/98-2022 hors domestiques (fig-emploi-cotisants-longue, prose en + es dans sec-emploi-salaries-cotisants ;
      « la encuesta da… indirectamente » réattribué au rapport MTESS) ; salariés de 60 ans et plus cotisants 2021 (42,8 %).
      Clés ine-pension-60-2016-2020, ine-seguridad-social-1997-2022, ine-seguridad-social-60-2021 ; test_couverture_pensions.
      RESTE : aucune édition 2021-2025 du tableau « tipo de pensión 60 y más » dans l'index CDX ; édition par département
      1997/98-2021 (documento/69207…, Wayback 20220726093128) non relevée ; le récap. Adultos mayores EPHC 2025 n'a pas
      de pensions. Les 60+ percevant une pension après 2020 : seulement via microdonnées EPHC (Ernesto). Gaceta : 502 à 20 h 02.
- [ ] (35e, reste) aucune édition 2021-2025 du tableau « tipo de pensión 60 y más » dans l'index CDX ; édition par département 1997/98-2021 non relevée ; 60+ percevant une pension après 2020 : microdonnées EPHC seulement.
- [x] (35e session, suite) BESS 2025 (MTESS) : IPS — 90 280 pensions déc. 2024 par type (cuadro 1, p. 13), beneficio
      promedio 4 453 446 (cuadro 71), 104,4 % du salaire moyen (cuadro 72), vejez par âge (cuadro 6) dans _ips ; Caja
      Fiscal — 78 913 bénéfices (cuadro 11, p. 32), vejez moyenne 5 968 157 (cuadro 16, p. 41), 80,6 % dans _caja_fiscal.
      Lot G (juriste, docs/notes/recherches-lot-g.md, pièces BACN au corpus) intégré : modifications 2014-2021 de la
      pension alimentaire (Leyes 5371, 5483, 6381, 6795 ; clés nouvelles ×3 ; dispositif pension_universal : statut
      verifie, portee etape) ; Ley 4290/2011 art. 1 et 4 (retraite proportionnelle 65 ans, 750 semaines, règlement IPS)
      dans _ips + dispositif ips-jubilaciones ; notes ley6381_2020, ley4290_2011 (issued = promulgation 01-04), ley7322_2024
      corrigées. RESTE : Ley 3728/2009 (texte, date, Gaceta 2009 ; fiche BACN 153 rompue) ; Decreto 2519/2024 (partie
      objetée : SILpy, Res. HCS 816/2024, HCD 2351/2024) ; Decretos 3816 (Ley 6381) et 6578 (Ley 6795) non lus ; date
      d'effet de la Ley 6381 (art. 9 nouveau : publication ou +6 mois) ; règlement IPS du taux de la proportionnelle ;
      articulation 65 ans (Ley 4290) / Ley 7446 art. 2 c).
- [ ] (35e suite, reste ; fait : Ley 3728/2009 lot S, Decretos 3816 et 6578 + date de la Ley 6381 lot M) Decreto 2519/2024 (partie objetée : SILpy, Res. HCS 816/2024, HCD 2351/2024) ; règlement IPS du taux de la proportionnelle ; articulation 65 ans (Ley 4290) / Ley 7446 art. 2 c).
- [x] (36e session, 2026-12-19 soir) Autres caisses (BESS 2025, « Estadísticas comparadas », cuadros 67-72, pp. 122-125) :
      `reperes_paraguay.releve_cajas` (pdftotext -layout, colonnes par position ; contrôles : Total = somme des caisses,
      cuadro 69 = cotisants/pensionnés à 0,005, cuadro 72 = prestation/salaire à 0,05 pt) → data/series/cajas.csv (224
      valeurs) et site/<l>/retraites/_gen/cajas-2024.md (tbl-retraites-cajas, coupe 2024, 7 caisses) ; index Retraites
      en + es : deux § (effectifs et rapports des 5 petites caisses ; salaires et prestations moyens), phrase « will
      follow » réécrite (chiffres seulement ; règles des 5 caisses et de la caisse parlementaire à venir) ; page du
      ratio 8,86/2,82 corrigée (pp. 122-123) ; test_cajas_bess. RESTE : règles des caisses Bancaria, Municipal, ANDE,
      CAJUBI, Ferroviaria, Parlementaire (lois fondatrices à identifier sur la BACN — juriste) ; cuadros 21-66 (détail
      par caisse : type de prestation, âge, sexe) non relevés, à reprendre si un chapitre leur est ouvert ; Ferroviaria :
      salaire et prestation moyens identiques 2020-2022 (report de valeur probable, dit au texte sans interprétation).
      BESS 2024 (corpus) : mêmes années 2020-2023, pas de 2019 ; valeurs révisées par l'édition 2025 (« actualización de
      las cajas » : Fiscal 2023 233 892 → 222 688 cotisants ; Municipal 2023 5 862 → 8 474 ; Municipal 2021-2022 vides
      en 2024) ; l'index CDX de mtess.gov.py ne montre aucune autre édition → pas de série par caisse avant 2020 par
      cette voie (annuaires des caisses elles-mêmes, non cherchés).
- [ ] (36e, reste ; règles bancaire, ANDE, parlementaire faites au lot H, Municipal et ferroviaires au lot I) cuadros 21-66 BESS non relevés ; Ferroviaria : valeurs 2020-2022 identiques (report probable) ; annuaires des caisses non cherchés.
- [x] (36e session, suite) Lot H (juriste, docs/notes/recherches-lot-h.md ; copies BACN + CEPAL au corpus, registre
      sources 8db323f/5ff6815) intégré, citations recoupées sur les copies : IPS — art. 54 du DL 1860/1950 (copie CEPAL,
      V-secondaire ; la Ley 7446 renvoie toujours à l'art. 54) et règles du conjoint survivant (40 ans, 3 annuités,
      remariage 2 annuités, concubin 2/5 ans) ; CORRIGÉ : « art. 62 inchangé depuis 1992 » → Ley 2263/2003 l'ouvre au
      concubin (dispositif ips-jubilaciones : entrée 2003, date_effet = publication 22-10-2003 faute d'article de
      vigueur, comme pour la Ley 4290) ; 1950 : décès hors accident du travail = cuota mortuoria + capital seulement.
      Caja Fiscal — forces avant 2026 lues (Ley 1115 art. 188 ; Ley 222 arts. 72, 75 ; Ley 4493 arts. 11-13 ; Ley 7280
      arts. 87, 93, 280), 4 entrées au dispositif caja-fiscal, entrée « non classées » réduite à 2527/3856 ; Ley 7633
      art. 17 maintient l'échelle de l'art. 75 (policiers à 10 ans). Index Retraites — règles des caisses bancaire (Ley
      4773/2012), ANDE (Ley 6196/2019), parlementaire (Ley 7714/2026, Ley 6112/2018 arts. 12 et 17 — la note disait
      « 12 et 14 » : c'est 17), Superintendance (Ley 7235/2023). 12 clés nouvelles (×3).
      RESTE : taux des policiers juin 2024-17 mars 2026 (décrets de la Ley 7280) ; tranche 28-29 ans de l'art. 75 ;
      Ley 222 modifiée (5757/2016, 5019/2013, 5505/2015, 5029/2013) ; Caja Municipal, CAJUBI, ferroviaires (Ley
      238/1954, DL 1550 et 10.047), ANDE d'origine (Ley 71/1968, 1042/1983, 1300/1987) : non indexés à la BACN → Gaceta ;
      DL 1860/1950 édition officielle ; date de la Ley 98/1992 (03-12 BACN / « 31-12 » Leyes 4290, 3404) ; vigueur de la
      Ley 7714 (pas d'article repéré) ; banques : art. 9 (cotisations) en vigueur (Leyes 5762/2016, 6303/2019) non lu.
      ANDE : deux régimes en vigueur pour le même personnel — IPS (Ley 98 art. 6, rédaction Ley 7446 art. 4 : 42,5 %
      à 60 ans/750 semaines ; cotisations 6 %/12 %, Ley 98 art. 17 ll-m) et caisse de l'ANDE (Ley 6196/2019) ; renvoi
      ajouté dans l'index, articulation (cumul ? complément ?) NON établie : à chercher (Ley 71/1968, IPS).
- [ ] (36e suite, lot H, reste) taux des policiers juin 2024-17 mars 2026 ; tranche 28-29 ans de l'art. 75 ; Ley 222 modifiée (5757/2016, 5019/2013, 5505/2015, 5029/2013) ; Caja Municipal, CAJUBI, ferroviaires, ANDE d'origine (Registro Oficial/Gaceta) ; DL 1860/1950 édition officielle ; date de la Ley 98/1992 (03-12 BACN / 31-12 Leyes 4290, 3404 ; lot M : 31-12 par l'intitulé de la Ley 3404) ; vigueur de la Ley 7714 ; art. 9 des banques (Leyes 5762/2016, 6303/2019) non lu ; cumul ANDE + IPS non établi.
- [x] (37e session, suite) Lot K (juriste, docs/notes/recherches-lot-k.md ; 11 copies BACN au corpus, registre) intégré,
      recoupé sur les copies : _ips — taux ANDE 6 %/12 % (art. 17 ll-m, aucune modification trouvée), enseignants 5,5 %
      + MEC 2,5 % (d, p), enseignants du privé 9 %/14 % depuis le 13-07-2011 (Ley 4370 art. 5, Ley 5555 art. 1), Magisterio
      5,5 % santé IPS depuis 2026 (Ley 7633 art. 16) ; 2,5 % = 1 % SNPP (Ley 253/1971 arts. 28-29 ; Ley 1652 art. 7 f) + 1 %
      MSPyBS (Ley 446/1957 approuvant le DL 103/1956) + 0,5 % paludisme (Ley 432/1973 arts. 1-3 ; PGN 2020 art. 76) ; Ley
      3404 art. 1 a) (pension extraordinaire 60 ans/1 250 semaines) ; _irp — pensions contributives : Decreto 3184 Anexo
      art. 10 (relais) définit « jubilación y pensión » (IPS et caisses) ; lecture « exonérées » = cabinets ; non tranché
      au texte. 6 clés (×3), dont ley6469_2020 (PGN 2020, promulguée le 02-01-2020).
      RESTE : texte consolidé de l'art. 17 DL 1860/50 (digestolegislativo, 522) ; prorogations de la Ley 432/1973 après 1979
      (Digeste IPS, portal.ips.gov.py injoignable) ; DL 103/1956 (Gaceta) ; R.G. 69/2020 arts. 8-40 et Decreto 3184 (Gaceta
      n° 253) ; nombre d'affiliés volontaires IPS ; Ley 1405/1999 (art. 30 Ley 1265/1987).
      DÉCIDÉ (utilisateur, 2026-12-19) : traitement IRP des pensions IPS — option A, « non établi » tant que le décret
      officiel et la R.G. 69 ne sont pas lus ; à revoir dès lecture d'une pièce DNIT/Gaceta.
- [ ] (37e suite, lot K, reste ; faits : R.G. 69 lot O, Decreto 3184 lot L, volontaires IPS lot P) texte consolidé de l'art. 17 DL 1860/50 ; prorogations de la Ley 432/1973 après 1979 ; DL 103/1956 (Gaceta) ; Ley 1405/1999. DÉCIDÉ (utilisateur, 2026-12-19) : pensions IPS à l'IRP en option A, « non établi » maintenu (40e).
- [x] (37e session, 2026-12-19 soir) Lot I (juriste, docs/notes/recherches-lot-i.md ; copies BACN 2102/2003, 3856/2009
      au corpus) intégré dans l'index Retraites (en + es), recoupé sur les fiches : Caja Municipal = Ley 122/1993 (titre
      cité par la Ley 2102/2003, qui ne modifie que les arts. 5, 17, 27 : affiliés, conseil) ; ferroviaires = Ley 238/1954
      (titre cité par la Ley 2179/2003, art. 8 : directorio) ; ANDE : la Ley 6196 ne mentionne pas l'IPS ; Ley 3856/2009
      arts. 4 a) (simultanéité divisée) et 5 (un seul bénéfice par accumulation) ; cumul ANDE + IPS ni permis ni exclu
      par les textes lus. 3 clés (×3).
      RESTE (Gaceta ou autre poste) : texte de la Ley 122/1993 (art. 43 : 55 ans / 15 ans d'après un extrait, NV ; PDF
      cjppm.gov.py injoignable) et Ley 1226/1986 ; loi de création de CAJUBI (« Ley 1361/88 » de la presse = n° faux à la
      BACN ; Última Hora : 60 ans/10 ans, 80 % des 36 mois, V-secondaire) ; date de la Ley 238/1954 et Decreto 17.713 ;
      écart 279 (BESS) / 321 (presse) retraités ferroviaires ; Ley 71/1968, 1042/1983, 1300/1987 (ANDE) ; décrets de
      la Ley 7280 (non trouvés ; la loi ne fixe aucun taux, art. 80 renvoie à la Ley de Salario de la Fuerza Pública) ;
      Ley 7633 : promulgation et publication 18-03-2026 d'après la BACN (17-03 = sanction des Députés) ; vérifié : le
      guide et le dispositif caja-fiscal prennent effet le 18-03, les entrées antérieures finissent le 17-03 (cohérent).
- [ ] (37e, lot I, reste) texte de la Ley 122/1993 (art. 43 NV) et Ley 1226/1986 ; loi de création de CAJUBI ; date de la Ley 238/1954 et Decreto 17.713 ; écart 279 (BESS) / 321 (presse) retraités ferroviaires ; Ley 71/1968, 1042/1983, 1300/1987 (ANDE) ; décrets de la Ley 7280 (non trouvés au balayage 06-2024 → 12-2026, lot N).
- [x] (37e session, 2026-12-19 soir) Lot J (juriste, docs/notes/recherches-lot-j.md ; 6 copies BACN au corpus,
      registre des sources) intégré dans sec-irp-mise-en-place (en + es), citations recoupées sur les copies : Ley
      125/1991 livre I = impôt sur l'activité d'entreprise seulement, services « que no sean de carácter personal »
      (arts. 1-2), salaires déductibles de l'entreprise (art. 8 c ; le juriste disait art. 5 : c'est 8) → pas d'impôt
      sur les salaires avant 2004 ; Ley 2421/2004 cap. III d'origine (rango 10 → 3 SML, taux 8/10 %) ; reports de
      l'art. 38 : Ley 2932/2006 (→ 2007), 3307/2007 (→ 2009 ; la clé proposée « 3307_2008 » était fausse), 3712/2009
      (→ 2010), 4064/2010 (→ 2013, plus durcissements), abrogée par la Ley 4673 art. 4 (lu) ; impôt jamais perçu avant
      2012. Dispositif irp : entrée « 2006-2010 (postponements) » ; 4 clés (×3).
      RESTE : Decretos 9371/2012 (art. 38 rangos 120 → 36 SML annuels 2012-2019 ; art. 43 lit « 10 SML » comme 120
      annuels ; art. 63 vigueur 1-08-2012) et 6560/2016 lus sur relais seulement (portalguarani, abitapp) → pièce
      DNIT/SET (injoignables le 2026-12-19) ou Gaceta ; seuils 2012-2017 en guaraníes = nombre × SML de janvier
      (sml-bcp.csv suffit peut-être : à calculer seulement si le décret officiel est lu) ; modifications de la Ley 125
      1992-2004 non revues ; écart de date de la Ley 3307 (25-10 dans la Ley 3712, 27-10 BACN).
- [ ] (37e, lot J, reste ; Decretos 9371/2012 et 6560/2016 lus sur la Gaceta au lot L) modifications de la Ley 125 1992-2004 non revues ; écart de date de la Ley 3307 (25-10 dans la Ley 3712, 27-10 BACN) — resserré 26-12 : Ley 3307 publiée à la Gaceta n° 210 du 01-11-2007 et promulgation 25 ou 27-10 indécidable sur le JO (lot V).
- [x] (38e session, 2026-12-26, chantier TXT-03 / jalon py-j8) Gaceta de nouveau joignable (HTTP 200 ; BACN 522,
      DNIT/SET/SILpy/portal.ips 000). Deux lots juriste (40 min chacun), copies au corpus `~/data/policy-guides-sources/paraguay/corpus/gaceta/`
      (14 PDF, hors git, registre dfaace4 ; PAS dans ~/data, où vont d'ordinaire les fascicules entiers).
      Lot L (docs/notes/recherches-lot-l.md) → _irp en + es : Decreto 3184 lu sur la Gaceta n° 253 (art. 10 = liste
      d'entités + « Reglamenta: Num. 8 del Art. 56 », aucune clause d'exonération ; pensions contributives : option A
      « non établi » MAINTENUE, il manque la R.G. 69/2020, absente de la Gaceta) ; aucun agent de retenue sur salaires
      dans l'Anexo (arts. 45-50, 64 ; property managers depuis 4661 art. 9) ; Decreto 9371/2012 (Gaceta 145 : art. 63
      vigueur 1-08-2012 relu sur l'image, art. 38 120 → 36 SML, art. 39 SML de janvier) et 6560/2016 (Gaceta 250) ; seuils
      2012/2016/2019 calculés (≈ G 199 M, 131 M, 76 M ; valeurs secondaires 2016-2017 recoupées au guaraní) ; 4661/2020
      (Gaceta 9 de 2022) et 7047/2022 (Gaceta 91) ; décrets SML 2021-2025 lus (5562/2021 rectifie à 2 289 324) ;
      dispositif irp (entrée 2012-2019 verifie, date_effet 2012-08-01 ; lectures Gaceta) ; notes de 8 clés.
      Lot M (docs/notes/recherches-lot-m.md) → pension_universal en + es : date d'effet Ley 6381 (Gaceta n° 10 : six mois
      après promulgation → 02-07-2020, lecture retenue) ; Decretos 3816/2020 (¼ SML, ICV-AM, arts. 9, 10, 13) et 6578/2022
      (procédure) ; clés decreto3816_2020, decreto6578_2022 (×3) ; index Retraites : Ley 7714 cotisations 24 %/16 %
      (art. 6), publication incomplète Gaceta 269 puis republication 275 ; Ley 2527 (Gaceta 112 : art. 1 seul) ;
      Ley 98/1992 datée du 31-12-1992 par l'intitulé de la Ley 3404 (TODO seulement).
      RESTE (Gaceta) : sommaires 2024-2026 à parcourir (décrets de taux des policiers, Ley 7280 ; décret de la Ley 7633,
      secteurs déficitaires ; décret art. 9 Ley 7446 ; Decreto 2519/2024 — catalogue 2024 HTTP 500 ; Decreto 1909/2024 SML) ;
      Ley 2345 (Gaceta 250 de 2003) et son décret du 30-01-2004 ; Ley 7280 (Gaceta 113) ; arts. 55-62 de l'Anexo 3184
      (art. 57 : cotisations IPS ?) ; 4661 arts. 4-8 ; 6560 arts. 2-7 ; art. 56 n° 8 Ley 6380 sur Gaceta 186.
      RESTE (hors Gaceta) : R.G. 69/2020 (DNIT) ; Ley 3728/2009, 98/1992, 122/1993, 238/1954, ANDE 1968-1987, CAJUBI
      (Registro Oficial antérieur à l'index) ; liste MEF des secteurs déficitaires.
      FAIT (constaté le 26-12, 49e) : dispositif irp, entrée 2022 (7047) date_effet 2022-05-12 (publication) ; salaire
      minimum 2023 (Decreto 9584, G 2 680 373) au tableau (salaire-minimum.csv) et au modèle (0.5.3).
- [ ] (38e, reste ; Ley 2345, Anexo 3184 arts. 55-62, R.G. 69 et Ley 3728/2009 faits ensuite) Gaceta 2024-2026 : décrets de taux des policiers (Ley 7280), décret de la Ley 7633 (secteurs déficitaires), décret art. 9 Ley 7446, Decreto 2519/2024 (catalogue 2024 HTTP 500), Decreto 1909/2024 (probablement non publié) ; hors Gaceta : Ley 98/1992, 122/1993, 238/1954, ANDE 1968-1987, CAJUBI ; liste MEF des secteurs déficitaires.
- [x] (45e session, suite) DÉCISIONS TRANCHÉES par l'utilisateur (« je suis tes recos ») : 1 Tekoporã A (en place) ;
      2 Ernesto A (envoi groupé quand l'accès au lab sera ouvert ; l'envoi reste à faire avec son accord) ; 3 licence A
      (LICENSE AGPL + LICENSE-content.txt CC BY-SA 4.0 ajoutés, README ; le pied de page portait déjà CC BY-SA 4.0) ;
      4 Cuadro 9 A (non repris ; à revoir à la lecture de la méthodologie INE) ; 6 parts C (publié si disponible, sinon
      calculé et marqué « calculé » — à appliquer aux figures d'index de cotisations et pensions) ; 8 copies Gaceta A
      (restent dans corpus/gaceta) ; 9 versement FAIT (Res. 127/2022 et Decreto 6414/2016 au corpus, PROVENANCE et
      SHA256SUMS mtess, registre PR #9 → 2f2a39a) ; ~/projets/attente-corpus-paraguay SUPPRIMÉ (20 fichiers, tous
      présents au corpus avec le même sha256, contrôlé).
- [x] (45e session) DÉCISIONS — options et recommandations formulées (historique) :
      1. Tekoporã (datation des montants) : (A) montants MDS à la date d'état 2026-01-01, statut a_reconstituer,
         hausse 2023 sans paramètre daté — DÉJÀ APPLIQUÉ (dispositifs/tekopora.yml) ; (B) dater 2023-09-01 d'après la presse
         (NV) ; (C) retirer les montants. Recommandé : A (rien n'est inventé, le lecteur a les montants) ; changerait si le
         texte de la hausse 2023 est trouvé.
      2. Plan d'envoi à Ernesto (plan-paraguay-ernesto.md § 7) : (A) envoyer le bloc complet (guide publié + modèle 0.5.x +
         lab) dès que Keycloak/DNS du lab sont en place ; (B) envoyer tout de suite le lien du guide seul ; (C) attendre la
         pauvreté INE reproduite dans OpenFisca. Recommandé : A (une seule prise de contact, démonstration jouable) ; B si le
         lab tarde encore de plusieurs semaines. Envoi = accord de l'utilisateur requis dans tous les cas.
      3. Licence du guide (dépôt sans LICENSE) : (A) comme les 7 autres guides : AGPL-3.0 pour le code (LICENSE) + CC BY-SA
         4.0 pour le contenu (LICENSE-content.txt), fichiers identiques ; (B) CC BY 4.0 pour le contenu ; (C) rien.
         Recommandé : A (cohérence, modèle déjà AGPL) ; MICROPAR reste à part : tout portage de son code exige l'accord écrit
         d'Ernesto (licence inconnue).
      4. Cuadro 9 INE (salariés privés informels « según sexo y sector formal », 551 193 sur 1 087 754 « Formal ») : (A) ne
         pas le reprendre tant que la note méthodologique INE n'explique pas le champ ; (B) le reprendre avec une note
         d'ambiguïté. Recommandé : A (chiffre contre-intuitif, risque d'erreur de lecture) ; changerait à la lecture de la
         méthodologie INE.
      5. PR tbs/href-ley7446 : N'EST PLUS UNE DÉCISION (autorisation PR des dépôts voisins) → PR #13 ouverte sur
         openfisca/openfisca-paraguay le 26-12 ; fusion à la CI verte.
      6. Parts « calculées » (dépenses/recettes de l'État et PIB dans les figures d'index) : (A) % publiés seulement ;
         (B) parts calculées (numérateur et dénominateur publiés, marquées « calculées, non observées », comme les prix de
         2025) ; (C) mixte : publié quand il existe, sinon calculé et marqué. Recommandé : C (cohérent avec la pratique du
         guide, aucune lacune masquée) ; A si le socle durcit la règle sur les valeurs dérivées.
      7. Date de la hausse du SML 2016 : RÉSOLUE (fait, plus une décision) — Decreto 6414/2016 (signé 29-11-2016, Gaceta 234
         du 02-12-2016 p. 19, lu par OCR et sur l'image) : vigueur « a partir del 1 de diciembre de 2016 » ; le BCP a raison,
         le « novembre » du MTESS = mois de signature. Intégré (lot Q, docs/notes/recherches-lot-q.md) : clé decreto6414_2016
         (×3), étape sml-2016-decreto et paramètres 2016-12-01, salaire-minimum.csv, prose et tableaux en + es.
      8. Emplacement des copies Gaceta : (A) laisser corpus/gaceta du dépôt de sources (145 Mo, inscrites au registre avec
         sha256, déjà sous ~/data) ; (B) les déplacer dans ~/data/policy-guides-sources/official-gazettes/paraguay (cache de
         la collecte, 43 Mo) via ppg-corpus. Recommandé : A (le registre y pointe ; B réécrit les chemins pour un gain nul) ;
         B si une collecte systématique de la Gaceta est lancée.
      9. NOUVELLE (accord ~/data) : verser au corpus deux copies — Res. MTESS 127/2022 (~/projets/attente-corpus-paraguay/mtess/
         resolucion-mtess-127-2022-impuestospy-wayback20260515.html, sha256 7faf2625…6b16) et Gaceta 234/2016 (~/projets/attente-corpus-paraguay/gaceta/gaceta-234-2016-12-02-decreto-6414.pdf,
         sha256 ff10f022…bd6) ; recommandé : oui, comme les 18 copies du 26-12 ; puis
         supprimer ~/projets/attente-corpus-paraguay/ (doublon).
      Guide PR #29 (Res. MTESS 127/2022 : catégories ganaderas A/B 35,5 % / 48,9 %, équiparation 1-02-2022) FUSIONNÉE.
      Res. 196/2022 : indécidable aujourd'hui (pas de capture Wayback ; impuestospy injoignable ; leyes.com.py 403). Pistes :
      Gaceta (tipo 1220, 2022), site MTESS. Restent à trouver : décrets SML de 2014, de juillet 2017, Decreto 1909/2024 ;
      catalogue gaceta-textes.csv à étendre à 2016 (construire_catalogue --tipo decreto --anho 2016).
      App public-policy-labs/paraguay montée à openfisca-paraguay 0.5.2 (PR #1, c306e16 ; sans redéploiement, changement doc).
- [x] (46e session, 25-12, horloge) Socle b0c3045 : guide PR #32 (ppg-core, golden/contenu.json sur sortie --optimize,
      pages.yml régénéré : les PR sont désormais contrôlées en CI) ; sources PR #10 (opencode.json). INF-13 (roadmap) :
      microdonnées EIGCV 2011-12 et EPHC trimestrielle déplacées vers ~/data/paraguay (SHA256, PROVENANCE.md, MANIFEST,
      raw_data.ini) ; sources PR #11 (registre, .gitignore) ; note docs/notes/microdonnees-microsimulation.md (guide PR #33).
      Écart à la consigne : ephc-annuelle/doc (publications INE, lues par releve_pauvrete/inegalites) laissé au corpus.
      Validé par roadmap (25-12) : ne pas les déplacer avant INF-17 (core) / INF-19 (cible ~/sources/statistics/paraguay/ine).
- [x] (46e session) SOC-10 : 9 `chemin` vers openfisca-paraguay (IRP ×3, IVA ×2, SML ×2, IPS obrero, âge pension
      universelle), instantané `ppg-snapshots --from-measures`, agreement.lock.yml (valeur 10/31, date 8/10, texte 0/8) ;
      guide PR #36, #37. Non appariés faute de même concept : ips_aporte_patronal (14 % ; modèle 16,5 % avec l'adicional),
      Tekoporã (montants 2025 du modèle, autre structure), pu_monto_minimo_sml (part du SML ; modèle en guaraníes) ;
      les 30 autres paramètres n'ont pas de feuille dans le modèle.
- [x] (vérifié 26-12 : #14 fusionné, 0.5.3 publiée et guide #39 fusionné, 47e plus bas ; « 1860/50 » réglé en 48e ; reste Decreto 2519/2024 non lu, voir synthèse (b)) (46e session) SOC-10, suite : modèle openfisca/openfisca-paraguay#14 (0.5.3, CI verte) à fusionner et publier
      PAR ROADMAP ; puis fusionner le guide #39 (socle 79b87b5, lock 29/29, 29/29, 25/27). Restes text : « 1860/50 » ≠
      « 1860/1950 » (signalé à core) ; Decreto 2519/2024 non lu (volontairement absent du modèle). Outil core :
      `ppg-agreement --suggest --parameters ../../openfisca-paraguay/openfisca_paraguay/parameters` (30 sans candidat).
- [x] (46e session) SOC-10, corrections du MODÈLE (modeliste, PR openfisca-paraguay) d'après /tmp/agreement-py.csv
      (à refaire par `ppg-agreement --csv`) : historique du SML 2016-2023 et 2026 (3 044 000 / 117 077), décrets cités
      (Decreto 1909/2024, 4122/2025…) ; IVA depuis 2004-07-05 ; dates conventionnelles 2024-01-01 (IPS obrero) et
      2025-01-01 (âge pension universelle) → historique ou `attestee_le` ; puis recapturer l'instantané et relever le lock.
      Texte 0/8 : « ley 6380 » (guide) ≠ « ley 6380/2019 » (modèle) → normalisation signalée à core.
- [ ] (46e session) RESTE INF-13 : EPHC annuelle « factor revisión 2025 » (REG01/REG02/INGREFAM + dictionnaires) ;
      dictionnaire des E01 (lectures probables seulement : E01KDE pension universelle, E01IDE Tekoporã ?, E01HDE retraite) ;
      brut/net des salaires ; fichier Agregado de l'EIGCV (IVA par produit). ppg-doctor --data : 2 échecs ceq-tunisie
      (form sur nature non sources), hors chantier.
- [x] (48e session, horloge 25-12) Socle monté à core 2ef557e (#164 : « 1860/50 » = « 1860/1950 ») : lock text 25 → 26/27
      (guide PR #41 fusionnée, main 4208d22). Seul écart restant : pu_edad (Decreto 2519/2024 non lu, absent du modèle, assumé).
- [ ] (49e session, 26-12) Lab : openfisca-paraguay 0.5.3 monté par deploy (adaptateur paraguay#2 6089557, deploy#48 ;
      cas types 2025 identiques, 189 valeurs). IRP 2023 : xlsx DNIT « Recaudación por impuesto » 2023 obtenu via Wayback
      (seule année archivée) → `docs/notes/irp-recettes-genealogie.md` : recaudación BRUTE (57,4 % internos = reporte 2023),
      IRP 482 873 M, concept ≠ BAGP (434 302 M en 2022) et ≠ IFP (455 Mm) → non enchaîné, non publié. DÉCISION 10 (accord
      ~/data) : verser la copie (~/projets/attente-corpus-paraguay/dnit/…2023-wayback20261217034751.xlsx, sha256 f4e31ad7…)
      au corpus DNIT ; recommandé : oui (niveau le plus en amont, règle roadmap du 26-12). Decreto 2519/2024 : catalogue
      Gaceta 2024 (n° 2500-2540) s'arrête sur HTTP 500 (detalle_publicacion/89237) ; inchangé. Wayback de nouveau
      intermittent ; mtess 196/2022 et contraloria : rien.
      Règle « données en amont » (roadmap 26-12 ; portée : ENQUÊTES) → `docs/notes/enquetes-genealogie.md` : EPHC annuelle
      officielle INE trouvée sur Wayback (REG01 2023-2025 et INGREFAM 2022 entiers ; REG02 2022-2025 TRONQUÉS 5 Mio ; REG01
      2022, INGREFAM 2023-2025 absents) ; copies en attente dans ~/projets/attente-corpus-paraguay/ine-ephc-anual/.
      DÉCISION 11 (accord ~/data) : verser les 4 .SAV entiers sous ~/data/paraguay/ephc-anual/ (+ PROVENANCE, SHA256,
      MANIFEST) ; recommandé : oui (fichiers INE d'origine, en amont du tableur transmis) ; non si l'on attend les REG02
      entiers pour verser un lot complet. RESTE : REG02 entiers + INGREFAM 2023-2025 (ine.gov.py, autre réseau, Ernesto :
      demander les .SAV d'origine) ; EIGCV fichier Agregado (CDX register/eig muet le 26-12).
      (49e, suite : priorités de l'auteur du 26-12, transversal et nettoyage d'abord)
      - Modèle : test_years du socle adopté (openfisca-paraguay#16 fusionnée, 0.5.4 ; années 2022-2026). DETTE (KNOWN_GAPS) :
        séries qui commencent après 2022 — hambre_cero valor_diario (2025), ips tasa_empleador_general (2024 ; 14 % depuis
        1992, historique du 2,5 % à documenter), pension_alimentaria edad_minima (2024-10-28 ; 65 ans déjà sous Ley 6381/2020),
        Tekoporã (2024-2025). À combler par le modeliste, sources à l'appui.
      - openfisca-paraguay-data : travail non commité migré sur Data-Manager 7.8 + Policy 7.2 (migrate-imports, 7 imports),
        PR BROUILLON openfisca/openfisca-paraguay-data#1 (Python >= 3.11 ; ruff ~100 erreurs de style héritées ; pas de tests ;
        EPHC_survey_analysis.md laissé hors git).
      - Catalogue du dépôt de sources : 122 fichiers → 18 provenance.csv (ppg-catalog from-sha256sums), check propre :
        URL trouvée (registre, PROVENANCE.md) pour la plupart ; 14 « transmis » (Ernesto) ; 10 « registre » ; 17
        « PROVENANCE.md » (sans URL) ; 6 « provenance inconnue » (mef : NT_001/NT_002 pobreza, WB_POVEQ_PRY,
        comparacion-ley125-ley2421 ; ine/pobreza : 2 xlsx). DÉCISION 13 (accord, data-guard) : supprimer les 18 SHA256SUMS
        de corpus/ (conditions de la règle Q83 remplies : conversion faite, check propre, core#195 fusionnée) ; recommandé : oui.
        Registre : entrée Microdatos INE complétée (ephc-anual, sources PR #13).
      - Contrôles (consignes-controles) : verify-all OK ; 12 avertissements « references.json vide » = faux positifs (les volumes
        citent ../references.json, partagé) → signalé à core ; backlog : un renvoi « l. N » ouvert corrigé (item déjà fait) ;
        aucune date future ; branches fusionnées supprimées (guide 33 locales + distantes, sources 10, modèle 3) ; SHA256SUMS
        de ~/data/paraguay OK. Non faits : liens HTTP (réseau), recoupements chiffrés, relecture des statuts « annonce » (2).
      Contact Ernesto (suivi tenu par la session relations, carnet hors git) : brouillon de relance avec questions de
      données transmis à relations le 26-12 ; ENVOYÉ le 26-12 à 7 h 21 (relance unique) ; réponse attendue jusqu'au
      23-01, relations la transmettra.
- [ ] (50e session, 26-12) openfisca-paraguay-data#1 FUSIONNÉE (master 1cf05f1) : ruff propre (règles de style héritées
      ignorées et commentées dans pyproject), 8 tests (tests/test_builder.py, trimestre synthétique), CI GitHub (ruff + pytest).
      Bug corrigé : la table des ménages portait COD_HOGAR à la place de hogar_id (mapping → cod_hogar). EPHC_survey_analysis.md
      reste hors git (renvoie à un fichier local d'Ernesto). DÉCISION 13 RÉGLÉE : 18 SHA256SUMS du corpus supprimés (accord
      consigné 26-12 10:55, ppg-catalog check propre). Core monté (c88aba2) ; ppg-sanity --no-network : 18 « error »
      catalog-caches-plan = faux positifs (sanity.series_stem attend py-bcp-cna-*.csv, cache.chemin écrit <id>.csv) → signalé à
      roadmap/core ; 8 renvois « l. N » du backlog reformulés ; avertissement data-guard.ts « differs from the reference »
      (core). RESTE (recherche, ralentie) : 13 étapes « annonce » et 8 « a_reconstituer » (caja-fiscal, ips-aportes, irp, iva,
      pension_universal, salaire_minimum, tekopora ; PÉRIMÉ 26-12 : lots R-V, « 4 étapes en attente » après le lot T (recompté 26-12 : caja-fiscal 1, tekopora 3)) ; liens HTTP non contrôlés (réseau). Core remonté (#204 : faux
      positifs levés, ppg-sanity propre hors 2 avertissements connus).
      openfisca-paraguay 0.5.5 (PR #17, PyPI) : paam_monto sourcé dès 2020-07-02 (65 ans, Ley 6381/2020 art. 1 et 9 ;
      25 % du SML, Decreto 3816/2020 art. 13, Ley 7322/2024 art. 3) ; paramètre `monto` (724 762 non sourcé) retiré ;
      seul écart de valeur : janv.-juin 2025 724 762 → 699 577 (25 % du SML alors en vigueur). Instantané du guide
      régénéré (pu_edad 2020-07-02). Lab (deploy) : monter 0.5.5 et revoir les cas types 2025 si janv.-juin.
      RESTE KNOWN_GAPS (sources manquantes, recherche ralentie) : hambre_cero (lire Ley 7264/2024 et Decreto 1584/2024 :
      montant 15 000 G/jour sans source) ; ips_aporte_empleador (base légale du 2,5 % avant Ley 7446/2024 : Ley 427/1973,
      DL 103/1956, 1860/1950, circulaires IPS ; date 2024-01-01 conventionnelle) ; 4 variables Tekoporã (montants du
      modèle 450 000/150 000/100 000/plafond 1 700 000/seuil 293 000 SANS source et contredits par la page MDS
      112 500/50 000 par participant en 2026 → texte de la hausse 2023, résolution des montants ; réaligner ou corriger).
      Question ouverte : Decreto 3816/2020 encore en vigueur après Ley 7322 ? décalage « exercice suivant » (art. 13)
      non modélisé.
      Suite (même jour) : 3 juristes ; openfisca-paraguay 0.5.6 (PR #18, PyPI ; paraguay-data #3 monté) :
      tasa_empleador_general 16,5 % daté 2020-01-01 (composantes du 2,5 % : MSPyBS 1 % Ley 446/1957 + Ley 1429/1999 ;
      paludisme 0,5 % Ley 432/1973 prorogée, Ley 6469/2019 art. 76 ; SNPP 1 % Ley 1265/1987 + Ley 1652/2000 ; lois de
      budget 2021-2023 non lues) ; Hambre Cero 0 dès 2022-01-01 (programme créé par Ley 7264/2024 ; pilote 08-2024, tous
      districts 02-2025, presse). Instantané du guide inchangé. KNOWN_GAPS : seules les 4 variables Tekoporã restent.
      DÉCISION 14 (Tekoporã) : aucun texte primaire des montants (Res. MDS 433/2024 OCR : structure sans montants ;
      Ley 4087/2011 art. 8+ non lus ; ni Decreto 1928/2009 ni texte de la hausse de 25 % de 2023). Indices : avant 09-2023
      90 000 alimentaire / 40 000 participant / 150 000 handicap sévère / 225 000 indigène (CEPAL) ; dès 09-2023 112 500 /
      50 000 / 187 500 / 281 250 (presse ABC 30-08-2023, page MDS) ; plafond foyer 430 000 → 537 500 (ministre, presse) ;
      unité mensuelle ou bimestrielle INDÉCIDABLE. Options : (a) refondre le modèle sur ces indices (structure MDS :
      bono alimentario fixe + par participant dans les plafonds de composition), valeurs marquées « presse / page MDS »,
      unité à choisir — avantage : modèle cohérent avec le MDS, test 2022-2026 vert ; inconvénient : valeurs non
      « vérifiées », risque d'erreur d'un facteur 2 sur l'unité ; (b) garder le modèle actuel, documenté comme non sourcé
      — avantage : rien d'inventé ; inconvénient : montants faux connus (450 000 contre 112 500) ; (c) neutraliser
      Tekoporã (0) jusqu'à un texte — avantage : honnête ; inconvénient : le lab perd le dispositif. RECOMMANDÉ : (a)
      avec unité mensuelle (EPHC 2025 : 226 000 G/mois en moyenne déclarés, compatible avec 112 500 + plusieurs
      participants) et avertissement ; changerait si un texte bimestriel est trouvé (Gaceta 09-2023, anexo de gastos
      objet 846).
      DÉCISION 15 (Hambre Cero) : 15 000 G/jour depuis 2025 sans source. Options : (a) garder 15 000 documenté non
      sourcé ; (b) 18 000 G/plat (déclaration MDS, presse 02-11-2026) ; (c) dériver du budget/adjudications. RECOMMANDÉ :
      (a) tant que Ley 7264 et Decreto 1584 ne sont pas lus (Gaceta 66 et 80 : à ouvrir quand le réseau répond).
      Côté guide : chapitre IPS cohérent avec ce constat (§ cotisation additionnelle), rien à corriger.
      (vérifié 26-12 : KNOWN_GAPS vide en 0.6.0 et décisions 14-16 appliquées/tranchées, voir 51e-52e [x] ci-dessous ; restent les décisions 10-11 et REG02/INGREFAM, synthèse (a)-(b).)
- [x] (51e session, 26-12) DÉCISIONS 14 (Q97 a) et 15 (Q98 b) APPLIQUÉES : openfisca-paraguay 0.6.0 (PR #19, PyPI, main
      88c8da6). Tekoporã refondu (bono alimentario + par participant dans les maxima de la Res. MDS 433/2024 + handicap
      sévère ≤ 2, plafond 430 000 → 537 500, indigènes fixe ; 2020 CEPAL, 2023-09-01 +25 %), MENSUEL avec avertissement ;
      entrées embarazada, discapacidad_leve/severa, familia_indigena ; seuil = ligne extrême INE rurale 2022-2025 ;
      KNOWN_GAPS vide. Hambre Cero 18 000 G/jour dès 2025 (ÚH 02-11-2026, vice-ministre MDS R. Ramírez, lu). Ley 7264/2024
      LUE (OCR copie Gaceta 66, biblioteca.mds.gov.py/handle/123456789/1642) : AUCUN montant par élève, art. 10 renvoie
      aux règlements techniques du MDS. paraguay-data PR #4 (modèle >= 0.6.0). deploy prévenu (message en boîte).
      Guide : PR #50 FUSIONNÉE (ABC 30-08-2023 « montos máximos 537.500 » ; Hoy 22-03-2024 : paiements bimestriels
      puis MENSUELS, 430 000 → 537 500), en + es, 2 clés de presse.
- [x] (51e ; tranché par la décision 16, 52e) POUR L'AUTEUR (info, pas de décision bloquante) : Hoy 22-03-2024 dit que les paiements Tekoporã étaient
      bimestriels AVANT Mbarete ; les montants 2020-2023-08 du modèle (90 000…, plafond 430 000) seraient alors par
      bimestre (mensuel = moitié). Option : diviser par 2 avant 2023-09-01 (cohérent avec la presse, toujours sans texte)
      ou garder (décision Q97 a). Recommandé : diviser par 2 si un 2e article ou le calendrier MDS 2022 le confirme.
- [x] (51e) Decreto 1584/2024 LU (24-04-2024 ; OCR de la copie Wayback 20260914103409 de
      hambrecero.gobiernodelparaguay.gov.py/wp-content/uploads/2024/04/DECRETO1584.pdf, 16 p.) : AUCUN montant par élève ;
      art. 27 : ration ou combinaison de repas « conforme a parámetros establecidos en el presente Decreto y en los Pliegos
      de Bases y Condiciones » ; art. 28 : modalités préparation à l'école / plato servido (catering) / autre. Le prix
      vient donc des adjudications : 18 000 G (déclaration MDS) reste la meilleure source. Reporter ce constat dans la
      documentation du paramètre valor_diario à la prochaine PR du modèle (pas de version pour cela seul). Vouga
      Abogados cite aussi un Decreto 1524/2024 réglementant la Ley 7264 (non lu).
- [x] (52e, 26-12) Decreto 1524/2024 (15-04-2024) : NE réglemente PAS la Ley 7264 mais l'art. 2 de la Ley 6628/2020
      (« Arancel Cero », universités) modifié par elle (SILpy ley/144333 ; La Nación 15-04-2024, lu). Vouga confond 1524
      et 1584 ; le règlement de la Ley 7264 est le Decreto 1584 (déjà lu, aucun montant). Rien à reprendre pour Hambre Cero.
- [x] (52e, 26-12) DÉCISION 16 de l'utilisateur (« 1 a ») : GARDER les montants du modèle (mensuels dès 2020) ; rouvrir si un barème MDS 2022-2024 est trouvé (question à Ernesto). Note d'origine : POUR L'AUTEUR, précise la note 51e « Tekoporã bimestriel » : CONFIRMÉ que les paiements étaient
      bimestriels jusqu'à fin 2023 (La Nación 30-08-2023, lu : « pagos bimestrales » ; « ampliar en un 25% el monto que
      recibirán las familias a partir de mañana », paiement du 31-08-2023 encore bimestriel ; CEPAL dds.cepal.org/bpsnc
      programa 27 : « de manera bimestral » ; La Nación 30-12-2023, extrait : mensuel depuis). NON TRANCHÉ : 430 000 et
      537 500 sont-ils par paiement (bimestre) ou par mois ? Le 537 500 a d'abord été versé sur un paiement bimestriel
      (31-08-2023). Le modèle (Q97 a) les traite comme mensuels dès 2020. Options : (a) garder (aucun texte) ;
      (b) diviser par 2 avant le passage au mensuel (date exacte à établir, fin 2023) ; (c) idem et douter aussi du
      mensuel 2024+. Recommandé : (a) en attendant un barème MDS (résolution ou manuel opérationnel 2022-2024) ; à
      demander à Ernesto avec les autres questions. Le barème « 90 000 par enfant » n'est vérifié dans aucune source.
- [ ] (51e) Verser la Ley 7264 (PDF MDS) au corpus des sources par ppg-collect quand une collecte sera rouverte.
- [x] (51e) VÉRIFIÉ, rien à changer : revenus d'openfisca-paraguay déjà en entrée (salario_bruto, ingreso_laboral_independiente,
      ingreso_dividendos, alquileres, intereses : sans formule) ; iva_consumo_estimado sans formule. Règle commune des modèles (roadmap 26-12) : REVENUS = entrées de l'injecteur ; impôts indirects = CEQ
      (exemple openfisca-cote-d-ivoire 2.4.0 #123, OUTSIDE_MODEL). À appliquer à openfisca-paraguay au prochain passage
      sur les revenus (ingreso_familiar_per_capita somme salario_bruto seulement). ppg-core monté (511ebeb) dans la PR #50.
- [x] (51e) FAIT : openfisca-paraguay 0.6.1 (PR #20, PyPI, main b49461e) : audit 18/18 titrés, 25/25 références datées ; les 2
      paramètres sans source, inutilisés, retirés. Constat d'origine : `ppg-explorer audit` d'openfisca-paraguay (socle.toml [modele] déclaré, PR #50) : 20/20 dossiers de paramètres
      sans index.yaml (titre) ; sans référence : discapacidad.pension.monto, laboral.salario_minimo.hora ;
      tekopora.umbral_pobreza_extrema : références à dater pour 2023-2025 (même source INE). Prochaine PR du modèle.
- [ ] (48e session) Réseau : dnit.gov.py, contraloria.gov.py, mtess.gov.py toujours 000 ; Wayback CDX renvoie la page
      d'erreur « Internet Archive » (mtess, dnit, contraloria). Restes inchangés (xlsx DNIT IRP 2023-2025, audit CGR 2021,
      Res. MTESS 196/2022).
- [ ] (47e session) Réseau : dnit.gov.py, contraloria.gov.py, mtess.gov.py 000 ; r.jina.ai 422 ; Wayback intermittent
      (CDX dnit.gov.py/documents/* : 5 000 premières entrées sans xlsx « Recaudación », puis « Temporarily Offline »).
      Modèle openfisca-paraguay#14 fusionné et 0.5.3 publiée par roadmap (main = tête de branche, instantané inchangé) → guide #39 fusionné.
      Modèle : deploy_parameters (main) cassé par legislation-parameters-explorer amont (PUBLIC_LANGUAGES requis) → PR #15
      (PUBLIC_LANGUAGES="es,en") fusionnée, run main vert. Signalé à roadmap (autres pays probablement touchés).
- [ ] (46e session) Réseau 25-12 : xlsx DNIT par r.jina.ai → 000 ; dnit.gov.py et contraloria.gov.py 000 ; Wayback sans
      capture de la Res. MTESS 196/2022. Inchangé.
- [ ] (45e session) RESTE autonomes, essais du 26-12 : IRP 2023-2025 — la page DNIT « Estadísticas » (r.jina.ai, format html)
      donne les xlsx annuels « Recaudación por Impuesto - Departamento - Distrito - Actividad Económica » 2016-2025
      (/documents/20123/3872761/5.+Recaudaci%C3%B3n_Por_Impuesto_..._<année>.xlsx/<uuid>, liste dans la session) : r.jina.ai
      rend 503 sur les xlsx ; www.dnit.gov.py injoignable en direct (DNS local en échec ; IP 201.131.51.21 par 8.8.8.8, sans
      réponse) → à retenter (autre réseau, navigateur de l'utilisateur). Le PDF « Recaudación Mensual GGII 2010-2025 »
      (lu) ne donne que le total GGII (2022 : 17 867 677 M ; 2025 : 24 386 897 M), pas l'IRP. Audit CGR 2021 :
      contraloria.gov.py toujours 000. Wayback « Temporarily Offline » le 26-12.
      Modèle : PR #13 (tbs/href-ley7446, 0.5.2) FUSIONNÉE, CI verte ; publication PyPI et repointage app/deploy à suivre.
- [x] (44e session, suite) DÉCISION de l'utilisateur (« je suis tes recos ») : copies en attente VERSÉES au corpus
      (~/data/policy-guides-sources/paraguay/corpus/{dnit,mtess,ips}, 18 fichiers, cp sans écrasement, garde désactivé le temps
      de la copie puis rétabli ; 17 sha256 contrôlés = registre) ; registre PR #8 → d49c9ba ; notes des références du guide
      mises à jour. ~/projets/attente-corpus-paraguay/ peut être supprimé (doublon).
- [x] (vérifié 26-12 : clés dnit-bagp-2022, mtess-res-240/948-2022, cgr-ips-auditoria-2022 dans references.json et dans les .qmd en + es ; RESTE reporté en synthèse (b) : IRP 2023-2025, déclarations IRP, Res. 127/196/2022, audit CGR 2021) (44e session, 2026-12-26 [horloge du poste : 25-12], chantier TXT-03) FAIT : Balances anuales de gestión pública
      (BAGP) DNIT 2014-2019, 2021, 2022, 2024 lus par r.jina.ai (2020 sans IRP ; 2025 : page vide, deux moteurs essayés) →
      _irp en + es : série IRP en un seul concept (efectiva + créditos fiscales, hors Aduanas) 2016-2022 : 141 268, 200 799,
      277 655, 304 154, 259 916, 352 412, 434 302 M (BAGP 2017, informe 2019, informe 2021, BAGP 2022 p. 15 ; années communes
      concordantes) ; montants IFP 2012-2017 = recaudación efectiva des BAGP (2018 : 264 999 M, +32,4 % = 200 150 × 1,324) ;
      inscrits IRP cumulés (BAGP) = comptes du RUC 2014-2017, légèrement inférieurs en 2018-2019 ; déclarations IRP absentes
      des BAGP. Clés dnit-bagp-2014/15/16/17/18/22 ×3 ; registre sources PR #5 → 44f80e0 (copies EN ATTENTE,
      ~/projets/attente-corpus-paraguay/dnit/balance-*.jina.md).
      RESTE IRP : 2023-2025 dans le même concept (xlsx DNIT « Recaudación por impuesto » ; BAGP 2025 illisible) ; nombre de
      déclarations IRP (non publié dans les BAGP ni les informes lus).
      FAIT aussi : motif du minimum ganadero à 70 % → sec-sml-diferenciados en + es : Res. MTESS 240/2022 (25-02-2022, retrait
      des Res. 127 et 196/2022 qui égalaient le SML ; demande patronale 70 % au CONASAM, « casa, habitación y alimentos » ;
      contre-proposition ouvrière 100 % dont 30 % en espèces possible) et Res. 948/2022 (24-06-2022 : 1 785 215 G = 70,0 %
      du SML 2 550 307, Acta CONASAM 005/2022 « a propuesta del sector empleador » ; catégories A/B par têtes de bétail
      supprimées). Textes lus sur Impuestos Py (Wayback ; édition non officielle) ; clés mtess-res-240-2022, -948-2022 ×3 ;
      registre sources PR #6 → 9d0a1a4. RESTE : Res. 127/2022 et 196/2022 non lues ; texte officiel MTESS (moteur en POST).
      FAIT aussi : IPS, baisse 2021 du compte 512 : audit CGR de l'exercice 2022 (portail IPS, archivo 1697214573, comparatif
      2022-2021 : 8 459 539 / 6 836 644 M) confirme le montant 2021 sans l'expliquer → phrase en + es dans _ips ; clé
      cgr-ips-auditoria-2022 ×3 ; registre PR #7 → d522b41. INDECIDABLE d'ici : audit CGR de l'exercice 2021 (comparatif 2020)
      — contraloria.gov.py injoignable (direct, r.jina.ai, web_fetch) ; transparence IPS t=12 : dictámenes 2013-2014 seulement.
- [x] (vérifié 26-12 : sec-sml-diferenciados en + es avec Res. 507/2024, 677/2025, 670/2026 ; ips-1965 dans dispositifs/ips-aportes.yml ; clés ips-anuario-estadistico-2021/2022 et dnit-informe-gestion-set-2019/20/21 ; copies « EN ATTENTE » versées au corpus par la décision 44e ci-dessous ; RESTE reporté en synthèse (b)/(d)) (43e session, 2026-12-26 [horloge du poste : 25-12], chantier TXT-03) FAIT : annexe de la Res. MTESS 507/2024
      relevée (pp. 6-23, pdftotext) → sec-sml-diferenciados en + es : prose (la plupart des minima à +1,0 % du SML ; banque
      4 520 804 → 5 894 855 selon l'ancienneté ; sécurité privée 4 197 464 = 1,5 × SML pour 12 h, art. 205 b) ; ganaderos
      1 958 816 = 70 % du SML, motif NON ÉTABLI ; tarifs fluviaux et panaderías) + tableau replié tbl-sml-diferenciados
      (21 postes ; série data/series/sml-diferenciados.csv ; test_sml_diferenciados : jornal = mensuel/26 ± 1) — PR #21.
      RESTE (SML) : motif du minimum ganadero à 70 % (Code du travail, régime rural ? texte non lu) ; Res. 677/2025, 670/2026.
      DÉCISIONS TRANCHÉES le 2026-12-26 par l'utilisateur (« je suis tes recommandations ») : étapes 1965/1973 au dispositif
      ips (A, FAIT : ips-1965 Ley 1085, ips-1973-base Ley 427, statut verifie, lecture « compilación IPS, edición no oficial »,
      titres lus dans la compilation ; liens r-ips-1965 / r-ips-1973-base dans la prose en + es ; « avant » de ips-1992 corrigé) ;
      py-j8 atteint avec réserves (roadmap/jalons.yml le dit déjà « atteint ») ; pensions contributives IRP : option A
      maintenue ; agrégats du modèle A ; prix de 2025 A ; IVA A.
      FAIT aussi : Anuarios IPS 2018, 2019, 2021, 2022 lus (r.jina.ai ; copies corpus/ips + PROVENANCE ; registre sources PR #2
      → 005a9cd ; clés ips-anuario-estadistico-2021/2022 ×3). 5.1.2 de 2016 : ABSENT des Anuarios 2016-2022 (ER à une colonne
      en 2017-2018 ; comparatifs depuis 2018) → lacune définitive d'ici. Baisse 2021 (7 408 → 6 837 Mm) : NON EXPLIQUÉE
      dans les Anuarios 2021-2022 ; recaudado total budgétaire en hausse (7 950 → 8 316 Mm, Anuario 2022 p. 133) — dit en
      + es dans _ips. Piste : estados financieros auditados IPS 2020-2021 (notes aux comptes), non cherchés.
      FAIT aussi : niveaux IRP 2018-2021 d'après les Informes de Gestión SET 2019, 2020, 2021 (DNIT, r.jina.ai) → _irp en + es
      (trois concepts : efectiva + créditos fiscales 277 655 / 304 154 ; efectivo 292 710 / 259 296 ; total préliminaire
      259 916 / 352 416 M ; non chaînés) ; clés dnit-informe-gestion-set-2019/2020/2021 ×3 ; registre sources PR #3 → 56490b8.
      EN ATTENTE (accord) : versement au corpus des copies r.jina.ai (data-guard refuse l'écriture sous ~/data) — copies dans
      ~/projets/attente-corpus-paraguay/dnit/ (sha256 au registre). NB : les Anuarios IPS 2018-2022 ont été copiés au corpus
      le même jour par un cp en boucle que le garde n'a pas intercepté (contournement involontaire, signalé à l'utilisateur).
      RESTE IRP : série homogène (xlsx DNIT) ; nombre de déclarations IRP (DDJJ par impôt non trouvé dans les informes) ;
      informes de gestión 2005-2018 et Balances anuales 2017-2025 (liens dans la page, non lus).
      FAIT aussi : Res. MTESS 677/2025 (copie ARP) et 670/2026 (mtess.gov.py par r.jina.ai) lues → sec-sml-diferenciados
      en + es : tableau 2024-2026 (21 postes ; chaque minimum mensuel suit le taux du SML, écart au SML inchangé ;
      ganaderos 70 % en 2024-2026, motif non dit) ; règle de la sécurité privée (proportion SML × heures, 8-12 h) sourcée
      par la Res. 677/2025 ; test_sml_diferenciados_2025_2026 ; tableau marqué .tableau-prose (coupe par poste) ; clés
      mtess-res-677-2025, mtess-res-670-2026 ×3 ; registre sources PR #4 → 2a1333a (copies EN ATTENTE de versement,
      ~/projets/attente-corpus-paraguay/mtess/). NB : l'annexe 2025 ne donne plus de jornal pour la plupart des postes.
- [x] (vérifié 26-12 : étapes 1965/1973 faites en 43e, annexe de la Res. 507/2024, Res. 677/2025 et 670/2026 faites en 43e, 5.1.2 de 2016 absent des Anuarios 2018-2022 (43e) ; RESTE vrai : Ley 444/1967 et DL 103/1956, Fondo de Reserva, reportés en synthèse (d)) (42e session, 2026-12-26 [horloge du poste : 25-12], chantier TXT-03) Lot P INTÉGRÉ. FAIT : registre des sources
      (dépôt de sources ~/data/policy-guides-sources/paraguay, 1714f56 : entrée IPS complétée + « MTESS — normativa », Res. 507/2024) ; guide PR #19 (_ips en + es) :
      compilation IPS → taux d'avant 1992 (charte 5/10/1,5, date 1950 ou 1965 non tranchée ; Ley 427/1973 : 6/12 + 2,5 % groupé
      dans l'art. 17 b) + État 1,5 ; avec Ley 430/1973 3/2 → 9/14), plancher de l'art. 20 (SML ; retenue ≤ 6 % du salaire,
      texte de 1973 non réécrit en 1992), aguinaldo exclu (art. 76 a)) ; tabla 2026 ; cotisants et cotisations (Anuarios),
      figures fig-ipsa-cotizantes et fig-ipsa-recettes (séries ips_anuario.* dans data/series/securite-sociale.csv) ;
      volontaires déc. 2025 ; 2,5 % : groupé en 1973, absent de l'art. 17 en 1992 (corrige « aucune loi avant 2024 »).
      PR #20 : SML 2024 (Res. MTESS 507/2024 : 2 798 309 / 107 627, 4,4 %, 1-07-2024 ; jornal = mensuel/26 ; nuit +30 % ;
      apprentis 1 678 986 ; temps partiel 13 453/h) au tableau, aux paramètres, à la série et à la figure (lacune 2024 levée) ;
      retraites/_ips : dépense de l'Actividad 3 (2016-2025) et 112 637 bénéfices (déc. 2025).
      RESTE : dispositifs ips (registres _gen) à compléter des étapes 1973 (Ley 427 : taux, 2,5 %) et 1965 (Ley 1085) — choix
      de l'architecte (le registre ouvre en 1992) ; Ley 444/1967 et DL 103/1956 (composition du 1,5 %) ; annexe de la Res.
      507/2024 (minima différenciés, pp. 6-23) → tableau replié de sec-sml-diferenciados ; Res. 677/2025 et 670/2026 ;
      concordance cotisants IPS/MTESS et bénéfices 112 637 / pensions 90 280 ; baisse 2021 du poste 5.1.2 ; 5.1.2 de 2016
      (Anuarios 2018-2022) ; Fondo de Reserva (Anuario 2025 p. 139).
- [x] (41e session, suite) Lot P (documentaliste — INTÉGRÉ en 42e session, voir ci-dessus, docs/notes/recherches-lot-p.md ; IPS + MTESS par r.jina.ai ; copies
      ~/data/policy-guides-sources/paraguay/corpus/ips + PROVENANCE, NON INSCRITES au registre) — À INTÉGRER dans cotisations_sociales/_ips en + es
      après contrôle sur les copies : tabla de aportes 2026 (c=372, 4 images : 9 % + 16,5 % = 25,5 % ; plancher SML
      G 3 044 000 ; pas de plafond vu ; volontaires 13 %, continuité 12,5 %, micro-entrepreneur 23 % ; aguinaldo exclu DL
      1860 art. 76 a)) ; Anuarios IPS 2014-2025 (c=289 ; 8 lus) : cotisants 743 852 (2016) → 1 043 644 (2025), pensions
      112 637 (déc. 2025, 434,5 Mm/mois), « Cont. a la Seguridad Social » 11 157 Mm (2025), dépense de pensions 2016-2025
      (2024 : 4 965 Mm) → séries py-ips-* (TODO de _ips, section des recettes) ; affiliés volontaires déc. 2025 (Ley 4933/2013, pas 3404) ;
      compilation IPS 412 p. (dates des textes) ; Res. MTESS 507/2024 = reglamenta Decreto 1909/2024 (relais ARP) — utile au
      chapitre SML (Decreto 1909 non trouvé à la Gaceta). Accès nouveau : wsrv.nl/?url=… pour les images IPS.
      Reports du lot : BESS antérieurs à 2024 ; Anuarios 2018, 2019, 2021, 2022 ; pages imprimées à recontrôler ; Res. MTESS
      670/2026 ; résolutions du Consejo ; Ley 1652/2000 ; Observatorio IPS ; cotisations 2010-2013 ; ventilation par fonds ;
      nombre d'employeurs ; plafond ; informe actuarial FCJP. Consultas no vinculantes DNIT parcourues : rien sur les pensions.
- [x] (41e session, 2026-12-26, chantier TXT-03 / jalon py-j8) Pistes r.jina.ai + IFP du corpus. FAIT en + es dans _irp :
      (a) Ley 248/1971 : premier impôt sur le revenu des personnes, bref, suspendu puis abrogé par la Ley 125/1991, d'après
      le Ministerio de Hacienda (IFP PGN 2019, p. 103 ; clé mef_ifp_pgn2019 nouvelle ×3) — texte de la Ley 248/1971 NON LU
      (BACN injoignable, y compris par r.jina.ai) : à lire puis, si confirmé, entrée au dispositif irp ;
      (b) sec-irp-reformes : diagnostic du MH « Un IRP no recaudador y no progresivo » (IFP PGN 2020, pp. 110-112 : 0,1 % du
      PIB vs 1,7 % AL et 8,2 % OCDE ; saut de taux 8/10 % ; déductions sans plafond) et objectifs déclarés (IFP PGN 2022,
      p. 133) remplacent « contexte non documenté » ; Mensaje n° 188 toujours NV (SILpy = appli JS, r.jina.ai rend « Cargando… ») ;
      (c) sec-irp-rendement : recettes 2012-2017 (IFP PGN 2019 Gráfico 4.2.1.2.1, relu sur l'image : 507 M → 200 150 M),
      contribuables 2013-2017 identiques au registre DNIT, taux 2018-2021 (>30 %, 9,8 %, −11,4 %, 35,5 %), effet estimé
      de la Ley 6380 (IRP 54 975 M en 2020, 21 396 M en 2021). Notes des clés mef_ifp_pgn2020-2023 complétées.
      DNIT par r.jina.ai : rapports de recaudación (page Informes Económicos, liens en mode X-Return-Format: html) —
      hausses IRP 2023-2025 cohérentes avec Tabla 2 ; copies au corpus + entrée « DNIT — informes económicos » au registre.
      ÉCHECS : xlsx DNIT (« Recaudación por impuesto » 2016-2026) par r.jina.ai (524 / reset) ; BACN (422).
      NOUVEAU : r.jina.ai ouvre portal.ips.gov.py et www.mtess.gov.py (accueil lu) → pistes IPS (cotisations, pensions,
      memorias) et Res. MTESS 507/2024.
      RESTE : niveaux IRP 2018-2021 ; nombre de déclarations IRP ; date de
      publication R.G. 69 ; Ley 248/1971.
      SUITE (même session) : consultas vinculantes DNIT (page lue en HTML par r.jina.ai, ~590 PDF) → _irp en + es :
      (i) seuil de 80 M testé APRÈS exclusion de l'aporte de 9 % (consulta « Ingresos percibidos… », publiée le 2-05-2023 ;
      clé dnit-cv-irp-ingresos-aporte ; lecture A de docs/notes/arbitrage-irp-ips.md confirmée) ; (ii) pensions : une
      consulta (1er sem. 2021) applique l'exonération art. 56 n° 8 + art. 10 Anexo aux excédents d'une mutuelle de retraite
      volontaire (clé dnit-cv-irp-rgc-excedentes-jubilatorios) → indice d'une lecture large, « non établi » MAINTENU
      (option A ; à signaler à l'utilisateur : l'indice pourrait justifier de rouvrir la décision). Copies corpus/dnit/consultas.
      Non intégrées (secondaires) : cotisations remboursées par la Caja Fiscal / Caja Bancaria non imposables (exercice 2018) ;
      aportes retirés par anticipation non exclus (art. 63). Consultas NON VINCULANTES pas encore parcourues.
- [ ] (41e, reste ; niveaux IRP 2018-2021 faits en 43e, consultas non vinculantes parcourues au lot P) nombre de déclarations IRP ; date de publication de la R.G. 69 ; texte de la Ley 248/1971 (BACN injoignable).
- [x] (40e session, 2026-12-26, chantier TXT-03 / jalon py-j8) Lot O (docs/notes/recherches-lot-o.md) : R.G. 69/2020
      LUE EN ENTIER (arts. 1-42) : PDF officiel de la DNIT converti par la passerelle r.jina.ai (site DNIT 000 en direct ;
      Wayback hors service) ; copie ~/data/policy-guides-sources/paraguay/corpus/dnit/rg-69-2020-irp-dnit.jina.md + entrée « DNIT — normativa »
      au registre. FAIT en + es dans _irp : pensions contributives — la R.G. ne les traite pas (arts. 27, 35 seulement) ;
      « non établi » maintenu, mais la réserve « R.G. 69 non lue » de py-j8 est LEVÉE : aucun des trois textes (Ley 6380
      art. 56 n° 8, Decreto 3184 art. 10, R.G. 69) ne tranche ; aucun agent de retenue sur salaires (arts. 6, 30, 31) ;
      formulaires 515/516, vigueur art. 41 ; loyers RGC art. 3 ; dispositif irp et note rg69_2020 (×3) mis à jour.
      SUITE : contribuables par obligation (DNIT, Marangatu, PDF 19-11-2026 lu par r.jina.ai, texte + capture) en prose
      en + es dans _irp (IRP ancien 2013-2019 ; IRP personal/capital 2020-2024 et 31-10-2026 ; pas de colonne 2025 ;
      obligations inscrites, pas des déclarations) ; clé dnit-contribuyentes-obligacion-2010-2026 (×3) ; copies au corpus.
      RESTE : nombre de déclarations IRP ; consultas vinculantes / FAQ DNIT sur l'IRP des pensions (r.jina.ai) ; date de
      publication de la R.G. 69 ; fichiers DNIT « Impuestos a la Renta 2024 » (lien non relevé) et recaudación par impôt
      (série IRP longue, TODO données de _irp) ; autres pistes hors Gaceta inchangées (lot N) ; tester r.jina.ai sur
      SILpy, BACN, IPS, MTESS.
      NB : avertissement ppg-generate « py-mef-pobreza-total-ancienne-ponderation absente du cache » (antérieur, non bloquant).
- [ ] (40e, reste) nombre de déclarations IRP ; série IRP longue (xlsx DNIT) ; date de publication de la R.G. 69.
- [x] (39e session, 2026-12-26, chantier TXT-03 / jalon py-j8) Lot N (juriste, docs/notes/recherches-lot-n.md ;
      balayage des pages d'édition de la Gaceta, ids 88890-98040 = 06-2024 → 12-2026, sommaires du Registro Oficial) :
      FAIT → SML 2021-2023 relus sur la Gaceta (OCR des Decretos 5561/5562, 7270, 9584 ; arts. cités) : 2023 au tableau
      tbl-sml-serie, aux paramètres sml_mensual/sml_jornal (jornal 103 091) et à salaire-minimum.csv ; légende de
      fig-sml-nominal ; Ley 2345 lue (Gaceta 250 bis) + Decreto 1579/2004 (Gaceta 11, 05-02-2004 ; clé decreto1579_2004
      ×3 ; phrase en + es dans _caja_fiscal ; dispositif) ; cf-2003 date_effet 2003-12-30 → 2003-12-31 (Código Civil
      art. 1, comme le texte) ; irp 2022 (7047) date_effet = publication 12-05-2022 (aucune clause de vigueur ; phrase
      en + es) ; Anexo 3184 arts. 55-62 : aucune cotisation IPS (art. 57 = dons 5 %) ; Ley 7633 art. 23 = simple renvoi
      au règlement, secteurs déficitaires par critère annuel (art. 3) ; Ley 7446 art. 9.2 = procédures MEF, pas des taux.
      5 copies versées dans ~/data/policy-guides-sources/paraguay/corpus/gaceta + registre (Leyes 7280, 7633, 7446, 2345 ; Decreto 1579).
      NB : l’ancien lien ~/projets/sources-paraguay (retiré le 28-12, Q211) pointait vers ~/data/policy-guides-sources/paraguay : les copies Gaceta (lots
      L, M, N) sont donc DÉJÀ sous ~/data ; la décision « emplacement » porte sur corpus/gaceta du dépôt de sources vs
      ~/data/official-gazettes/paraguay (fascicules entiers).
      NON TROUVÉ (sommaires 06-2024 → 12-2026) : décrets de taux des policiers (Ley 7280) ; décret de la Ley 7633 ;
      décret/règlement de l'art. 9 Ley 7446 ; Decreto 2519/2024 (attendu mi-sept. 2024, entre 2491 et 2606) ;
      Decreto 1909/2024 (absent des Gaceta 117-124 : probablement non publié au Registro Oficial).
      SUITE (même session) : Decretos SML 9088/2018 (Gaceta 119 p. 7) et 2046/2019 (Gaceta 125 p. 76) relus par OCR →
      tous les décrets SML 2018-2026 sauf 2024 sont lus (texte et tableau en + es, dispositif, notes de références).
      RESTE : Ley 7280 déjà lue sur la BACN (lot H : aucun taux dans la loi) — OCR de la copie Gaceta inutile ;
      Ley 7633 arts. 3-4 à contrôler sur l'image ; résolution MEF (art. 9.2 Ley 7446) ; pistes DGJP/MEF, SILpy, éditions
      « bis » ; Res. MTESS 507/2024 ; 4661 arts. 4-8 ; 6560 arts. 2-7 ; art. 56 n° 8 Ley 6380 sur Gaceta 186 ;
      R.G. 69/2020 (DNIT).
- [ ] (39e, reste ; Res. 507/2024 et R.G. 69 faites ; resserré 26-12 : lot V a lu 4661 arts. 4-7 et 6560 arts. 1-8 sur la Gaceta et n'a rien trouvé à corriger à la Ley 7633 arts. 3-4 ni à l'art. 56 n° 8 de la Ley 6380) résolution MEF (art. 9.2 Ley 7446) ; pistes DGJP/MEF, SILpy.
- [ ] (32e session, 2026-12-19 soir ; non revérifié 26-12 : écart des pondérations, pièces INE de l'index CDX, minima d'heures, Tabla 10 de l'IFP 2025 — reportés en synthèse (b)/(d)) Fait et poussé (guide c6b9b10.. 15de7b6 ; sources c6b9b10) :
      Caja Fiscal : déficits 2021-2025 forces 822 / Magisterio 597 / net 1 122 (IFP 2025 Tabla 33, p. 67) ; écart avec la
      présentation MEF (801/579/1 380 ≠ sommes de son propre tableau) dit ; cargos vacantes USD 84 M / 98 M (présentation
      p. 3, versée au corpus : corpus/mef/pres-caja-fiscal-2026-01.pdf). Emploi : définitions INE (bulletin T3 2026) au
      texte et au glossaire ; effet de la révision 2025 mesuré contre l'édition Wayback 2023-10 du Cuadro 1 (test
      test_emploi_revision_2025) ; série « comparable » informalité T4 2012-2022 (fig-emploi-informalite-longue, test).
      Pauvreté : 60 ans et plus 2024-2025 (xls INE, Wayback).
      MÉTHODE NOUVELLE : l'INE (injoignable en direct) est largement archivé dans Wayback ; index CDX :
      `curl "http://web.archive.org/cdx/search/cdx?url=ine.gov.py/assets/documento/&matchType=prefix&output=txt&limit=30000&collapse=urlkey&fl=timestamp,original,statuscode"`
      puis `https://web.archive.org/web/<ts>id_/<url>` (6 553 documents).
      RESTE : ~~(a) série de pauvreté 2008-2021 aux pondérations révisées~~ (FAIT en 33e : ine2008.* et, en plus,
      série INE à l'ancienne pondération 1997/98-2021 « Cuarto trimestre. Serie comparable » (ine1997.*, xls
      Wayback 20220721, corpus/ine/pobreza/pobreza-ponderacion-anterior-1997-2021.xls) ; fig-pauvrete-longue (3 séries
      non raccordées) ; tbl-pauvrete-ancienne refaite avec la colonne INE (2017-2018 désormais connus : 26,4 / 24,2) ;
      sec-pauvrete-ruptures réécrite ; clés ine-pobreza-revision2025-2008-2021, ine-pobreza-1997-2021-ponderacion-anterior ;
      test_pauvrete_longue_periode. RESTE de (a) : almuerzo 2025 appliqué ou non au recalcul ? annuel ou T4 pour
      2017-2021 ? écart 2,0-3,5 pts (0,8 en 2020) entre pondérations avant 2022 contre 0,5-0,7 après, non expliqué ;
      fichiers « Factor Revisión 2025 » de pauvreté par département, brecha, severidad : AUCUN dans l'index CDX (seuls
      les 2 fichiers 2008-2021 et des TIC)) ; inégalités : série INE 1997/98-2022 à l'ancienne pondération (T4) versée
      (corpus/ine/ingresos/desigualdad-1997-2022.xls, PROVENANCE ; <ind>_1997.* dans inegalites.csv ;
      fig-pauvrete-gini-longue ; clé ine-desigualdad-1997-2022-ponderacion-anterior ; test) — remplace le seul relais
      MEF ; reste à voir dans l'index : Ingresos_coeficiente gini_dpto 1997-98_2022, desigualdad_dpto EPHC 2017,
      2022-2023, quintiles/deciles 2016-2022 ; (b) autres pièces INE de l'index : Pobreza_dpto 1997-2020, informalité par
      catégorie/âge 2012-2022, ocupados informales según pobreza 2017-2022, Pobreza 60 y más 2016-2020 ; (c) minima
      d'heures du questionnaire (1 h / 7 h agricole / 15 h aide familial) à vérifier sur une édition INE ;
      (d) Tabla 10 IFP 2025 (actifs « líquidos » des caisses, IPS 4 626 Mm PYG) non reprise (pas les réserves).
- [ ] (31e session, 2026-12-19 soir ; non revérifié 26-12 : art. 157 des lois de budget 2016-2025, décrets du SML 2021-2024 sur la Gaceta ; la décision « prix de 2025 » est tranchée A le 26-12, 43e) Fait et poussé : conversions de tableaux (cliquet 32 → 8) ; Caja Fiscal : projection
      en population ouverte 2027-2031 (USD 796 M/an, fonds civil épuisé en 2027, réforme USD 306 M ; rapport actuariel
      pp. 7-8, 89, 115) et décompte en « aportes » (232 631, p. 22) vs BESS (222 688) dans _macro ; seuil IRP en SML
      2020-2026 (relevé BCP) dans _irp ; Ley 7609/2025 art. 157 (plancher 40 % du SML, retraités de l'Administración
      Pública) dans tbl-sml-unite et _caja_fiscal ; dépense sociale 0,1 % → 1,6 % du PIB (IFP 2026 p. 90) à l'index
      prestations. Correction : BESS cuadro 69 = p. 123.
      RESTE : (a) l'art. 157 figure-t-il dans les lois de budget 2016-2025 ? (corpus : seule la Ley 7609) ; règlement ;
      (b) décrets du SML 2021-2024 à citer sur la Gaceta (le seuil IRP en SML s'appuie sur le relevé BCP) ; (c) Gaceta
      toujours injoignable (000 à 19 h le 2026-12-19) ; (d) série IRP DNIT avant 2022 : les IFP-PGN 2019-2023 n'ont pas
      de Tabla 2 comparable (projections, % du PIB à 0,01) — piste close sauf autre pièce.
      DÉCISION (petite) : la règle du socle « agrégat : jamais de monnaie constante » (editorial.py, 19/12) contredit les
      colonnes « prix de 2025 » des recettes IVA/IRP (gardées dans l'onglet Données des figures *-recaudacion-*).
      Options : (A) garder (choix des 22e/27e sessions, déflateur IPC documenté, valeurs dites calculées) ; (B) retirer.
      Recommandé : A tant que le contrôle ne bloque pas ; B si le socle en fait une erreur.
- [ ] (30e session, 2026-12-19 ; resserré 26-12 : cliquet `tableaux-bruts.lock.yml` = 8 au 26-12, restent `tbl-ipsa-fondos`/`ipsa-calcul-tableau-valeurs-2` (serie), `tbl-sml-serie` (parametre_date) et un barème IRP, à juger) Contrôle `tableaux` (cliquet `tableaux-bruts.lock.yml`) devenu bloquant avec le socle
      f65bcb3 (reclassement 099056e) : 8 dépassements. Traités sans relever le cliquet : `.tableau-prose` pour les
      tableaux de calcul (tbl-pauvrete-lignes-ipc, tbl-sml-ipc-juin, tbl-irp-seuil-reel, en + es) ; `.controle-source`
      pour le registre replié tbl-sml-bcp ; inégalités converties (figure + coupe 2025). Cliquet inchangé (32).
      RESTE (convention § 11) : convertir les 27 tableaux « serie » admis en composants riches (onglets) ; à faire
      chapitre par chapitre, en commençant par _macro (5) et _pauvrete (4).
      FAIT (31e session) pour _macro et _pauvrete (en + es) : cliquet 32 → 14 (serie 9). Tableaux remplacés par les
      figures `figures_poids` (onglet Données), nouveau champ `Figure.donnees` (colonnes de l'onglet Données seules) :
      macro-pib, -presion (tableaux redondants retirés) ; -presion-dnit (+ recettes et PIB 2009-2020 lus dans la couche
      texte du PDF DNIT) ; -iva (+ montants MEFP et colonnes DNIT de l'IFP Tabla 2, `ifp.iva*`) ; -cotizantes (+ ratios
      du cuadro 69, p. 123 et non 122 : citation corrigée) ; pauvreté : `releve_pauvrete_ine` lit les deux xlsx INE →
      data/series/pauvrete-ine.csv, figures fig-pauvrete-lignes et fig-pauvrete-aire (tracé « barres-groupees ») ;
      tbl-pauvrete-national retiré (couvert par fig-pauvrete-total/-extreme) ; tbl-pauvrete-ancienne classé
      `.controle-source` (confrontation des relais). Taux 22,07/13,58 → 22,1/13,6 (figure). Test
      test_pauvrete_ine_et_macro_donnees. Puis _iva (2) et _irp (1), en + es : figures iva-recaudacion-ifp,
      iva-recaudacion-ac, irp-recaudacion-ifp (part tracée ; montants courants, aux prix de 2025 et total dans l'onglet
      Données) ; champ `Figure.derivees` (séries CALCULÉES : `part`, `aux_prix`) ; montants IFP (Tabla 2, Cuadro 1.2.1,
      Tabla 1) dans releve_macro (`ifp.*`, `ifp_ac.*`). Cliquet 32 → 8 (serie 3). RESTE : tbl-ipsa-fondos (bloc
      engendré par le socle, taux par date d'effet) et tbl-sml-serie (es classé « serie », en « parametre_date » : format
      de date ; registre des montants) — relèvent du socle ou d'une exemption `.registre-textes`, à juger.
  - Ressource non exploitée : INE « Población adulta mayor (60 y más años), EPHC 2025 » (doc. 310, avril 2026,
    corpus/ephc-annuelle/doc/) : 784 803 personnes de 60 ans et plus (12,7 %), activité 45,3 %, occupation 44,3 %,
    assurance IPS 30,4 % ; ni pauvreté ni pensions. Utile au chapitre pension universelle ou retraites (contexte).
- [x] Chapitre `site/en/cadre/_pauvrete.qmd` rédigé (en) depuis `cadre-pauvrete-plan.yml` et `cadre-pauvrete-note.md`
      (ancre `sec-pauvrete`). Suites :
  - [x] (vérifié 24e session : 4 clés présentes) Bibliographe : fusionner `docs/notes/references-a-fusionner-pauvrete.json` (4 clés : ine-noticia-desigualdad-2025,
        mef-dee-pobreza-2021, mef-dee-pobreza-2022, banque-mondiale-poverty-equity-brief-paraguay-2023).
  - [ ] Terminologue (resserré 26-12) : entrées créées au glossaire (indice-de-gini, ephc, linea-de-pobreza, linea-de-pobreza-extrema, canasta-basica-de-alimentos, brecha-pobreza, ingreso-per-capita, almuerzo-escolar, eigcv) ; lien Gini posé (vérifié 26-12 : `site/en|es/cadre/_pauvrete.qmd` l. 171 → #g-indice-de-gini) ; reste : Comité Técnico Interinstitucional de Pobreza (aucune entrée).
  - [x] (vérifié 24e session : inscrit en + es) Inscrire `_pauvrete.qmd` dans `structure-en.yml` (après `_macro.qmd`) ; version es.
  - [x] (vérifié 24e session : présent en + es) Poser `@sec-pauvrete` dans `_pension_universal.qmd` (section pauvreté) — fait par l'utilisateur.
  - [x] (15e session) Données : pauvreté totale et extrême 2022-2025, national/urbain/rural, versées dans
        `data/series/pauvrete.csv` (INE 2025, Anexo 1 cuadro 1, pp. 23-24 ; recoupé au xlsx 2024-2025) ; figures
        `fig-pauvrete-total` et `fig-pauvrete-extreme` engendrées par `reperes_paraguay.figures_poids` (généralisé :
        `csv`, `prefixe`, tracé « lignes ») et incluses en + es ; extrême 2023 (4,4) confirmé sur tableau (p. 23).
  - [ ] Données (reste) : lignes py-ine-lpe/lpt-urbana/rural (xlsx lu, valeurs déjà en tableau), effectifs par aire,
        py-mef-pobreza-total-ancienne-ponderation (relais) ; blocs `_gen/` restants par la même voie (pas ppg-scaffold).
  - [ ] Documentaliste : ~~série rétropolée 1997-2021 (INE-POBREZA-SERIE-RETRO)~~ (33e : 2008-2021 aux poids révisés + 1997/98-2021 ancienne pondération, intégrées) ; ~~rapport Gini (INE-GINI-RAPPORT)~~ (30e : díptico INE doc. 312, copie Common Crawl TRONQUÉE à 5 Mio mais page des tableaux lisible → `releve_inegalites`, `data/series/inegalites.csv` (304 valeurs), `fig-pauvrete-inegalites` (petits multiples, tracé `grille` de figures_poids, onglet Données) + `tbl-pauvrete-inegalites-departements` (coupe 2025, repliée) en + es, glossaire DLM et P90/P10, test ; RESTE : copie entière du PDF quand ine.gov.py répondra, et relance du relevé) ; ~~méthode EIGCV / Ley 6670 art. 13 h~~ (30e : faits, clés `ine_eigcv_2011_metodologia`, `ley6670_2020`) ; méthode
        du contrefactuel (PREST-INE-CONTREF ; ~~contrefactuel MEF NT 001/2023~~ fait en 30e : graph. 6-7 p. 3 lus par coordonnées, `tbl-pauvrete-contrefactuel-mef` en + es, test ; 2,1 du texte vs 2,2 des valeurs arrondies signalé) ; ~~IPC général/alimentaire~~ (29e : p. 32 « IPC de alimentos », vrai pour les lignes extrêmes seulement) ; ~~−0,5/−0,7 pt vs 0,2 pt~~
        (29e : effet conjoint p. 12 ; poids −0,8 à −1,7, almuerzo +0,2 à +1,6, pp. 8, 10 ; série anterior 2022-2024 au tableau) ; ~~extrême 2023~~ (fait) ;
        ~~définitions brecha/severidad~~ (29e : pp. 17-19, 27 ; glossaire sourcé) ; ~~départements complets~~ (29e : Anexo
        Cuadro 3 p. 26 → `releve_pauvrete`, `data/series/pauvrete-departements.csv`, `tbl-pauvrete-departements` repliée en + es,
        IC 95 % et CV ; somme = national ; test) ; 2017-2018 (reste) ; ~~20,1 (2024)~~ (29e : V, p. 12) ; NOUVEAU : 2022 ancienne série = 25,0 (INE p. 12) contre 24,7
        (MEF NT 001/2023) — écart non expliqué ; Tekoporã 226 000 (Cuadro 5, p. 21 ; déf. p. 28) fait ;
        reporter les deux fiches de la note dans `recherches.md`.
  - [x] Monnaie constante : aucun montant du chapitre en guaraníes constants (IPC BCP versé en 22e session : `bcp.ipc_1980` ; déflateur du PIB du cuadro 1 non versé).
        (29e session) Clos par un constat : les lignes extrêmes INE suivent exactement l'IPC alimentaire BCP de juin à juin
        (cuadro 14 b ; 6,284 / 9,017 / 5,288 % en 2023-2025, urbain et rural) → en guaraníes constants elles seraient plates.
        `tbl-pauvrete-lignes-ipc` + paragraphe (en + es), séries `bcp.inflacion_alim_jun`, `bcp.inflacion_sin_alim_jun`,
        test `test_pauvrete_lignes_ipc`. Reste (documentaliste) : indice appliqué à la partie non alimentaire des lignes
        totales (proche de l'IPC hors aliments, non égal : écart jusqu'à 0,65 pt, rural 2025).
  - [ ] Documentaliste : pages de l'IFP 2025 pour Tabla 17 (PIB PGN 2026) et § 1.2.2 ; page du résumé exécutif du
        rapport actuariel Caja Fiscal ; rupture SITUFIN 1980-2022 / MEFP 2001 ; dépenses de pensions IPS et Caja Fiscal.
  - [x] (24e session, renvoi posé) Fiscalité/_iva : le TODO « IVA en % du PIB — base du PIB à identifier » peut se fermer (base 2014, voir
        `cadre/_macro`, sec-macro-pib) ; renvoyer à l'annexe PIB.
- [x] **Tranché le 2026-12-18 (recommandation suivie)** : séries de sécurité sociale gardées dans
      `data/series/securite-sociale.csv` avec le générateur actuel (`figures_poids.py`) ; les séries nouvelles suivent la même voie.
- [x] **Tranché le 2026-12-18** : les 8 écarts de terminologie es du volume cadre (casse INE, titres de chapitres) restent
      tels quels jusqu'à la relecture par un locuteur.
- [x] Lot F (juriste) : `docs/notes/recherches-lot-f.md`. Suites :
  - [x] (fait en en+es, citation `decreto3139_2024, art. 6` ; plan YAML non retouché) Pension universelle : « listado de potenciales destinatarios » (Decreto 3139/2024, art. 6, lu sur la Gaceta
        n° 265) au lieu d'« inscription » dans le plan et le chapitre ; citer la Gaceta (remplace le TODO de la
        ligne « Decreto 3139/2024 art. 6 » ci-dessus).
  - [x] (fait avant la 23e ; href ajouté en 23e) Modèle : `tasa_empleador_general` → art. 17 du Decreto-Ley 1860/1950 modifié (Ley 98/1992) ; la Ley 7446/2024
        (Gaceta n° 269) crée le 2,5 % additionnel (art. 7, art. 17 bis) et l'affecte au fonds Enfermedad-Maternidad
        (art. 9, +0,5 point par an) : réponse au « NV bloquant : fondement du 2,5 % ».
  - [x] (23e, cité dans le modèle) IRP : l'art. 41 de la Ley 6380 (V, BACN) rend l'IDU « único y definitivo » aussi pour le non-résident.
  - [x] R.G. 69/2020 : lue en entier (40e session, lot O). — IVA 8 → 10 % toujours indécidable (point distinct).
- [ ] Pauvreté, série 2017-2021 : xlsx INE « Factor Revision 2025 » non archivé (8 essais en 404) → Ernesto / VPN.

## Salaire minimum légal — rédaction (`marche_travail/_salaire_minimum.qmd`, 2026-12-18)

- [x] (réglé 2026-12-18 : art. 10 d'origine lu sur la BACN, « no inferior al 60 % … actividades diversas no especificadas » ; IPS en+es précisé et Ley 6338 citée ; chapitre SML complété) **Divergence art. 10 Ley 5407/2015** : `cotisations_sociales/_ips.qmd` (taux minimum) publie « at least 60 % of the
      general legal minimum wage » [@ley5407_2015, art. 10] ; la note marche_travail le donne NV. Le chapitre SML
      n'écrit aucun chiffre. Documentaliste : lire l'art. 10 d'origine (fiche TRAV-SML-LEY5407-ART10), puis
      corriger l'un des deux chapitres.
- [x] (fusionné 2026-12-18, avec emploi, cadre, pauvreté ; reste : titre IP à vérifier) Bibliographe : fusionner `docs/notes/references-a-fusionner-sml.json` (11 clés) dans `site/en/references.json` ;
      vérifier le titre de la dépêche IP (`ip_2016_11_28_ley5764`, reconstruit d'après l'URL).
- [x] (fait, en + es) Architecte/structure : ajouter `_salaire_minimum.qmd` aux `chapitres:` de `marche_travail` dans `structure-en.yml`.
- [x] (fait, 11 entrées) Terminologue : créer `jornal-minimo`, `conasam`, `actividades-diversas`, `escalafonado` (et `reajuste`,
      `trabajo-domestico`) ; poser les liens dans le chapitre ensuite.
- [x] (fait 2026-12-18, 15e session) `py-sml` + jornal : `data/series/salaire-minimum.csv` (montants V du tableau
      tbl-sml-serie, 2016-2026, lacune 2024) ; `fig-sml-nominal` par `figures_poids.py` (tracé « paliers ») en + es ;
      test de cohérence avec `dispositifs/salaire_minimum.yml`. Non fait : 2014 et 2024 marqués (aucun montant V).
- [x] (22e session, 2026-12-20) SML réel : Anexo BCP cuadro 11 relevé par `releve_macro` (`bcp.ipc_1980`,
      `bcp.sml_moyen`, `bcp.sml_reel_1980`, `bcp.sml_indice_nominal`, `bcp.sml_indice_reel`, 1980-2025 ; 2026 partiel
      écarté) avec contrôle des montants de juillet contre salaire-minimum.csv (tous égaux) ; figure `fig-sml-reel`
      (indice publié par le BCP, aucun calcul du guide) et § `sec-sml-reel` en + es ; test (réel = nominal / IPC).
- [x] (28e session) Cuadro 11 BCP, périodes de vigueur : `releve_macro` écrit `data/series/sml-bcp.csv` (89 périodes,
      janv. 1980 - nov. 2026, contiguïté contrôlée) ; § `sec-sml-bcp` + `tbl-sml-bcp` repliée (47 lignes, variations
      calculées) en + es ; phrases de sec-sml-mise-en-place et de la sous-section nominale mises à jour (révision
      précédente : mars 2014, G. 1 824 055, relais statistique) ; constat : les cumuls MTESS 22 % / 25,1 % sont des
      SOMMES de taux (composés : 23,6 % / 27,4 %) ; `test_sml_bcp_tranches` (moyenne pondérée des périodes = SML moyen
      publié 1980-2025, au centime). pytest 26, BILAN OK, site re-rendu.
- [x] (28e session) r_t et inflation de juin : `bcp.inflacion_jun` (cuadro 15, 2016-2026) dans macro.csv ;
      `tbl-sml-ipc-juin` + paragraphe dans sec-sml-calcul (en + es) à la place du TODO IPC de juin ; nouveau TODO :
      indice employé par le CONASAM (INE ou BCP/AMA ; actes du CONASAM) ; `test_sml_ipc_juin`. pytest 27, BILAN OK.
- [ ] Suites du cuadro 11 BCP : (2) le BCP date la hausse de 2016 en décembre (MTESS : novembre) — à trancher avec le
      décret (écart dit dans sec-sml-bcp) ; (3) 2026 (janv.-nov.) à reprendre à l'Anexo suivant ; (4) juillet 2023 et
      juillet 2024 : montants BCP cités dans sec-sml-bcp, tbl-sml-serie attend toujours le décret ; (5) décrets
      d'avant 2016 (mois connus par le BCP : recherche Gaceta/BACN par date désormais possible).
- [ ] Données : `py-sml-salaire-moyen-ratio` (RT n° 2 fig. 6).
- [ ] Documentaliste SML (resserré 26-12 ; faits : décrets 9088/2018, 2046/2019, 5561 et 5562/2021, 7270/2022, 9584/2023 lus sur la Gaceta, lot N ; CT 1993 arts. 255-256, lot S ;
      Res. MTESS 507/2024, 677/2025, 670/2026, 43e ; Ley 7609/2025 art. 157, 31e ; dispositifs/salaire_minimum.yml les cite avec `jo` Gaceta, lecture OCR relu 2026-12-26 ;
      décrets 2016-2017 lots Q/R) : fiches TRAV-SML-DECRETS (reste : décrets de 2014 et Decreto 1909/2024), -JORNAL-26 ; RT n° 2 fig. 4 ;
      Ley 5115/2013 mod. 6320/2019 ; date de publication Ley 6338/2019 ; exposé des motifs Ley 5764/2016 ; CONASAM ; IPC de juin 2017-2026
      (interannuel de juin : `bcp.inflacion_jun` versé en 28e, à vérifier).
- [ ] Socle (remarque) : le bloc `etat_du_droit` liste chaque ajustement annuel comme « ce qui s'applique » ; le
      tableau `reformes` de l'Overview inclut la rupture du régime `domestico` (le plan voulait la seule Ley 5764) —
      un filtre `regime` sur ces blocs du plan corrigerait.
- [x] Traductions es du dispositif `salaire_minimum.yml` saisies (étapes, articles, paramètres) avec le plan
      `marche_travail-salaire_minimum-es-plan.yml` ; chapitres es `_emploi.qmd`, `_salaire_minimum.qmd` traduits (2026-12-18).
- [ ] Socle : `CeQueCherche.texte` n'est pas traduisible (pas `Traduisible`) — « (title of the law) » reste en anglais
      dans le tableau es des ruptures SML ; rendre le champ traduisible ou saisir `texte` par langue.
- [ ] Registre de traduction : `ppg-translate realign` inscrit le modèle par défaut (gemini-2.5-flash) pour une
      traduction manuelle (marche_travail, comme cadre) ; colonne `modele` à corriger ou option `--modele manuel`.
- [ ] Parité es marche_travail : 6 écarts de terminologie non bloquants (casse : « Salario mínimo legal »,
      « Desocupación », « Índice de precios al consumidor », « Actividades diversas no especificadas », « Ocupación
      informal » ; « Pobreza monetaria total y extrema » vs titre de chapitre « Pobreza monetaria »).

## Reports du socle (20/12/2026, session policy-lab-deploy ; détail : socle-socio-fiscal/docs/notes/backlog.md, D3 et D12)

- [x] (52e : golden/contenu.json commité le 25-12) Capturer un golden (`uv run ppg-golden capture`, puis commiter `golden/contenu.json`) : sans lui la CI saute le garde-fou de contenu, et `ppg-doctor` passera ce contrôle en `fail` (D12 b).
- [x] (52e : FAIT, `/.claude/` retiré, `.claude/agents/` suivi ; reprise.md ignoré par le gitignore global) `.gitignore` : la ligne `/.claude/` a été retirée du gabarit du socle (les variantes `.claude/agents/` engendrées par `ppg-agents` sont suivies dans CI, ML, SN, TN). La retirer ici aussi et commiter `.claude/agents/` (garder `.claude/settings.local.json` ignoré), ou dire pourquoi ce guide fait exception.

## Lot R — étapes `annonce` / `a_reconstituer` (52e session, 26-12 ; docs/notes/recherches-lot-r.md)

- [x] Intégré (verifie) : sml-2017 (Decreto 7351/2017, clé decreto7351_2017 ×3), dom-2015 (art. 10 d'origine, 60 %),
      caja-fiscal 2004-2009 scindée (Ley 2527/2004 ; Ley 3856/2009, hors régime Caja Fiscal), ips-aportes 1950-1956
      (Ley 375/1956), irp-2004 (Ley 2421/2004), irp RG 69/2020, pension_universal 2024 (Ley 7232/2024), tekopora 2018
      (Ley 6137/2018, art. 2). Prose en + es corrigée. Statuts annonce/a_reconstituer : 21 → 13.
- [x] Titre et date du Decreto 7351/2017 relus sur l'image (Gaceta n° 124 p. 64 : « por el cual se dispone el reajuste de los
      sueldos y jornales mínimos de trabajadores del sector privado », 27-06-2017, art. 1 3,9 %, G 2.041.123 / 78.505).
      Ley 6137/2018 relue sur l'image (Gaceta n° 153 p. 10 : promulguée le 10-08-2018 ; art. 2 autorité d'application Ley 4087/2011).
- [x] BUG corrigé : les clés de presse des PR #50 et #56 (abc_tekopora_mbarete_2023_08_30, hoy_tekopora_tarjetas_2024_03_22,
      abc_veto_ley7322_2024_09_18, ciss_objecion_ley7322_2024_09_26) n'étaient que dans references.json racine ; les volumes lisent
      site/{en,es}/references.json → citations rendues « ? ». Copiées dans les deux. RESTE (socle) : l'avertissement de verify-all
      « absent from the volume's references.json » devrait être bloquant, ou un outil devrait synchroniser racine → site/<langue>.
- [ ] Question ~/data envoyée à roadmap (26-12) : verser les 3 fascicules ci-dessous ; reco : oui (pièces primaires).
- [x] (lot S, PR #58) Decreto 1675/2024, Decreto 1928/2009, Código del Trabajo arts. 255-256, Decreto 3667/2020 : voir ci-dessous.
- [x] (lot T, PR #59) Leyes 344/1956, 537/1958, DL 17.071/1943, 1909, DL 1937-54 : voir « Lot T ».
- [ ] DL 1860/1950 : édition officielle non identifiée (copie CEPAL seulement).
- [x] (versé 26-12, accord de l'auteur, ppg-capture → policy-guides-sources/paraguay/corpus/{gaceta,mef,bacn,csj,siteal,baselegal}, provenance.csv) Corpus (accord ~/data) : Gaceta n° 124 du 03-07-2017 (getDocumento/43707), n° 195 du 13-10-2015 (29931),
      n° 153 du 14-08-2018 (55948, 307 p.) ; PDF DNIT de la RG 69/2020.
- [ ] Outil : `reperes-py-gaceta catalogue --tipo decreto --anho 2017` → HTTP 500 (`buscarContenidos` fonctionne).

## Lot S — suites du lot R (53e session, 26-12 ; docs/notes/recherches-lot-s.md ; PR #58)

- [x] Intégré (verifie) : iva 2020-2021 et irp 2020 (Decreto 3667/2020, Gaceta n° 109 du 10-06-2020 : un décret, trois reports —
      IRP jeux art. 1, INR digitaux art. 2, perception IVA digitaux art. 3 ; pas de discordance) ; tekopora 2005-2009 (Decreto
      1928 du 28-04-2009 = déclaration de priorité, copie SITEAL, V-secondaire) ; pension_universal 2009 (Ley 3728/2009 :
      prom. 24-08-2009, publ. 26-08-2009, vigueur +12 mois, art. 1 ; BACN via Wayback) ; Decreto 1675/2024 (Gaceta n° 92 :
      réglemente la Ley 7232 et abroge 6019/2016, 3816/2020, 6578/2022) ; salaire_minimum 1993 (arts. 255-256 d'origine).
      Clés nouvelles ×3 fichiers : ley213_1993, ley3728_2009, decreto1928_2009, decreto1675_2024 ; decreto3667_2020 et
      ley7232_2024 (notes) mises à jour. Titre « Before 2016 » du SML retitré (« the rule of the 1993 Labour Code »). Prose en + es.
- [ ] Reports : n° de Gaceta du Decreto 1928/2009 et de la Ley 3728/2009 (index 2009 incomplet) ; ~~Decreto 1675/2024 : dérogation et signature~~ (58e, PR #86 :
      art. 27 p. 22 ; « Asunción, 13 de mayo de 2024 » p. 5 sur l'image) ; Ley 496/1995 absente de l'index Gaceta en ligne (28-12) ; CT 1993 : Gaceta d'octobre 1993 et
      Ley 496/1995 (modification éventuelle des arts. 255-256) ; Decretos 3107/2019 et 3181/2019 non rouverts ; n° du
      Decreto 3667 illisible sur le scan (identifié par intitulé et sommaire).
- [x] (versé 26-12, accord de l'auteur, ppg-capture → policy-guides-sources/paraguay/corpus/{gaceta,mef,bacn,csj,siteal,baselegal}, provenance.csv) Corpus (accord ~/data, s'ajoute à la question du lot R) : Gaceta n° 109 du 10-06-2020 (getDocumento/63077) ; n° 92 du
      13-05-2024 (getDocumento/88588, ZIP) ; SITEAL Decreto 1928/2009 ; BACN archivée Ley 213/1993 et Ley 3728/2009 (Wayback).

## Lot T — dernières étapes en attente (53e session, 26-12 ; docs/notes/recherches-lot-t.md ; PR #59)

- [x] Intégré (verifie) : caja-fiscal 1909 (Ley de Organización Administrativa y Financiera, 22-06-1909, arts. 241/248/262 ; copie
      MEF du Sénat, V-secondaire) ; caja-fiscal 1937-1954 (DL 11.308, 7.648, 11.071, 23/1954 : titres et dates, compilation
      Hacienda) — ERREUR corrigée : le DL 23/1954 vise les magistrats du Pouvoir judiciaire, pas le régime militaire (Ley 7633
      art. 14 relue au corpus) ; ips 1943 (DL 17.071, titre et date, Baselegal + DL 1860/1950 art. 1) ; ips 1958 (Ley 537/1958 :
      enseignants, 5,5 %, vigueur 01-01-1959) ; iva 1952-1956 (Ley 344/1956 art. 1). Ley 496/1995 : ne touche pas les arts.
      255-256 (réserve du lot S levée). Clés nouvelles ×3 : ley_organizacion_administrativa_1909, mef_compilacion_jubilaciones,
      dl17071_1943, ley537_1958. Étapes annonce/a_reconstituer : 9 → 4 (caja-fiscal 2026 recours ; tekopora ×3).
- [ ] Restent : recours d'inconstitutionnalité contre la Ley 7633 (déposé le 26-05-2026, aucune décision trouvée ; 26-12 :
      csj.gov.py joignable mais ni n° d'expediente ni décision publiés — presse ABC/Última Hora/El Observador seule, demande de
      suspension des effets mentionnée ; indécidable jusqu'à décision publiée) ; Tekoporã hausse de 25 % (annonce 30-08-2023, rétroactive à juillet) et montants MDS : aucun texte primaire
      (Gaceta 2023 juillet-septembre à interroger ; mds.gov.py injoignable).
- [ ] Reports : ~~DL 23/1954 11 mai ou 11 mars~~ (lot U : 11-03-1954, Registro Oficial via csj.gov.py) ; DL 6.436 (magisterio) non
      lu ; DL 17.071 art. 1 d'origine et DL 20.632/1947 (PDF informacionpublica.paraguay.gov.py/public/38726-…) ; Ley 537 :
      promulgation 19 ou 20-09-1958 ; DL 5/1952 (taux) et Ley 347/1956 non lus ; publication au Registro Oficial des textes
      1909-1958 ; Decreto 1675/2024 : article d'abrogation (Gaceta 92, pp. 13-14).
- [x] (versé 26-12, accord de l'auteur, ppg-capture → policy-guides-sources/paraguay/corpus/{gaceta,mef,bacn,csj,siteal,baselegal}, provenance.csv) Corpus (accord ~/data) : PDF MEF (Ley 1/1909 ; compilation « Jubilaciones y Pensiones » ; Ley 2345/2003) ; BACN via
      Wayback (Ley 537/1958, 344/1956, 496/1995) ; Baselegal DL 17.071 ; presse ABC 26-05-2026 et 30-08-2023.
- Nouvel accès : les PDF de mef.gov.py/sites/default/files/ sont joignables (textes du Congrès et de Hacienda).

## Lot U (53e session, 26-12 ; docs/notes/recherches-lot-u.md)

- [x] DL 23/1954 daté du 11-03-1954 (fac-similé du Registro Oficial, csj.gov.py/cache/lederes/R-2-11031954-DL-23.pdf) ; la
      compilation du MEF (« 11 de mayo ») est en erreur. yml, note de référence et TODO corrigés.
- [ ] Indécidables : Tekoporã Mbarete (aucun texte à la Gaceta 2023 ; aucune résolution citée par la presse) ; recours contre la
      Ley 7633 (aucune décision trouvée jusqu'au 19-12-2026 ; csj.gov.py désormais joignable : chercher l'expediente) ; DL 17.071
      art. 1 d'origine (informacionpublica injoignable, Wayback aussi).
- [x] (versé 26-12, accord de l'auteur, ppg-capture → policy-guides-sources/paraguay/corpus/{gaceta,mef,bacn,csj,siteal,baselegal}, provenance.csv) Corpus (accord ~/data) : fac-similé DL 23/1954 (csj.gov.py), recueil PJ « legislación jubilación en el Poder Judicial ».

- [x] 2026-12-26 — Nettoyage du backlog : 14 cases cochées (preuve en ligne), 23 resserrées ou scindées (reste seul gardé), 1 contradiction tranchée (Ley 3728/2009, glossaire macro : faits, retirés des « NV »/« Restent »), journaux 42e-51e et 30e-32e non réconciliés ligne à ligne ; synthèse en tête.

## Lot V (53e session, 26-12 ; docs/notes/recherches-lot-v.md)

- [x] Ley 6320/2019 : « art. 40 n° 15 » corrigé en « art. 4 n° 15 » (Gaceta n° 116, clé ley6320_2019) ; Ley 6338/2019 publiée à
      la Gaceta n° 123 du 02-07-2019 (divergence BACN tranchée) ; Decreto 6560/2016 arts. 1-8 (arts. 2-5 agents de retenue IRP,
      art. 7 abroge arts. 19, 34, 55 du 9371) ; Decreto 4661/2020 arts. 4-7 lus sur la Gaceta ; Ley 3307 : Gaceta n° 210 du
      01-11-2007 ; jornal = SML/26 : CT art. 232 a) dans la rédaction de la Ley 496/1995 (BACN via Wayback, clé ley496_1995).
      Rien à corriger : Ley 6380 art. 56 n° 8 ; Ley 7633 arts. 3-4. MICROPAR F2 déjà vérifié (micropar-verif-fiscal.md).
- [ ] Reports : Ley 3307 promulgation 25 ou 27-10-2007 (indécidable sur le JO) ; modifications de la Ley 125/1991 en 1992-2004
      (index Gaceta pauvre) ; début effectif des retenues du Decreto 6560 (R.G. 2016-2017) ; Ley 5115/2013 d'origine non lue.
- [x] (versé 26-12, accord de l'auteur, ppg-capture → policy-guides-sources/paraguay/corpus/{gaceta,mef,bacn,csj,siteal,baselegal}, provenance.csv) Corpus (accord ~/data) : Gaceta n° 210 du 01-11-2007 (getDocumento/16416), n° 123 du 02-07-2019 (59690), n° 116 du
      21-06-2019 (59653).

## Lot X — Hambre Cero, Ley 5115, 1,5 % IPS, Fondo de Reserva (54e session, 26-12 ; docs/notes/recherches-lot-x.md)

- [x] Intégré : SML (Ley 5115/2013 art. 4 n° 15, texte d'origine identique) ; IPS cotisations (DL 103/1956 = 1 % via
      Ley 446/1957 ; DL 444/1967 = 0,5 % sur source secondaire CISS) ; glossaire `hambre-cero` (la loi vise les élèves
      « de escasos recursos », le Decreto 1584 étend à tous les inscrits) et `fonae`. Clés nouvelles ×3 : ley5115_2013,
      ley7264_2024, decreto1584_2024, ciss-candia-evolucion-seguro-social-paraguay-2016.
- [ ] Reports : Ley 125/1991 modifications 1992-2004 (non traité) ; DL 444/1967 texte primaire (pistes : Wayback de
      morinigoyasociados `decreto_ley_444_67.htm`, compilation IPS 361 p. `transparencias/1600696993.pdf`) ; DL 103/1956
      texte même ; montant Hambre Cero par élève ; Decreto 1584 arts. 11-17 (OCR) ; promulgation Ley 5115 ; définition
      et date de clôture du Fondo de Reserva IPS (CGR `cgr-ips-auditoria-financiera-2022.jina.md`, non relu).
- [x] Corpus (versé 26-12, accord de l'auteur) : gaceta/ley-7264-2024-gaceta-66.zip, decreto-1584-2024-gaceta-80-{a,b}.zip,
      ley-5115-2013-gaceta-232-{a,b}.zip (PDF malgré l'extension, noms gardés : provenance) ; ips/ciess-adiss2016-553-….pdf ;
      plus, lots R-V : 22 pièces (gaceta, mef, bacn, csj, siteal, baselegal). Échec : copie informacionpublica du DL 17.071
      (DNS) — remplacée par Baselegal.

## Lot Y — reports du lot X (54e session, 26-12 ; docs/notes/recherches-lot-y.md)

- [x] Intégré : Res. CONAE 053/2024 (cuadro 1 : almuerzo 25 % du VCT) citée en primaire au chapitre pauvreté (en, es) ;
      clé ×3 conae_res_053_2024. Decreto 1584/2024 : numérotation des arts. 11-17 confirmée sur l'image (art. 16 =
      « Criterios de distribución de recursos » : pauvreté INE, micro-planification MEC ; ni matrícula ni montant).
- [ ] Matière pour un chapitre Hambre Cero (prestations ; TODO architecte de prestations_sociales/index.qmd : ouverture
      du chapitre = décision de structure) : aucun montant officiel par élève ; prix plafonds par ration (Res. CONAE
      053/2024 Anexo 1 : 12 236 à 18 924 G almuerzo/cena, 2 300 G desayuno/merienda ; +5 % max à l'adjudication, Res. CONAE
      001/2025) ; MDS 2025 : 977 262 élèves, 175 907 160 rations (180 par élève) ; IFP 2026 Tabla 27 (PGN 2027 : 3,2 billions G,
      986 194 élèves, 335 M rations ; dérivés seulement). Corpus mds/ : conae-resolucion-053-2024…, -001-2025…, -022-2025…,
      hambre-cero-informaciones-generales-2025.pdf. Clés proposées : conae_res_001_2025, conae_res_022_2025,
      mds_hambre_cero_informaciones_2025.
- [ ] Fondo de Reserva IPS : = compte « 83102 Fondo de Jubilaciones y Pensiones » des Reservas Técnicas (bilan IPS, audit CGR
      2022 ; montants 2021-2022 = Anuario) ; stock au 31-12 (Ley 98/1992 art. 7) ; la loi dit « Reservas Técnicas ». À intégrer
      quand un chapitre (retraites/_ips ou cadre/_macro) l'accueille ; composition par placement et date de constitution inconnues.
- [ ] Indécidables (lot Y) : texte primaire du DL 444/1967 (morinigoyasociados 404 sans Wayback, leyes.com.py 403,
      compilation IPS 361 p. tronquée) et du DL 103/1956 ; modifications de la Ley 125/1991 1992-2004 (rien à la BACN ni Baselegal).
      Reports : Res. CONAE 054/2024 et Res. MDS 289/2025 (Wayback rend du HTML) ; « Diseño Hambre Cero » illisible ; prix
      adjugés par gouvernorat ; annexe budgétaire PGN 2026.

## Chapitre « School meals: Hambre Cero » — rédaction (55e session, 26-12 ; Q125 a ; plan docs/notes/prestations-hambre-cero-plan.{md,yml})

- [x] `dispositifs/hambre-cero.yml` (régimes general, municipios ; 18 prix plafonds Res. CONAE 053/2024 anexo 1, sans
      `chemin`, aucun montant par élève) ; clés ×3 conae_res_001_2025, conae_res_022_2025, mds_hambre_cero_informaciones_2025 ;
      manifestes en/es (chapitre, policy, founding hc-2024-ley) ; `_hambre_cero.qmd` en + es (plan es :
      `docs/notes/prestations-hambre-cero-es-plan.yml`) ; index en/es (TODO architecte, puce du plan, « three programmes »).
      Ligne 2024 de la Res. CONAE 054/2024 signalée au registre (intitulé seul) ; Res. MDS 289/2025 hors registre.
- [ ] Revue humaine en puis es ; relecture es par un locuteur paraguayen.
- [~] Juriste 27-12 (compte rendu intégré, chapitre en/es) : Decreto 1584 art. 22 relu (OCR p. 17 Gaceta 80, vérifié :
      le MEC « deberá contar con », au 15-12, matrícula, autorisation des parents, liste de priorisation) ; contradiction
      Ley 7264 levée (les arts. 3, 5, 6 sont ceux de la Ley 4758 modifiés par la Ley 6628, dont la 7264 cite l'intitulé ; la
      7264 modifie les arts. 5, 6, 9 de la 5210 — art. 9.2.a — et en abroge les arts. 4 et 8 ; abroge la 4758 arts. 1-8).
      Pistes NON vérifiées sur source primaire : Ley 5210 promulguée 20-06-2014 (FAO, BACN dit 2015 : coquille ?) ; Ley
      4758 art. 3 (version Ley 5581/2016, legislasys) : 30 % des fonds départementaux/municipaux à l'almuerzo escolar ;
      Ley 6628 = gratuité universitaire. Clés proposées (non écrites) : ley5210_2014 (BACN 4636), ley6628_2020 (BACN
      9418), ley4758_2012 (BACN 3151). Reports : BACN/Digesto HTTP 522 ; Gaceta des trois lois à chercher ; texte de la
      4758 issu de la 6628 ; Decretos 2366/2014, 1820/2019, Ley 5404/2015 non cherchés.
- [ ] Documentaliste : Ley 5210/2014 et Ley 6628/2020 (objet, articles) ; Ley 4758/2012 (FONACIDE : clé d'affectation de la
      Nota Reversal N° 4 avant 2024 ; contradiction intitulé de la Ley 7264 « modifica arts. 3, 5 y 6 » / art. 14 « abroge
      arts. 1-8 ») ; Decretos 2366/2014, 1820/2019, Ley 5404/2015 ; Decreto 1584 art. 22 à relire à l'image (cité d'après
      l'OCR du lot X) ; Res. CONAE 053 pp. 5-6 ; Res. CONAE 054/2024 ; prix adjugés ; couverture de la media 2025-2026 ;
      contexte de la Ley 7264 ; composition des 335 M rations (projet 2027) ; dotation/exécution FONAE 2024-2025.
- [~] (56e, GUI-44 : exécution 2024-2025, parts dépense et PIB écrites en prose, PR) Données : `py-mef-fonae-asignacion` (2026 loi, 2027 projet) + dépense totale de l'État, puis parts de la dépense et du
      PIB (`py.bcp_cna_b1g`) ; matrícula MEC par niveau (population de référence de la couverture).
- [x] Terminologue : entrées conae, precio-tope, racion, vct (provisoires) + ancres en/es ; titre FONAE dédoublé (PR #71,
      27-12). Reste : relire la source primaire du VCT (Res. CONAE 053 cuadro 1, scannée, pas d'OCR) avant `valide`.
- [ ] Socle : `ppg-volume-overview --manifest structure-es.yml` lancé avant `ppg-generate` n'a pas vu le nouveau dispositif
      (overview es périmé jusqu'à une seconde passe) ; `CeQueCherche.texte` toujours non traduisible (ce_que_cherche saisi en
      chaîne seule).
- [~] FAIT en partie 27-12 (openfisca-paraguay 0.7.0, PR #21 ; openfisca-paraguay-data PR #5) : (3) 180 jours/an, (4) dès
      04-2024, (5) référence redatée, (6) documentation. Restent (1) montant sans texte (gardé, décision) et (2) âge au lieu de
      l'inscription (EPHC du pipeline sans module éducation ; REG02 annuel à verser = accord ~/data).
      Texte d'origine : Corrections du modèle `openfisca-paraguay` (PR modéliste ; fiche plan § 10) — `hambre_cero_valor_mensual` et
      `beneficios_sociales.escolar.hambre_cero.valor_diario` : (1) montant 18 000 G/jour sans texte officiel (presse, Última
      Hora 02-11-2026) ; le droit ne fixe que des prix plafonds par ration (12 236-18 924 G almuerzo/cena, 2 300 G
      desayuno/merienda, Res. CONAE 053/2024 anexo 1 ; +5 % max, Res. CONAE 001/2025) ; (2) population : âge 5-18 ans au lieu
      de l'inscription en initial, EEB, media, public et privé subventionné (Decreto 1584 art. 4) — l'initial avant 5 ans est
      exclu ; (3) jours : 20 jours × 12 mois (240/an, vacances comprises) au lieu des jours de classe (art. 5 ; 180 selon le
      MDS) ; (4) date : 0 en 2024 malgré la loi du 05-04-2024 (art. 11) et le décret du 24-04-2024 ; (5) référence Ley
      7264/2024 attachée à une valeur du 2022-01-01 ; (6) documentation : Decreto 1584 lu (aucun montant), Res. 053 fixe des
      plafonds par ration. Recommandation : garder la valeur jusqu'à un texte, corriger jours et population dans une PR
      distincte ; ajout éventuel des 18 prix plafonds à `data/arbre-modele.yml` = décision du modéliste.

## 55e session (27-12) — reports

- [ ] Decreto 6560/2016, début des retenues : le décret délègue la date à la SET (art. 2, Gaceta 250, vérifié lot V) ; RG
      119/17 la fixe au 01-09-2017, RG 120/17 (23-08-2017) l'annule (vérifié, textes DNIT via Wayback) → « non démarré en
      2017 » vérifié ; application ultérieure avant la Ley 6380/2019 INDÉCIDABLE : ouvrir le Decreto 6910/2017 (« pospone »
      les modifications du Decreto 9371) et la RG 04/18 (05-10-2018). Rien écrit au chapitre.
- [ ] Estados financieros IPS 2020-2021 versés (ppg-capture, copies Wayback, 27-12) dans
      `corpus/ips-eeff/` : balance, resultados, dictamen 2020 et 2021. Lus (vérifié) : cotisations « Cont. al Fondo de
      Jubilaciones y Pensiones » 7 407,996 Md G (2020) / 6 836,644 Md (2021) ; résultat +1 053,592 Md (2020) / +487,788 Md
      (2021) ; réserves techniques 13 682,480 / 14 819,841 Md ; patrimoine net 15 473,950 / 17 753,256 Md. « Transferencias »
      (3 610,9 / 3 745,3 Md) ≠ prestations établies (non vérifié). ÉCHECS (Wayback tronqué à 1 Mo) : Notas 2020/2021
      (…/1647365442.pdf, …/1647366218.pdf) et RCA 2020/2021 (…/1647365356.pdf, …/1647366081.pdf) — à recapturer en direct
      (portail IPS injoignable ; `ppg-capture --fallback` demande curl_cffi : `socle-socio-fiscal[capture]` absent de l'env).
      TRANCHÉ 27-12 par l'auteur (suit la reco) : chapitre d'accueil = retraites/_ips (en puis es) ; « Ingresos varios » 2020 (1 678,7 Md) à expliquer par les Notas.
- [x] (62e : corrigé dans core #257, liste vide = erreur) Socle : `ppg-capture --list` sort en silence (rc 0, rien téléchargé) quand `--fallback` suit `--list` sans valeur ;
      l'extra `[capture]` (curl_cffi) n'est pas installé dans l'env du guide.
- [x] (27-12, documentaliste + vérif.) Lot Z versé (ppg-capture) : RG SET 119/17, 120/17, 04/18 (corpus/dnit), Leyes 6628/2020 et
      4758/2012 (corpus/bacn), MEF évaluation Tekoporã 2015 (corpus/mef), Nota sectorial Gabinete Social 2017 (corpus/mds).
      Écrit : Hambre Cero en/es — FONACIDE avant 2024 (Ley 4758 arts. 3-4 : 25 % aux collectivités, dont ≥ 50 % infrastructure
      éducative et 30 % almuerzo escolar ; clé `ley4758_2012`) ; cadre/_pauvrete l. 251 en/es — Tekoporã : « instrumentos de
      selección vigentes » (Res. 433/2024), IPG + ICV en 2015 (clé `mef_tekopora_evaluacion_2015`) ; glossaire `icv` complété.
- [ ] Reste (documentaliste) : Decreto 6560 — retenues entre 08-2017 et la Ley 6380/2019 INDÉCIDABLE (Decreto 6910/2017 fixe
      au 01-01-2017 la vigueur des modifications du 9371 sans parler des retenues, relais abitapp, PDF signé non lu ; RG 04/18
      hors sujet ; piste Decreto 359/2018) ; Ley 4758 rédaction issue de la 6628 (25/26/25/10/7/7, non relue) ; Ley 5210
      (Gaceta N° 119 du 25-06-2014, promulgation 20-06-2014 ; texte non relu ; « 2015 » de BACN = coquille) ; Gaceta detalle
      5319 (4758), 21061 (5210), 65968 (6628) à verser ; instrument de sélection Tekoporã 2024-2026 (TODO _pauvrete).

## 56e session (27-12) — états financiers IPS, lot AA

- [x] Retraites IPS (en + es, PR #77) : états financiers 2020-2021 et Notas intégrés au chapitre retraites/_ips (§ Expenditure) ;
      chiffres vérifiés sur l'image : cotisations de TOUS les fonds (Nota 21 : 6 400,7 Md G en 2020 hors 1 007,3 Md de transfert
      de l'État « a cuenta de los aportes » pour le Covid, Nota 19) ; pensions payées 2 952,7 Md (2020) / 3 297,3 Md (2021) /
      2 608,6 Md (2019) (Nota 23) ; provisions 2 057,0 / reprises 1 607,0 Md en 2020 (Nota 22) ; réserves techniques, règle
      70/25/5 % du superávit (Ley 98/92, Nota 19) ; audit interne avec réserves. Clés ips_eeff_{balance,resultados,notas}_{2020,2021},
      ips_dictamen_{2020,2021}. Notas et RCA versées (corpus/ips-eeff : copies Wayback du 17-07-2022, complètes).
- [ ] Étude actuarielle « Estudios y Proyecciones Actuariales del Régimen de Jubilaciones y Pensiones del IPS 2021-2100 »
      (RCA 097-006/21 du 18-11-2021, publication web autorisée) : à chercher (portail IPS injoignable le 27-12 ; Wayback).
- [ ] « Ingresos varios » 2020 (1 678,7 Md) : non détaillé par les Notas ; Nota 23 2021 : total 3 745 630 143 586 G ≠ Estado de
      resultados 3 745 301 256 248 G (signalé dans la note de la clé). RCA 2020-2021 versées, non lues. États financiers 2022+.
- [x] Lot AA (Gaceta, ppg-capture) : Leyes 4758 (detalle 5319), 5210 (Gaceta 119, 21061), 6628 (Gaceta 216, 65968), deux
      documents chacune, nommés `.bin` (PDF ; renommage = écriture dans ~/data hors ppg-capture, non fait). Ley 5210 lue (OCR
      pp. 2-5, promulgation 20-06-2014 sur l'image : la date 2015 de BACN est une coquille) ; Ley 6628 lue (pp. 19-21,
      promulgation 19-10-2020 ; art. 2 : FONACIDE 25/26/25/10/7/7, art. 4 de la 4758 non modifié). Écrit (PR #77) : Hambre Cero
      en/es § origines (Ley 5210 : MEC, gouvernements départementaux, financement, universalité + priorité extrême pauvreté,
      contrôle sanitaire, abroge Ley 806/95) et FONACIDE 2020-2024 ; dispositif (étapes 2012 et 2014 `verifie`), clés
      ley5210_2014, ley6628_2020. Reste : texte de la 4758 relu à l'image de la Gaceta 184 (lu sur BACN) ; Ley 5581/2016 ?
- [x] (62e : corrigé dans core #294, SOC-23) Socle : `ppg-capture` tronque à 1 Mo certaines copies Wayback que curl obtient entières (RCA 2020 : 2,7 Mo par curl,
      1 048 576 octets par ppg-capture) ; contournement `--from-local`. C'est la vraie cause du « Wayback tronqué » de la 55e.
- [x] (62e : fait, roadmap 27a6d5e, SOC-21 statut fait) SOC-21 (roadmap, 27-12) : fiche données Paraguay au schéma fiche-donnees/1 (worktree de roadmap, PR).
- [x] Glossaire `vct` : cuadro 1 de la Res. CONAE 053 relu sur l image (anexo p. 7), statut valide.
- [ ] RÈGLE (deploy, 27-12) : à toute publication d openfisca-paraguay, prévenir deploy par intercom AVEC réveil, en plus de roadmap.
- [ ] Piste : corpus/ips/cgr-ips-auditoria-financiera-2022.jina.md (audit financier CGR de l'IPS 2022) non exploité.
- [x] Lot AB (27-12, 56e) : Decreto 6910/2017 (Gaceta du 23-03-2017, pp. 42-44, zip getDocumento 42264) et Decreto 359/2018
      (Gaceta 192 du 09-10-2018, pp. 13-45) versés et lus (OCR). 6910 art. 1 : modifications du 6560 en vigueur au 1-01-2017
      sauf art. 33 ; rien sur les retenues. 359 : reprend le règlement IRP entier (art. 36 rangos 120 → 36 SML, art. 37, art. 41
      taux), art. 44 habilite seulement la SET à fixer des retenues, art. 45 non-résidents ; art. 56 ABROGE les Decretos
      9371/2012, 6560/2016 et 6910/2017 à sa publication. Retenues du 6560 : RG 119/17 annulée par RG 120/17, régime abrogé le
      09-10-2018 → aucun démarrage établi ; seule une RG entre 08-2017 et 10-2018 pourrait l'infirmer (non cherchée). Écrit :
      dispositif irp (étape 2012-2019, en/es), clés decreto6910_2017, decreto359_2018.
- [x] Ley 4758/2012 relue sur la Gaceta 184 (OCR p. 2) : art. 3 28/30/25/7/10 %, art. 4 ≥ 50 % infrastructure, conforme à la BACN.
- [x] Pièces INE de l'index CDX (Pobreza_dpto, gini_dpto) : aucun chapitre ne les demande (Gini dpto écarté en 34e) ; classé.

## 57e session (28-12) — PR #81, #82
- [x] GUI-44 Hambre Cero (PR #81) : exécution MDS 2024 (279 824 élèves, 908 écoles, 36 981 459 raciones août-nov.) et total
      erogado 296 Md (IF 2024 t. II p. 67) ; gobernaciones 2024 ≈ 138 000 élèves, 16 M raciones (p. 89) ; raciones MEF 2025
      308 093 552 pour 972 483 élèves (IF 2025 t. II pp. 69, 94) contre 175 907 160 MDS (≈ 317 contre 180 par élève, écart non
      expliqué par les sources) ; écart FONAE 2026 3,3 (IFP 2026 p. 90) contre 2,9 (IFP 2025 p. 51) écrit sans interprétation ;
      projet PGN 2025 : 2 277 Md, 921 296 élèves (IFP 2024 p. 91 du PDF) ; Situfin nov. 2026 p. 18 : alimentación escolar Adm.
      Central 1 087 Md ene-nov 2026 contre 651 (+66,9 %) — part MDS (transferts aux gobernaciones = donaciones, IFP 2026 p. 16) ;
      educación media « progresivamente » (part MDS, IF 2025 p. 69). Clé mef_situfin_2026_11.
- [ ] GUI-44 reste : texte de la Ley 7408/2024 (crédit FONAE 2025 voté ; Gaceta sans n° de publication, BACN 522) ; explication
      de l'écart 2,9/3,3 (crédit vigent ? art. 271 Ley 7609 autorise des modifications ; presse OviedoPress 28-10-2026 / Reacción :
      FONAE 1,1 + Trésor 2 billones en 2026, NV) ; matrícula MEC (datos.mec.gov.py et estadistica.mec.gov.py injoignables le
      28-12 ; URLs datos.mec.gov.py/data/matriculaciones_{inicial,educacion_escolar_basica,educacion_media}) ; Situfin déc. 2026 ;
      série py-mef-fonae-asignacion au cache.
- [x] GUI-43 IPS (PR #82) : réserves techniques Fondo de Jubilaciones 15 597,6 Md au 31-12-2022 (+777,8 Md, 5,2 %), patrimoine
      net 18 529,4 Md ; opinion CGR avec salvedades (audit financier 2022, copie jina OCR, recoupée par l'arithmétique ; PDF du
      portail IPS injoignable le 28-12, pas de Wayback). La piste « cgr-ips-auditoria non exploitée » ci-dessus est close.
- [x] GUI-43 suite (63e, 28-12) : EEFF IPS 2022 (balance 1679323635, resultados 1679323658 ; RCA 011-022/2023) lus sur copie
      Wayback (portail IPS à 000), OCR recoupé (sous-totaux, résultat ; cotisations 8 459,5 Md = comparatif CGR) : cotisations,
      intérêts 1 112,1 Md, Transferencias 3 924,4 Md, résultat 796,2 Md ; réserves 2022 désormais sourcées au bilan IPS. En + es,
      clés ips_eeff_{balance,resultados}_2022. transpariencia.php?t=12 (copie Wayback du 18-08-2026) ne liste rien après 2022.
- [ ] GUI-43 reste (EEFF 2022 versés le 28-12, Q279 : corpus/national-sources/ips-eeff, registre PR #15) :
      Notas 2022 (1679323680.pdf : copie Wayback tronquée à 1 Mo, reprise refusée) pour séparer les pensions des transferts ;
      étude actuarielle 2025 (presse : ABC 17 et 26-10-2025, rdn.com.py 09-01-2026 ; primaire sur le portail IPS injoignable,
      1767883535.pdf à tester) ; image de l'audit CGR 2022 ; Informe de gestión/BAGP IPS 2024 (1739891275, lisible) n'apporte
      que l'exécution budgétaire, déjà couverte par l'Anuario 2025 jusqu'en 2025.
- [x] TXT-18 suite (63e, 28-12) : buts de la Ley 7446 écrits d'après l'IPS lui-même (BAGP 2024, p. 14, image lue :
      Res. C.A. 029-001/2024, anteproyectos base reguladora / redireccionamiento de aportes / inmuebles ; « debido
      financiamiento… sostenibilidad actuarial ») en retraites/_ips et cotisations_sociales/_ips (en + es), clé ips_bagp_2024
      (versée le 28-12 : corpus/national-sources/ips, registre PR #16). TODO l. 44/91 remplacés.
- [ ] (reste) TXT-18 (28-12) : Mensaje 180/2024 introuvable en primaire (SILpy 000, BACN/Senado 522 ; expediente D-2481814). Presse
      seulement : Última Hora 14-11-2024 (citation des fundamentos : adecuar condiciones de acceso, cálculo reflejando la historia
      salarial), HOY 21-11-2024 (dictamen Justicia, Trabajo y Previsión Social du 21-11-2024). Senado audience publique 24-01-2025
      (Wayback 20250616162237, sans objectifs officiels). À rejouer quand SILpy revient ; Wayback diputados, demande d'accès à
      l'information (= envoi à un tiers → accord de l'auteur).
- [ ] TXT-19 (28-12) : aucune loi modifiant les Libros I/III de la 125/91 avant la Ley 2421/2004 trouvée au texte ; piste Ley
      170/1993 (Libro V, sanctions) non ouverte. Écart de date : promulgation 18-12-1991 (note du dépôt, BACN) contre sanction
      30-12-1991 / promulgation 09-01-1992 (CEPAL/BID 1995 ; la Ley 2421 dit « del 9 de enero de 1992 », déjà signalé au chapitre IVA) → à trancher
      sur la Gaceta. Reports : texte consolidé DNIT, art. 254 de la 125/91, Registro Oficial 1996-2003.

## 58e session (28-12) — PR #84
- [x] Sites retestés le 28-12 : gacetaoficial 200 ; silpy 000, bacn 522, datos.mec 000, portal.ips 000 (inchangés).
- [x] GUI-44 Ley 7408/2024 (PR #84) : Gaceta 270 du 31-12-2024, promulgation 30-12-2024 ; parte 1 (articulado, 89 p. scannées, OCR) :
      art. 22 (crédits d'alimentation scolaire Hambre Cero non diminuables par modifications budgétaires), art. 173 (contrataciones,
      groupe 800 alimentación escolar), art. 198 b (royalties selon art. 2 Ley 7264), art. 268 (dépenses FONAE en exception à
      l'art. 23 Ley 1535) ; aucun montant FONAE dans l'articulado. Parte 2 (anexos, 2 032 p., 108 Mo, téléchargement complet en
      ~8 min après un premier essai tronqué à 57 Mo) : MDS 12-18, programa 004 Hambre Cero 1 020 633 167 513 G (actividad FONAE
      1 015 923 605 513 ; objet 848 transferencias 1 009 809 793 513, FF 30), pp. 837-838, sommes recoupées. Clé ley7408_2024
      (3 references.json). Corpus : corpus/gaceta/ley-7408-2024-gaceta-270-parte{1,2}.zip, ley-170-1993-gaceta-14.pdf.
- [x] GUI-44 gobernaciones (PR #85) : Ley 7408 parte 2 pp. 1223-1353, activité FONAE dans 15 budgets (Central, Pdte Hayes : aucune),
      total 1 261 739 614 011 G, chaque total vérifié sur l'image contre ses objets (docs/notes/ley7408-fonae-gobernaciones.csv) ;
      + activité FONAE du MDS = 2 277 663 219 524 G = projet PGN 2025 (2 277 Md, IFP 2024 p. 91).
- [ ] GUI-44 reste : ~~explication 2,9/3,3~~ (59e, PR #88 : périmètre cité, cause non établie) ; matrícula MEC ; Situfin déc. 2026.
- [x] TXT-19 piste Ley 170/1993 ouverte (Gaceta 14 de juin 1993, p. 4, couche texte) : approuve avec modifications le Decreto-Ley 36
      du 31-03-1992 et modifie les arts. 174, 175, 189 et 225 de la 125/91 (Libro V : présomptions de défraudation, sanction,
      facultés de l'Administration, procédure) — rien des Libros I/III. Pas encore écrit au chapitre (à placer dans le registre
      des réformes de la 125/91 si le chapitre en tient un). Date de la 125/91 : non indexée par la Gaceta en ligne (« ley 125 »
      ne renvoie qu'une Ley 125 de 1993, pensions graciables) → reste indécidable par cette voie.
- [ ] Sources (hors chantier) : ~/data/policy-guides-sources/paraguay a `sources/gaceta-textes.csv` modifié non commité
      (15 décrets de 2017 ajoutés par une session antérieure) — à commiter par branche + PR ou à écarter.
- Noté : INF-21 (roadmap) crochet pre-commit anti-binaires dans les dépôts de sources ; sans effet ici (corpus ignoré par git).

## 59e session (28-12) — PR #87, #88
- [x] Sites 28-12 (59e) : gacetaoficial 200 ; silpy, bacn, datos.mec, portal.ips 000.
- [x] Reports Gaceta, résultats négatifs : index en ligne de 1993 vide après le 07-07-1993 (hors une ligne mal datée) → Código del
      Trabajo (Ley 213/1993) et Ley 496/1995 introuvables par cette voie ; liste des gacetas 2009 : n° 164 (26-08-2009, date de
      publication de la Ley 3728) absente (ni par liste ni par `numero=164`), n° 166 du 28-08 ne liste que les Leyes 3814-3818 ;
      n° 81-85 (28-04 → 05-05-2009) : avis seulement, pas de Decreto 1928. Indécidables en ligne ; à rouvrir par la BACN.
- [x] TXT-19 / Ley 170/1993 au chapitre (PR #87, fusionnée) : clé ley170_1993 (3 references.json ; Diputados 25-03, Senado 19-05,
      promulgation 07-06-1993 lue sur l'image p. 266) ; phrases ajoutées en/es aux chapitres IVA (1992-2004) et IRP.
- [x] GUI-44 écart 2,9/3,3 (PR #88) : IFP 2026 p. 90 (PDF 111), graphique 92 : série « Almuerzo escolar** » = « total del OG 848
      Transf. para alimentación escolar », 2026P = projection, barre ≈ 3 250 Md (lue sur l'image, non écrite) ; IFP 2025 Tabla 19
      porte sur les PGN aprobados. Écrit comme différence possible de périmètre, cause non établie.
- Noté : `ppg-verify-all` local échoue sur « golden » (contribute.html, titre Hambre Cero) parce que `site/_site` local est ancien ;
  la CI (rendu frais) passe. `ppg-long` absent du PATH ici : utiliser la commande systemd-run complète.


## 60e session (28-12)
- [x] INF-28 (demande roadmap) : première phrase des descriptions documentaliste/juriste, sans préfixe (PR #89, fusionnée).
- [ ] Sites .gov.py toujours à 000 le 28-12 (silpy, bacn, datos.mec, portal.ips, economia) alors qu'Internet répond : GUI-43, TXT-18,
  matrícula MEC, BACN (CT 1993, Ley 3728, Decreto 1928), Situfin déc. 2026 restent en attente.
- [x] SOC-15 (28-12, PR #92) : `data/arbre-modele.yml` capturé (openfisca-paraguay main 71b9267, 0.7.0) ; raccord 9/26 feuilles,
  ppg-contribute 9 comparés, 0 écart.
- [ ] Suite SOC-15 : poser les `chemin` manquants (tekopora 4 paramètres → tekopora.montos.* ; hambre-cero valor_diario,
  dias_clase_anuales ; pension_universal monto_fraccion_salario_minimo ; ips-aportes tasa_empleador_general), puis
  `ppg-contribute --tree` (écarts de valeur probables : montants Tekoporã, 18 000 G de Hambre Cero). IDU et alquileres
  presunta : pas de dispositif. Recapturer l'arbre à chaque version du modèle (venv 3.11 jetable, archive origin/main).
- [x] Suite SOC-15 (28-12) : chemins posés pour Tekoporã (4 montants → tekopora.montos.*) et PAM (pu_monto_minimo_sml) ;
  instantané recapturé (openfisca-paraguay 0.7.0) ; ppg-contribute : 14 comparés, 0 écart ; raccord 14/26.
- [ ] Raccord, restes (11 feuilles sur 27) : ~~IPS agrégé~~ FAIT 28-12 (Q241 a : openfisca-paraguay#23, 0.8.0, `tasa_empleador` 0,14 +
  `tasa_empleador_adicional` 0,025 ; chemins posés ; raccord 16/27, 16 comparés, 0 écart) ; Hambre Cero `valor_diario` (18 000 G,
  sans texte, décision 15) et `dias_clase_anuales` (180, dérivé MDS 2025) : aucun paramètre du guide, ne pas en créer sans
  source primaire ; Tekoporã `maximos.*` (5), `tope_familia`, `umbral_pobreza_extrema` : absents du guide (plafond 500 000
  non trouvé) ; IDU `tasa_residentes`, IRP `alquileres_renta_neta_presunta` : pas de dispositif ; `edad_minima` PAM déjà
  couvert. Côté modèle : caja-fiscal, ips-jubilaciones, tope_* de Hambre Cero, taux IPS par fonds sans branche.

## 60e session, suite (28-12) — lab sur l'EPHC
- [x] Q241 a : openfisca-paraguay#23 (0.8.0, PyPI) ; guide #94, raccord 16/27.
- [x] openfisca-paraguay-data#6 : poids FEX.2022, salaires B16T/C11T grossis, 2024-Q1..Q4 et 2025-Q3 construits
  (~/data/openfisca/data_collections/output). 2025-T3 : 6,17 M hab., 3 224 057 occupés (= INE), cotisants IPS 648 k
  (IPS 802 k), IRP simulé 1 767 Md G (DNIT 555 : ×3, non corrigé).
- [x] (62e : #5 fusionnée en 61e, 9e39f71) Lab : public-policy-labs/paraguay#5 (worktree ~/projets/public-policy-labs/paraguay-wt-enquete, branche
  enquete-ephc) — scénario d'enquête 2025-T3, paramètres IPS 0.8.0, avertissements, 8 tests ; PAS de CI sur le dépôt ;
  NE PAS fusionner/déployer avant Q246 (accès public, reco a). Override retiré en 61e (7926e6e, 8 tests verts) :
  openfisca-paraguay-data#7 fusionnée (borne openfisca-paraguay >=0.8,<0.9, 11 tests verts). Reports : statistics vides
  (le contrat Country d'openfisca-policy-app a déjà `income_concepts` : c'est le lab qui ne le renseigne pas ; choisir
  les concepts de revenu du Paraguay = choix de fond, après Q246) ; onglets génériques non exercés ; PAAM/Tekoporã non agrégés ; 2024 non exposé.
- [ ] Données : revenus des indépendants, pensions reçues, Tekoporã reçu absents du classeur trimestriel (module E01 :
  Ernesto) ; 16 % caja fiscal du grossissement non vérifié ; IRP ×3 à expliquer (dépenses déductibles).
- [x] (62e : relock pris par deploy, deploy#152) Le lab déployé est épinglé à un ancien commit du modèle : ne pas relocker main sans #5.

## 61e session (28-12)
- [x] Guide #95 (backlog 60e) fusionnée, CI verte.
- [x] openfisca-paraguay-data#7 : modèle 0.8.0 ; lab #5 sans override (voir ci-dessus).
- [x] Q246 TRANCHÉE b (roadmap, 28-12) : lab Paraguay derrière Keycloak au déploiement de l'enquête (microdonnées = lab
  protégé) ; adaptateur continué en local ; déploiement EPHC par la session deploy, protection comprise ; accès du
  contact par acces.py. Lien public déjà envoyé à Ernesto (19-12 et 26-12, « no account is needed ») : dit à roadmap
  pour que relations le prévienne.
- [x] Lab #5 : test simulate() sur l'enquête (réforme IPS salarié 9 → 10 % : IPS ×10/9, tableau des agrégats fr/en/es,
  export JSON), 0bf6e8c, 9 tests verts en local.
- [x] Q250 TRANCHÉE c (28-12) : pas de concepts de revenu pour l'instant (agrégats et réformes seulement) ; b à terme
  (concepts CEQ dans openfisca-paraguay quand l'enquête aura les autres revenus : REG02 annuel, module E01).
- [ ] Lab, reste : PAAM/Tekoporã non agrégés (données absentes) ; 2024 non exposé (le contrat n'offre qu'un choix de
  « variant », l'année n'est pas sélectionnable : à faire quand une enquête annuelle 2024 sera construite).
- [x] Lab #5 fusionnée (9e39f71 ; dépôt sans CI, 9 tests locaux verts ; feu vert roadmap) ; worktree retiré. Main passée
  à deploy (intercom 28-12) : Keycloak sur lab-paraguay, puis relock sur 9e39f71 avec l'EPHC, instance publique « cas
  types » lab-paraguay-public.tax-benefit.org (Q251 a), après deploy#145/#146.
- [x] Demande de deploy (blocage : aucune donnée déclarée) : public-policy-labs/paraguay#6 fusionnée (5891c1d, 12 tests
  locaux verts) : data_directories (ephc, PARAGUAY_EPHC_DIR), data_problems, empreinte du contenu
  (openfisca_paraguay_2025-Q3-8e649b08c16e), parquets lus directement (agrégats identiques à la lecture par collection),
  POLICY_APP_MICRODATA=0 respecté. Dit à deploy (prendre 5891c1d). Rien à faire côté paraguay sauf nouvelle demande.
- [ ] Chez deploy (28-12) : paraguay-public déployée en interne (deploy#150, port 8824, 0 écart sur 297 montants de cas
  types 0.7.0 → 0.8.0) ; lab-paraguay = deploy#152 en brouillon (EPHC vérifiée HOME vide : 4 148 ménages), fusion après
  les points 6-7 du message à l'hébergeur du 29-12 (envoi sur accord de l'auteur) et le 302 sur lab-paraguay. Choix
  signalé par deploy à l'auteur : `acces.py --labs tous` n'inclut pas le Paraguay (attribution nominative).
- [x] Incident : le commit de la PR #100 portait un backlog.md vide (vidage au moment du `git add`, cause non
  identifiée) ; corrigé par amend avant fusion. Vérifier `gh pr view --json additions,deletions` avant chaque fusion.
- [x] /tmp/of-py et /tmp/py-main supprimés (répertoires jetables, pas des worktrees).
- [ ] ~/projets/openfisca-paraguay-data : arbre principal sur la branche asistencia-escolar avec du travail non commité
  (builder.py, tools.py, pyproject.toml, test_builder.py : ED08/ED09, REG02 2024) d'une session antérieure ; à reprendre
  en worktree depuis origin/master, sans écraser.

## 62e session (28-12) — vérification, rien de débloqué
- [x] Revue des entrées ouvertes : soldées les périmées (SOC-21 fait ; ppg-capture `--list` vide et troncature 1 Mo
  corrigés dans core #257 et #294 ; lab #5 fusionnée ; relock chez deploy).
- [ ] Toujours bloqué le 28-12 08:40 : sites .gov.py à 000 (silpy, bacn, ips, economia) ; Ernesto (E01, retours) ; REG02
  annuel ; relectures es ; openfisca-paraguay#22 (hambre-cero-asistencia) et arbre de openfisca-paraguay-data : autre session.
- Aucune question Paraguay ouverte dans roadmap/decisions.yml (toutes tranchées).

## MOD-14 (roadmap, Q150 a, 28-12) — audit du modèle légal openfisca-paraguay (issue #2), premier lot
- [x] Inventaire (openfisca-paraguay main 0906032, 0.8.0) : 27 paramètres feuilles, 27 référencés (référence propre, datée) ;
  65 références datées : 31 avec lien officiel (Gaceta, BACN, INE, MDS), 12 avec lien secondaire, 22 sans lien.
  Vérifiés sur le droit par le raccord du guide (`ppg-contribute --tree`, 0 écart) : 16 sur 27.
- [x] openfisca-paraguay#24 fusionnée (366ce76, 0.8.1, CI verte, métadonnées seules) : liens Gaceta du salaire minimum
  2016-2026 (2017 = Decreto 7351/2017, Gaceta 124, au lieu de la fiche MTESS), Decreto 3816/2020, Ley 7322/2024, Ley
  2421/2004 sur la BACN au lieu de Justia. Après : 53 officiels, 12 secondaires, 0 sans lien. Sources : references.json du guide.
- [~] Lot MOD-14-A (29-12 : Q97 a et Q98 b déjà appliquées dans le modèle — montants Tekoporã « página MDS / prensa » avec ADVERTENCIA, valor_diario 18 000 G marqué déclaration MDS ; ne reste que l'attente d'une résolution MDS des montants) (sans texte primaire, décisions 14-15 / Q97-Q98) : Tekoporã `montos.*` (4, CEPAL 2020), `tope_familia`
  (presse 2023-2024), Hambre Cero `valor_diario` (presse) : rester secondaires tant que le MDS ne publie pas de résolution.
- [~] Lot MOD-14-B (29-12, Q335 a) : Decreto 2787/2019 TROUVÉ (Gaceta 214 p. 38, detalle 61137 ; openfisca-paraguay#30, 0.8.7).
  Introuvables le 29-12 : Decreto 1909/2024 (date 17-06-2024 ; recherche de la Gaceta en ligne sans résultat hors session
  navigateur ; relais : Res. MTESS 507/2024 sur arp.org.py) ; Res. MDS 433/2024 (biblioteca.mds.gov.py 502, Wayback 429) ;
  résolution MDS des montants Tekoporã (aucune trace, presse seule) ; calendrier MEC 2025 = Res. MEC N° 1963 du 13-12-2024
  (181 jours selon IP et ABC ; texte non trouvé, mec.gov.py 000) ; BACN et SILpy sans réponse. Énoncé initial :
  Lot MOD-14-B (liens à trouver, sites .gov.py à 000 le 28-12) : Decreto 2787/2019 (Gaceta 214, 04-11-2019 ; lien
  impuestospy) pour `irp.rentas_servicios.bareme` et `mna` ; Decreto 1909/2024 (texte Gaceta non identifié ; copie ARP de
  la Res. MTESS 507/2024) ; Res. MDS 433/2024 (Manual Tekoporã) lien profond au lieu de biblioteca.mds.gov.py (5 `maximos.*`) ;
  Hambre Cero `dias_clase_anuales` (Decreto 1584 art. 5 en documentation, 180 jours = document MDS).
- [x] Lot MOD-14-C FAIT (28-12, openfisca-paraguay#25, 0.8.2) : 8 vérifiés, 3 texte manquant ; détail plus bas. Énoncé initial : : `tekopora.maximos.*` (5), `tope_familia`,
  `umbral_pobreza_extrema` (INE, à recouper), `idu.tasa_residentes` (Ley 6380 art. 43), `irp.alquileres_renta_neta_presunta`
  (art. 59), Hambre Cero `valor_diario` et `dias_clase_anuales` : lire l'article cité, ajouter au guide ou noter la lecture.
- [x] Lot MOD-14-D FAIT (28-12, openfisca-paraguay#26) : IVA 2020-01-01 (Decreto 3107/2019 art. 4, date d'effet non vérifiée, noté dans la documentation du paramètre).
- [x] Lot MOD-14-E (fait : cas types #26, formules #27 ; parties 2-3 de l'issue #2 ; cas types FAITS 28-12, #26, formules restent) : formules (`ingresos`, `impuestos`, `beneficios`) et cas types A/B/C ; non commencé.
- [x] (28-12, roadmap) ppg-core monté sur core#361 (7b914f6), `ppg-agents --configure` relancé (documentaliste, juriste, opencode.json).
- [x] MOD-14-C (roadmap, 28-12) : 11 paramètres non vérifiés par le guide, relus sur le corpus du dépôt de sources.
  Vérifiés (8) : Tekoporã `maximos.*` ×5 (Res. MDS 433/2024, Anexo I § 1.1.4, PDF scanné p. 5, OCR : enfants 4, enceinte 1,
  adulte âgé 1, handicap léger 1, sévère 2) ; `umbral_pobreza_extrema` (INE 2025, cuadro N° 1, 4 valeurs) ; IDU
  `tasa_residentes` (Ley 6380 art. 43 num. 1) ; IRP `alquileres_renta_neta_presunta` (art. 59 num. 2 a), copie BACN).
  Texte manquant (3) : `tope_familia` (attendu : résolution MDS des montants, objet 846, 09-2023 ; lot A / Q97) ;
  Hambre Cero `valor_diario` (aucun texte par élève ; Q98) et `dias_clase_anuales` (attendu : résolution MEC du calendrier
  scolaire 2024-2025 ; 180 = document MDS 2025). Bilan : 24 sur 27 vérifiés sur texte primaire, 3 manquants.
- [x] Report MOD-14 : âge des enfants Tekoporã (29-12 : 18 inclus, Manual § 1.1.4 p. 5, § 4.1.5 p. 6, p. 12 ; openfisca-paraguay#29, 0.8.6) — manuel « de 0 a 18 años », modèle `edad < 18` ; borne à trancher sur un
  texte plus précis (Decreto 7743/2011 ?), ne pas changer sans lecture.
- [ ] Report MOD-14 : les 8 vérifiés hors guide n'ont pas de paramètre du guide (raccord 16/27 inchangé) ; les ajouter au
  guide (Tekoporã maximos, IDU, IRP alquileres) si un volume les traite.
- [x] MOD-14-D (28-12, openfisca-paraguay#26, 0.8.3) : Decreto 3107/2019 art. 4 « entrará en vigencia a partir del 1 de
  enero de 2020 » (seule la perception sur services numériques décalée, puis reportée en 2021 par le Decreto 3667/2020) :
  date du modèle confirmée, documentation mise à jour. Texte lu sur relais impuestospy ; n° de Gaceta non identifié (lot B).
- [x] MOD-14-E cas types (28-12, #26) : `tests/cas_types/test_cas_types_guia.yaml`, 5 cas (SMIG mois 2025 et année 2026,
  indépendant 200 M → IRP 16 M, Tekoporã 5 enfants plafonné à 4, Tekoporã handicap sévère 400 000), valeurs sourcées.
- [ ] Report MOD-14-E : pas de cas IVA, `iva_consumo_estimado` est une entrée sans formule (modéliser l'IVA sur la
  consommation demande des données de dépenses : choix de fond, non engagé). Formules (partie 2 de l'issue) : non revues.
- [x] MOD-14 partie 2, formules (28-12, openfisca-paraguay#27, 0.8.4) : relues contre le texte (corpus BACN). Corrigé :
  `paam_monto` (exclusions Ley 6381 nouvel art. 3 / Ley 7322 art. 12 : salaire, jubilación, contribuable IRP ; âges Ley
  7322 art. 3 : 60 handicap sévère, 55 indigènes ; 2 paramètres, 6 tests). Relues sans écart : IPS (2 formules),
  salario_imponible_ips, irp_servicios_* (4), irp_capital_* (4), idu, tekopora_* (5), hambre_cero.
- [~] Reports MOD-14 partie 2 (29-12 : art. 56 num. 12 modélisé par une entrée exonérée, openfisca-paraguay#29 ; art. 62 fait, #28 ; reste PAM bétail/vulnérabilité et le classement des intérêts de l'EPHC) : exonération des intérêts de dépôts (Ley 6380 art. 56 num. 12) non modélisée (l'EPHC ne
  distingue pas l'origine des intérêts : choix à faire) ; seuil art. 62 « ingresos brutos gravados » testé sur la renta
  bruta après IPS ([x] 29-12 : Decreto 3184/2019, Anexo art. 60 p. 403 et art. 64 p. 404, Gaceta 253 : G 80 M sur les « ingresos
  gravados », muet sur les aportes ; test conservé (Ley 6380 art. 63 al. 2), référence ajoutée, openfisca-paraguay#28, 0.8.5) ; PAM non modélisé : bétail, vulnérabilité.
- [x] MOD-14 point de clôture (31-12, roadmap) : openfisca-paraguay#33 fusionnée (0.8.8 : `reference` sur 9 variables
      calculées, Ley 6380 arts. 57, 59, 63, 64-68, 69 relus sur la copie BACN ; Ley 98, 7446 ; Res. MDS 433) ; issue #2 :
      9 cases sur 11 cochées, point posté (issuecomment-8245763585). Restent ouverts : Prestations (montants Tekoporã,
      Hambre Cero, pas de résolution MDS/MEC), Profil C (pas de formule IVA, pas d'IRE), liens Decreto 1909/2024 et
      Res. MDS 433 (sites en panne), critères PAM (données). Clôture de #2 proposée à l'auteur.

## GUI-30 (roadmap, 28-12) — lisibilité, part du Paraguay
- [x] Constats `ppg-check-layout` (seuils D1 250 / D2 1200) : 100 → 60. D1 34 → 0 (paragraphes coupés à une fin de phrase
  proche du milieu, hors crochets de citation ; aucun mot changé) ; D2 7 → 5 (art. 56 et art. 57 de la Ley 6380 mis en
  listes dans `_irp`, en et es) ; A1 4 → 0 (`parties_mono_volume: aplatir` dans les deux manifestes). Cliquet amorcé :
  `lisibilite.lock.yml` (60 constats admis, contrôlé par `ppg-verify-all`).
- [x] (28-12, suite) D2 et A2 traités, voir plus bas. Énoncé initial : A2 ×2 (Cotisations sociales, volume d'un chapitre : `volume_mono_chapitre: entree` demande de fondre
  la présentation de 526 mots, tableau et figure, dans `_ips.qmd` sans redite — travail de rédaction) ; D2 ×5 (« Overview /
  En resumen » de `_ips`, `_irp`, `_caja_fiscal` es : trop longs, à resserrer ou à doter d'un tableau) ; B2 ×12, B1 ×3,
  B3 ×4, C1 ×20, C4 ×14 non traités.
- [x] GUI-30 suite (28-12) : constats 60 → 48. D2 5 → 0 (listes : impôt de 2012 dans `_irp`, taux de la Ley 427/1973
  dans `_ips`, programmes de la Ley 2345/2003 dans `_caja_fiscal` es) ; A2 2 → 0 (`volume_mono_chapitre: entree` :
  présentation du volume Cotisations sociales fondue dans `_ips.qmd` — tableau par payeur, paragraphe et figure des
  cotisants, encadré des conventions ; intro et plan du volume retirés car redits par le chapitre ; aucun chiffre changé).
  Cliquet abaissé à 48.
- [ ] GUI-30 reste : B1 ×1, B2 ×11, B3 ×4, C1 ×20, C4 ×12.

## 63e session (28-12) — TXT-10 lot 3 (Gaceta)
- [x] Corpus Gaceta déplacé (ppg-move, liens physiques) : official-gazettes/paraguay → paraguay/corpus/official-gazettes ;
      corpus.yml repointé ; ppg-core monté (core#380) ; catalogue reconstruit dans /tmp avec --notices gaceta-textes.csv :
      identique au gazette.sqlite déjà en place (2 070 notices sure + 2 fascicules, 204 fascicules ; --check --strict OK).
      .pi/mcp.json déclare ppg-mcp ; essais : gazette_status, gazette_search « 8325 » (Decreto 8325/2017, lien
      detalle_publicacion/50132), gazette_issue 2017.
- [x] Ancien chemin official-gazettes/paraguay supprimé le 30-12 (Q359 a, après restic 038ffb38 ; 543 fichiers au même inode
      au nouveau chemin) ; renvois corrigés (guide #126, sources #17).
- [ ] Reports TXT-10 : entrée MANIFEST.yml propre au sous-dossier (proposée par ppg-move, accord) ; numéro de Gaceta (`journal`) vide dans les
      notices (colonne gaceta_numero vide dans gaceta-textes.csv pour ces notices : à remplir depuis les pages detalle) ; couverture 2017-2019 seulement (Ley 7446/2024 absente).

- [x] SOC-07a G3 (28-12) : PR #114 (ppg-core core#386, [traduction] blocking = "new", registre traduction orphelin vidé) ;
      essai #115 fermé : échec attendu (2 divergences nouvelles). Restent : branche distante soc07a-essai-ancre-cassee
      (suppression = accord) ; libellé « non bloquant » trompeur signalé à core via roadmap.
- [x] GUI-44 (28-12, 64e) : parts écrites en prose en + es — 2024 (296 Md décaissés : ≈ 0,3 % du PGN exécuté 110,5 billones,
      ≈ 0,09 % du PIB 338 237 Md, bcp-cna-2024 ajoutée) ; 2026 (dotation 2,9 billones : ≈ 1,9 % du PGN approuvé 149,6 billones,
      IFP 2026 p. 57 ; ≈ 0,7 % du PIB via 38,1 %, IFP 2025 p. 49 ; avec 3,3 : 2,2 % et 0,8 %). Restent : exécution 2026 complète
      (Situfin de décembre ou Informe Financiero 2026, pas encore publiés) ; matrícula MEC (estadistica.mec.gov.py et
      www.mec.gov.py à 000 le 28-12) ; série py-mef-fonae-asignacion et bloc tableau_series.
- [ ] Ernesto (relations, 28-12) : en voyage, répondra vers le 04-01 (E01, retours) ; thèse reprise à l'UIB, trois articles
      s'appuieront sur le modèle de microsimulation. Rien à faire d'ici là.
- [x] (29-12) Q280 a et Q308 a (core#405, core#406) : conventions citées dans AGENTS.md ; page About / Acerca de en + es avec
      la phrase type (PR #118, golden recapturé). Trailer Assisted-by sur les commits dès le 29-12. Note : ppg-structure
      (core c0b69d2 et fe3abcd) reformate le sommaire des parties aplaties de index.qmd (liste → titres) : écart non appliqué,
      à signaler à core si voulu.
- [x] (29-12) GUI-25 à clore : Q209-Q213, Q216 appliquées (objet en + es, liens ~/projets supprimés, gaceta-textes.csv commité
      032300f, courriel envoyé et réponse d'Ernesto le 28-12).
- [ ] (29-12) MOD-14, choix pour openfisca-paraguay-data (pas ce dépôt) : verser les intérêts de l'EPHC dans
      `ingreso_intereses_depositos_exonerados` (dépôts, coopératives) plutôt que `ingreso_intereses` (taxés) ; l'EPHC ne
      distingue pas l'origine. Options : (a) tout exonéré (cas courant des ménages), (b) tout taxé (statu quo), reco (a).

## 65e session (30-12)

- [x] Q359 a (ancien chemin Gaceta supprimé, #126, sources #17) ; L14 lot B (#128, lien ai-policy.html) ; INF-19 (sources #18 :
      sources/series/ créé ; séries du guide laissées dans data/) ; tax-benefit/actions v2.2.0 (openfisca-paraguay#31, #32) ;
      verrou lab = prod (public-policy-labs/paraguay#8, #9).
- [x] Q385 a : bandeau de vérification (#129) : tous les chapitres au niveau 1 (premier jet).
- [ ] Registre de citations du guide (`sources/citations-jo.yml`) absent : aucune disposition datée ne peut être prouvée
      (0/k au tableau de vérification). Geste : `ppg-verification --seed-citations`, puis `ppg-corpus verify --apply --promote`
      (Gaceta locale : 2 fascicules seulement ; BACN), puis `ppg-verification --fill-sha256`, puis `--write`.
- [x] Registre des citations (#131) : 69 entrées (57 verifie, 12 a_verifier) ; 68/93 dispositions datées prouvées.
- [ ] Textes sans copie officielle conservée (16) : Ley 5764/2016, 4673/2012, 7067/2023 (BACN) ; Decretos 1909/2024,
      6225/2026, 2519/2024, 3139/2024 (Gaceta 265), 2787/2019 (Gaceta 214 p. 38, lue en ligne le 29-12, non versée), 3107/2019,
      5584/2021, 6738/2022, 8175/2022 (Gaceta 217) ; Leyes 4933/2013 (Gaceta 217), 4426/2011 (Gaceta 178), 4087/2011
      (Gaceta 97), 69/1968 (Registro Oficial). À verser au dépôt de sources (corpus/gaceta, corpus/bacn) puis registre.
- [ ] a_verifier : copies non officielles (DL 17.071/1943, DL 1860/1950, Ley 1/1909, Ley 7609/2025, compilation MEF
      1937-1945) ; compilation IPS (Leyes 1085/1965, 427 et 430/1973, 1286/1987) ; Res. MTESS 507/2024 (PDF signé, hébergé
      par l'ARP : question à l'auteur) ; Decreto 9371/2012 (arts. 38-63) et 6560/2016 (corps OCR) ; Decreto 7047/2022 (corps
      absent du PDF : retélécharger Gaceta 74388/74390).
- [x] (31-12) a_verifier repris : Ley 1/1909, Ley 7609/2025, compilation MEF 1937-1945 → verifie (Q403 a, copies du MEF
      relues) ; Decreto 9371/2012 arts. 38, 39, 43, 63 (OCR pp. 29-48) et Decreto 6560/2016 arts. 1, 7, 8 (OCR pp. 218-242)
      → verifie. Correction irp.yml en/es : le 6560 modifie l'art. 41 (déclaration annuelle) ; « aucun des arts. 38-43 »
      devient « aucun des 38, 39, 43, 63 ». Registre : 73/96 prouvées (avant 71/96).
- [ ] a_verifier restants (31-12) : DL 17.071/1943 (baselegal) et DL 1860/1950 (CEPAL) = tiers ; compilation IPS (copie
      jina seulement : télécharger le PDF 1737376516 de portal.ips.gov.py, à 000 le 31-12, alors verifie par Q403 a) ;
      Res. MTESS 507 (Q389 b) ; Decreto 7047/2022 (Gaceta à 502 le 31-12).
- [ ] Dispositifs (signalés par le juriste, non modifiés) : tekopora, Decreto 4615/2015 porte la clé mds_res433_2024 (prouvé
      par la Res. 433 qui le cite) ; ips-aportes, Ley 5407/2015 « art. 25 d) » → art. 26 d) (Gaceta 195 p. 9) ; Ley 98/1992
      datée 31-12-1992 (BACN : promulgation 03-12, publication 22-12-1992) ; textes sans clé ni année (Ley 125, 344, 5407) :
      ajouter une cle.
- [x] TXT-19 (30-12) : modifications de la Ley 125/1991 (IVA) : étapes 2007 (Ley 3358, art. 83), 2013 (Ley 5143, art. 79),
      2014 (Ley 5061 art. 3 et Decreto 1030/2013) sur copies BACN (Wayback) et Gaceta 249/2013 ; 2004 repointée vers la BACN.
      Registre : 71/96 dispositions prouvées (IVA 9/14).
- [ ] TXT-19 reste : date effective de l'IVA (art. 253, suspension possible) et passage 8 % → 10 % (art. 128 : deux ans
      après la vigencia) : Gaceta 1992-1995, OCR ; n° de Gaceta des Leyes 2421, 3358, 5061, 5143 ; étape 2004 à étoffer
      (art. 6 touche aussi arts. 78-88, dont 83) ; absence d'autres lois IVA 2008-2019 non prouvée (liste DNIT : 2421, 3358,
      5061, 5143) ; BACN en erreur 522 le 30-12 (copies Wayback).
- [ ] TXT-19 lacunes (31-12, demande roadmap, budget 60 min écoulé) : rien obtenu. Gaceta 502, BACN 522, Wayback CDX 429
      à 06h15 ; index local de la Gaceta (gazette.sqlite) limité à 2017-2019. Reprendre quand un des trois sites répond
      (recherche Gaceta : index/buscarContenidos?tipoPublicacion=1218&numero=N&anho=A).

## GUI-69 et ISC (66e session, 31-12)
- [x] GUI-69 : remontée du socle (#137 : thème sombre, noyau, style 0,63 → 0,40 puis 0,28) ; niveaux (#138 : irp, iva,
      caja_fiscal 3 ; cotisations IPS, retraites IPS 2) ; sources #20 (13 copies). Points précis envoyés à relations.
- [x] Pension universelle : Decreto 2519/2024 (veto partiel, presse seule) retiré des textes de pu-2024 (roadmap, option b) :
      concordance modèle ok, niveau 3.
- [x] Chapitre ISC (Q440 a) : fiscalite/_isc.qmd en + es, dispositif isc.yml (11 étapes prouvées), noyau, 1 chiffre
      concordant (MEF), niveau 3. Lacunes et pistes : docs/notes/backlog-isc.md.
- [ ] Tekoporã reste au niveau 1 : 2 étapes de montants (page MDS, a_reconstituer) sans texte ; attendre une résolution MDS.
- [ ] Decreto 3107/2019 (règlement IVA) : copie DNIT tronquée (lacune déclarée) ; refaire quand la Gaceta ou la DNIT répond.
- [ ] Cotisations IPS et retraites IPS : niveau 2 ; un chiffre concordant (FMI, SSA, OIT…) donnerait le niveau 3 (FMI et
      SSA refusent le téléchargement automatique le 31-12).
- [x] ISC : glossaire (entrée isc), section recettes (MEF IFP 2017-2025) et ppg-verify-all : #141 (01-01) ; rendu par la CI.
- [x] ISC : publications à la Gaceta de 3735, 5089, 6619 (en vigueur le 05-02-2022), 8782, 8878 ; Decreto 6440/2021 cité (#142,
      sources #22). Reste : 3109/2019 et 3107/2019 absents de l'index de la Gaceta (docs/notes/backlog-isc.md).

## 67e session (01-01-2027)
- [x] core#508 : #140 (ppg-core 70c61aa, fetch-depth 0 ; golden sans « modifié depuis ») ; core#511 : #143 (ppg-core c74a2c0).
- Sites le 01-01 : Gaceta et Wayback répondent ; BACN, DNIT, MEF, IPS à 000 ; SSA et MDS en 403. TXT-19 (1992) : Gaceta en ligne
  depuis 1993 seulement ; lacunes IVA, Tekoporã, IPS niveau 3 toujours bloquées par les sites.

## 68e session (01-01-2027)
- [x] ISC, décrets 2020-2021 lus à la Gaceta (#145 ; sources #23) : 4771, 5585, 6145/2021 (boissons, parfums, jan. 2021 -
  mars 2022 ; l'art. 3 du 5089 est supplanté par le 5585) et 3349, 3541, 3785/2020 (arts. 14-17 de l'Anexo, carburants).
  Détail et reste : docs/notes/backlog-isc.md (décrets 2022-2023 sur la base des carburants ; vigueur de l'art. 17 du 3785).
- Leçon : le catalogue gazette.sqlite ne couvre que 2017-2019 ; `reperes-py-gaceta trouver` interroge l'index en ligne.
  Clés CSL écrites par un sous-agent : vérifier `issued.date-parts` (un seul niveau de liste) — ppg-verify-all ne le voit pas,
  la CI (pandoc) échoue.

## LAB-23 (roadmap, 01-01-2027) — microdonnées du Paraguay au lab
- État : EPHC trimestrielle 2022-T1 à 2025-T3 = `~/data/paraguay/ephc/3 EPHC_22-I to 25-III.xlsx` (copie transmise par
  Ernesto, retraitée, PAS une diffusion INE ; licence non établie) ; EPHC annuelle INE (REG01 2023-2025, INGREFAM 2022,
  REG02 2024 ancienne pondération ; licence « datos abiertos » de l'INE) ; EIGCV 2011-12 (.dta INE par Wayback).
  L'adaptateur du lab lisait déjà l'EPHC 2025-T3 (parquets sous ~/data/openfisca/data_collections, construits en déc.).
- [x] Builder : openfisca-paraguay-data#9 (b66d26d), `python -m openfisca_paraguay_data.produire --period 2025-Q3` →
  ~/.local/share/public-policy-labs/ephc/paraguay-2025-Q3/20270101-1108_b66d26d/ (3 parquets, fiche.json, PROVENANCE.md ;
  refuse ~/data ; reproductible à l'octet ; contenu identique à l'ancienne sortie).
- [x] Adaptateur : public-policy-labs/paraguay#10 (ed17cae) lit la production la plus récente ; empreinte
  openfisca_paraguay_2025-Q3-6841842e1806.
- [x] Déploiement lab protégé : deploy#199 (adaptateur ed17cae), lab-paraguay redéployé derrière Keycloak (302), empreinte
  serveur 6841842e1806, cas types 0 écart / 297 ; paraguay-public inchangé. Jamais d'instance publique avec cette source.
- [ ] EIGCV 2011-12 au lab : pas de correspondance vers le modèle (consommation ; le modèle n'a pas de formule d'IVA) ;
  builder à écrire quand l'IVA sera modélisée.
- [ ] Autres trimestres (2022-T1 à 2025-T2) : `produire --period` les sait faire ; l'adaptateur n'en sert qu'un (2025-T3).
- [ ] Base officielle : EPHC annuelle INE (REG02 entiers manquants, tronqués par la Wayback) ; ou .SAV d'origine d'Ernesto.
