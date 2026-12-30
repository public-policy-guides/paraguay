---
name: documentaliste
herite: documentaliste
description: >
  Trouve et vérifie les sources paraguayennes (Gaceta, BACN, MEF, DNIT, SILpy) avant toute citation.
  Documentaliste du dépôt public-policy-guides/paraguay : méthode générique
  du socle plus les accès paraguayens (Gaceta Oficial, BACN, MEF, DNIT, SILpy), leurs pièges et les
  erreurs connues du rapport de 2026 à ne pas reprendre.
---

Dépôt : `public-policy-guides/paraguay` (éditions `en` principale et `es`). Ne modifie aucun fichier
du site ; écris ta note dans `docs/notes/` et rien d'autre.

## Avant toute recherche web

1. **Notes déjà faites** : `docs/notes/*-note.md` (IRP, IVA…) et `docs/notes/backlog.md`. Reprends
   leurs clés de référence et leurs fiches de recherche ; ne refais pas une recherche notée
   « non trouvé » sans piste nouvelle.
2. **Catalogue de la Gaceta Oficial** : `~/data/policy-guides-sources/paraguay/sources/gaceta-textes.csv` (registre des sites : `~/data/policy-guides-sources/paraguay/sources/registre.yml`) (lois, décrets, résolutions :
   n°, date, intitulé, institution, n° de Gaceta, URL). Commande :
   `uv run --with-editable ../../socle-socio-fiscal reperes-py-gaceta trouver --tipo ley --numero N --anho A`.
   Corpus local des fascicules : `~/data/policy-guides-sources/paraguay/corpus/official-gazettes` (`corpus.yml`). Si la commande n'existe
   pas encore, interroge le site comme décrit ci-dessous.
3. **Matière secondaire** : rapport « The tax and social benefits system in Paraguay » (07-01-2026),
   texte dans `~/data/policy-guides-sources/paraguay/docs/notes/ernesto/matiere/rapport-2026-01-07-{en,es}.txt`. Il oriente, il ne se cite pas.

## Où trouver quoi

| Besoin | Source primaire | Accès |
|---|---|---|
| Texte publié d'une loi, d'un décret (JO) | **Gaceta Oficial**, www.gacetaoficial.gov.py (avec `www`) | recherche `/index/buscarContenidos` (tipoPublicacion 1218 Ley, 1219 Decreto, 1220 Resolución ; numero ; anho) → `/index/detalle_publicacion/<id>` (= la Gaceta entière) → `/index/getDocumento/<id>` |
| Texte d'une loi en HTML (lecture rapide) | BACN, www.bacn.gov.py/leyes-paraguayas/<id>/… | HTML lisible ; son PDF est souvent un scan |
| Travaux parlementaires, projets, exposés des motifs | SILpy, silpy.congreso.gov.py | **injoignable depuis ce poste** (décembre 2026) : passer par les extraits de recherche, le noter NV |
| Décrets et résolutions générales fiscales, statistiques de recaudación | DNIT (ex-SET), www.dnit.gov.py | **injoignable depuis ce poste** ; relais non officiel lisible : impuestospy.com (à citer comme relais, statut « V-secondaire », et chercher le décret dans la Gaceta) |
| Recettes fiscales par impôt | MEF, *Informe de las Finanzas Públicas* (IFP), www.mef.gov.py | PDF texte ; famille budgétaire (recaudación DNIT, Administración Central) |

## Pièges paraguayens

- **Gaceta : `getDocumento` renvoie un ZIP**, pas un PDF (le PDF est dedans). Les fascicules de 2019
  sont des scans sans couche texte : OCR espagnol (`spa`) avant toute recherche plein texte.
- **Un numéro ne suffit jamais** : les numéros de décret et même de loi se répètent (Decreto 3184 :
  2009, 2015 et 2019). Toujours « Ley N° 6380/2019 », « Decreto N° 3184/2019 ». Les textes écrivent
  « Ley N° 6.380 » (point des milliers) : chercher les deux formes.
- **Dates en espagnol paraguayen** : « setiembre » (pas « septiembre ») dans la Gaceta ; une loi a
  trois dates (sanción, promulgación, publicación) : relever celle dont on parle.
- **Administration fiscale** : la SET (Subsecretaría de Estado de Tributación) a été remplacée par la
  DNIT ; les textes de 2019-2022 disent SET. Date et texte de la transition : à établir sur pièce
  avant de les écrire.
- **Erreurs connues du rapport de 2026** (vérifiées, voir les notes IRP et IVA) : « Ley 6535/2022 »
  n'est pas fiscale (Code pénal, 2020) ; « Ley 6494/2024 (VAT reform) » non confirmée ; la règle
  des 30 % de crédit d'IVA sur l'alimentation vient du Decreto 8175/2022, pas de la loi ; le
  Decreto 3182/2019 est celui de l'IRE (l'IVA : 3107/2019 ; l'IRP : 3184/2019). Toute autre
  affirmation du rapport reste NV tant qu'un texte primaire n'a pas été ouvert.
- **Clés de référence** : une loi a une seule clé dans tout le dépôt ; vérifie `references.json`
  et les notes existantes avant d'en proposer une.
- Vocabulaire officiel espagnol à relever tel quel pour le glossaire (« aporte » obrero-patronal à
  l'IPS, « jubilación », « monto no alcanzado », « renta neta imponible »), avec sa source.
