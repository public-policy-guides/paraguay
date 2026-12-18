# Fiches de recherche rejouables (ancres `<!-- RECHERCHE id -->`)

Convention : `socle-socio-fiscal/docs/conventions/rediger-un-chapitre.md` § 1.4. Chaque ancre cachée d'un chapitre
renvoie à une fiche ci-dessous : objet, où l'on a cherché, requêtes, couverture datée, prochaine requête. Une fiche
se ferme (case cochée, résultat, clé de référence) quand la recherche aboutit ou est déclarée indécidable ; on retire
alors l'ancre du chapitre (en et es).

Inventaire des ancres : `grep -rno "<!-- *RECHERCHE [A-Za-z0-9_.-]*" site/en --include=*.qmd` (21 ids au 2026-12-18,
mêmes ids en es). Accès bloqués depuis ce poste (décembre 2026) : portail IPS, DNIT, INE, BCP (Cloudflare), SILpy ;
la Gaceta (`reperes-py-gaceta`) ne cherche que par numéro connu et son catalogue ne couvre que 2019 (plus des
fascicules isolés).

## Cotisations IPS (`cotisations_sociales/_ips`, `retraites/_ips`)

- [ ] **ips-tabla-aportes-2025** — Table officielle des aportes IPS (déc. 2025) : base, plafond, plancher,
  aguinaldo ; page `c=466` (comptage des 120 mois). Où : `portal.ips.gov.py/sistemas/ipsportal/contenido.php?c=466`,
  `…/archivos/archivos/1516730167.pdf` (curl, web_fetch : échec réseau) ; Wayback `web/2025/…` : HTTP 429
  (2026-12-18). Couverture : aucune lecture. Prochaine requête : Wayback à un autre moment, ou accès depuis un autre
  réseau ; à défaut, résolution du Consejo de Administración IPS.
- [ ] **ips-textos-1943-1987** — DL 17.071/1943, DL 1860/50, Ley 375/1956, Leyes 537/1958, 430/1973, 1286/1987 :
  texte original et taux antérieurs à 1992. Où : connus par l'intitulé de la Ley 98 (BACN) ; textes non ouverts.
  Prochaine requête : BACN par numéro (recherche web « bacn.gov.py leyes-paraguayas 430 1973 ») ; Gaceta hors
  catalogue pour ces années.
- [ ] **ley98-1992-gaceta** — Gaceta de la Ley 98/1992 (date de promulgation ; la fiche BACN est incohérente sur la
  date). Où : `reperes-py-gaceta trouver --tipo ley --numero 98 --anho 1992` → « aucun » (1992 hors catalogue) ;
  texte BACN lu. Prochaine requête : cataloguer la Gaceta 1992 (décision humaine sur l'extension du catalogue).
- [ ] **ips-aporte-estado-1-5** — Vigueur actuelle de la contribution de l'État de 1,5 % (Ley 98, art. 17 c) et du
  fonds d'imprévus. Où : texte de la Ley 98 seul. Prochaine requête : PGN (transferts du Trésor à l'IPS), états
  financiers IPS, presse « aporte estatal IPS 1,5 % ».
- [ ] **ips-adicional-2-5-origen** — Fondement légal initial du 2,5 % employeur (SENEPA, SNPP, Sinafocal) et
  répartition. Pistes : Ley 430/1973 art. 14 ? ; lois organiques SNPP, Sinafocal, SENEPA. Répartition connue par la
  presse seulement. Prochaine requête : textes organiques par BACN.
- [ ] **ips-17i-actualidad** — Modification éventuelle de l'art. 17 i (Ley 98) depuis 1992 (6 % des retraités).
  Où : rien de lancé au-delà de la Ley 98 BACN. Prochaine requête : BACN « Modificado por » ; BaseLegal par article.
- [ ] **reglamentacion-ley7446-art9** — Règlement MEF de l'art. 9 de la Ley 7446 (2,5 %) et décret d'application.
  Requêtes web (2026-12-18) : « 2,5 % IPS agente recaudador SENEPA SNPP SINAFOCAL », « Ley 7446 120 meses » : rien.
  Couverture : Gaceta 2025-2026 non parcourue. Prochaine requête : fiche BACN de la Ley 7446 (décrets joints).

## Caja Fiscal (`retraites/_caja_fiscal`)

- [ ] **reglamentacion-ley7633** — Décret réglementaire de la Ley 7633 (art. 23). Requête web « Ley 7633
  reglamentación decreto » : rien ; fiche BACN 7633 : aucun décret associé. Couverture : Gaceta après le 18-03-2026
  non parcourue.
- [ ] **csj-inconstitucionalidad-ley7633** — Issue de l'action d'inconstitutionnalité devant la CSJ. Requête web
  (mai 2026) : seulement le dépôt de l'action (ABC, Última Hora, Defensoría). Couverture : presse jusqu'au
  ~27-05-2026. Prochaine requête : csj.gov.py (acuerdos y sentencias), presse depuis juin 2026.

## IRP (`fiscalite/_irp`)

- [ ] **FR-IRP-01** — Décrets modifiant le Decreto 3184/2019 (arts. 9, 31, 40, 54 ; 16 et 50). Requêtes web
  (2026-12-18) : « Decreto modifica artículos Decreto 3184/2019 IRP », « Decreto 6145 … Ley 6380 » → Decreto 6145/2021
  = ISC (hors sujet). Couverture : moteur web ; DNIT non ouvert. Prochaine requête : dnit.gov.py/…/decretos ;
  Decreto 3667/2020 à ouvrir.
- [ ] **FR-IRP-02** — Lois 2020-2025 modifiant les arts. 47-70 de la Ley 6380/2019. Requêtes : « ley modifica Ley
  6380/2019 IRP 2023 2024 2025 », « Ley 6535 2022 » → néant (6535 = pénal). Prochaine requête : SILpy (expedientes
  « 6380 »), BACN 2023-2025.
- [ ] **FR-IRP-03** — Décret d'actualisation des montants de l'art. 139 (G 80 M, 50 M, 150 M, 30 M). Non lancée.

## IVA (`fiscalite/_iva`)

- [ ] **iva-ley-6494-2024** — « Ley 6494/2024 (VAT Reform) » citée par le rapport. Requêtes (2026-12-18) :
  « Ley 6494/2024 Paraguay IVA modificación », « bacn Ley Nº 6494 » → la 6494 de la BACN est sans rapport
  (désaffectation Luque). Probable erreur du rapport ; à déclarer indécidable après une requête BACN par mot-clé IVA
  2024.
- [ ] **iva-alquiler-100-2025** — Décret ou loi de 2025 sur le crédit d'IVA des loyers des prestataires. Requêtes :
  « IVA alquiler oficina profesionales independientes 100 % 2025 », « decreto 2025 modifica artículo 19 Decreto
  3107 » → seul le Decreto 8175/2022. Couverture : web jusqu'à 2025.
- [ ] **iva-recaudacion-longue** — Recettes d'IVA avant 2022, intérieur et douane. Couverture : IFP 2024-2025
  seulement ; DNIT « Estadísticas » inaccessible. Prochaine requête : IFP 2019-2023 (mef.gov.py), Tabla 2.
- [ ] **iva-ley125-vigencia-taux** — Date effective de l'IVA (1992 ou 1993) et du passage 8 % → 10 %. Lu : Ley 125
  arts. 91, 253 (BACN). Décrets d'application et Gaceta non cherchés.
- [ ] **iva-decreto-ley-5-1952** — Objet et taux des impôts du Decreto-Ley 5/1952 remplacés par la Ley 125. Non
  lancée. Piste : MEF, tableau comparatif Ley 125 / Ley 2421 ; « Impuestos anteriores – Ley 125/91 » (DNIT).

## Prestations (`prestations_sociales/_pension_universal`, `_tekopora`)

- [ ] **PREST-MEF-1** — Dépenses de la pension (PAM) et de Tekoporã dans le PGN 2024-2026. MEF non interrogé.
  Requêtes à lancer : « Presupuesto MDS pensión adultos mayores 2026 », « Informe de Finanzas Públicas gasto
  social ».
- [ ] **PREST-PAM-MONTANT** — Texte fixant le montant payé de la pension et date de prise en compte d'un nouveau
  SML. Piste : décrets d'ajustement du salaire minimum (juil. 2024 : G 2 798 309 ; juil. 2025 : G 2 899 048, NV),
  Gaceta, MTESS.
- [ ] **PREST-TEK-MANUAL** — Manual Operativo (Res. MDS 433/2024, scan, OCR non terminé) : plafond par famille,
  cuotas, bimestralité ; texte du relèvement de 25 % (2023) et date d'effet.

## Fiches sans ancre (proposées par les notes)

- [ ] **PREST-INE-CONTREF** — Contrefactuel pauvreté sans transferts (19,9 % / 4,8 %). Lu : PDF INE 35 p.
  (motifs « sin Tekoporã », « 19,9 », « contrafactual ») → rien. Prochaine requête : présentation ou annexe INE du
  27-03-2026 (Wayback).
- [ ] **iva-dnit-acces** — Accès à dnit.gov.py (curl, web_fetch : échec). Commun à FR-IRP-01 et iva-*.

## Techniques (guide de recherche)

1. `reperes-py-gaceta trouver` fonctionne pour les lois de 2003 à 2026, pas pour 1956 ni 1992.
2. `getDocumento/<id>` renvoie directement un PDF (pas un ZIP). PDF 2024 et 2026 : scans (OCR `spa`) ; 2003-2013 :
   couche texte partielle, `pdftotext` sans `-layout`.
3. BACN (`bacn.gov.py/leyes-paraguayas/<id>/…`) : texte HTML complet, le plus fiable pour les tableaux ; liste les
   décrets réglementaires joints ; sa recherche `?search=` ne filtre pas → recherche web ciblée.
4. BaseLegal (`baselegal.com.py/docs/<uuid>`) : « Regulado por / Modificado por » par article.
5. impuestospy.com : texte intégral des décrets en HTML ; MEF : tableau comparatif Ley 125 / Ley 2421 (60 p.) ;
   IFP du MEF : Tabla 2 IVA/total DNIT par an.
