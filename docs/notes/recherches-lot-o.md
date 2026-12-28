# Lot O — Resolución General N° 69/2020 (DNIT), 2026-12-26 (40e session)

## Accès
- Site DNIT injoignable en direct (curl 000), comme SET, SILpy, IPS, BACN, MTESS ; Wayback « Temporarily Offline ».
- **Passerelle r.jina.ai** : `https://r.jina.ai/https://www.dnit.gov.py/documents/d/global/resolucion-general-n-69_2020_-irp`
  rend le PDF officiel en texte (« Title: 05_11_RG IRP Ver. final », « Number of Pages: 18 », publié sur le site le
  15-05-2023). Copie : `~/data/policy-guides-sources/paraguay/corpus/dnit/rg-69-2020-irp-dnit.jina.md` (registre, entrée « DNIT — normativa »).
  Statut : V-primaire (texte officiel du site de l'administration ; conversion automatique, pas l'image).
- Piste à réutiliser : r.jina.ai ouvre aussi le portail DNIT (page d'accueil lue) → autres R.G. et statistiques DNIT.

## Constats (texte entier, arts. 1-42)
1. **Pensions contributives** : aucune clause sur les jubilaciones/pensiones comme revenu. Deux mentions seulement :
   - art. 27 (documents de revenus IRP-RSP) : liquidations de salaire, « regímenes de incentivos de retiros » des
     fonctionnaires, viáticos, factures — **aucun document de pension** ;
   - art. 35 (information de tiers) : les cotisations du travailleur « al régimen de jubilaciones y pensiones » sont
     exclues du sueldo que les grandes et moyennes entreprises déclarent.
   → Avec Ley 6380 art. 56 n° 8 et Decreto 3184 Anexo art. 10, les **trois couches** sont lues ; aucune ne dit si
   les pensions contributives sont imposables ou exonérées. Option A « non établi » maintenue ; la réserve « R.G. 69
   non lue » de py-j8 est **levée** (il ne reste que : pratique administrative, consultas vinculantes DNIT non lues).
2. **Retenues** : aucun agent de retenue sur salaires ordinaires. Art. 6 : mutuales (excédents, IRP-RGC, 100 %, pago
   único) ; art. 30 : contribuables IRP-RSP indépendants agents de l'INR pour des services de non-résidents ; art. 31 :
   aguinaldo des diplomates/militaires à l'étranger exclu de la retenue « prevista en el artículo 63 del Anexo »
   (cite « Arts. 63 y 64 del Anexo » ; le lot L avait lu l'art. 64).
3. **Déclaration** : Formulario 515 (IRP-RSP, code 715), échéance du 3e mois (art. 28) ; Formulario 516 (IRP-RGC,
   716) ; disponibles dans Marangatu au 1-12-2020 (art. 40). Vigueur : lendemain de la publication (art. 41) ; date de
   publication non lue (communiqué SET du 09-11-2020 cité par le moteur, non ouvert).
4. **Loyers** (art. 3) : renta = cuotas efectivamente cobradas dans l'exercice, hors IVA.
5. Autres : art. 16 (subsides de maladie, scolarité, famille, mariage, maternité = renta gravada) ; art. 26 (dépenses
   non déductibles) ; art. 29 (cessation de l'obligation de déclarer) ; art. 37 (inscription d'office).
   Aucun montant ni plafond nouveau (MNA = G 80 M rappelé, art. 1).

## Intégration (en + es)
- `_irp` : item 6 (retenues, formulaire 515), paragraphe « Between 2020 and 2026 » (arts. 7, 27-28, 40-41),
  paragraphe des pensions contributives (arts. 27, 35), loyers RGC (art. 3) ; TODO correspondants remplacés.
- `dispositifs/irp.yml` (article/lecture de rg69_2020) ; note de `rg69_2020` dans les trois references.json.

## Reports
- Consultas vinculantes / FAQ DNIT sur l'IRP des pensions (par r.jina.ai) : seule voie encore ouverte sur la pratique.
- Date de publication de la R.G. 69 (communiqué SET 09-11-2020).
- Statistiques DNIT (contribuables IRP, TODO l. 162 de `_irp`) : tenter le portail par r.jina.ai.
