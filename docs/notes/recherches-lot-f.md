# Recherches — lot F (juriste, 2026-12-18)

Agent `juriste` en lecture seule, budget de 30 min. Accès le 2026-12-18. Les extraits des points 1 et 4 ont été
recontrôlés par la session principale : `/tmp/prest/decreto.txt`, l. 264-268 (copie non durable) ; page BACN de la
Ley 6380 téléchargée, extrait de l'art. 41 retrouvé.

## 1. Decreto 3139/2024, art. 6 — V (Gaceta Oficial n° 265, 26-12-2024)

Pièce : ZIP de la Gaceta, scan passé à l'OCR. Il n'est plus nécessaire de citer la copie MDS. Un index vLex
confirme la publication au 26-12-2024.

Art. 6°, « De la incorporación automática de los destinatarios » : « Cuando la persona adulta mayor cumpla la edad
establecida en la Ley será incluida de forma automática en un listado de potenciales destinatarios. Esto, sin
embargo, no implicará el pago automático de la pensión universal. » Le même article donne au MDS 60 jours pour
vérifier les conditions, par croisement de bases de données (Registro Civil, Policía, DNIT, IPS…).

**Suite** : dans `prestations-pension_universal-plan.yml` et dans le chapitre, remplacer « inscription » par
« listado de potenciales destinatarios » ; citer la Gaceta n° 265.

## 2. IVA : date du passage de 8 % à 10 % — NV, inchangé

Le mécanisme reste celui de la Ley 125/1991, arts. 91 et 128 (lot E). Les recherches sur un décret de mise en
vigueur ou de suspension (art. 253, 1992-1995) n'ont rien donné, et la Gaceta 1992-1995 est hors catalogue.
**Indécidable depuis ce poste.** Pistes non ouvertes : la mention « Modificado por » de l'art. 91 sur BaseLegal,
le Cadep (fetch en échec), la page DNIT « Impuestos anteriores Ley 125/91 » (injoignable).

## 3. Ley 7446/2024 — V (Gaceta Oficial n° 269, 30-12-2024)

PDF de la Gaceta, 7 pages, sur un relais stable : https://grupovierci.brightspotcdn.com/e5/7e/a61a019d48309abaf0384fb0698e/ley-7446.pdf
(lu par OCR). La fiche SILpy 145203 donne la sanction (18-12-2024) et le Mensaje PE 180/2024.

**La loi ne fixe pas le taux patronal général.** Contenu :
- art. 7 : insère l'art. 17 bis du Decreto-Ley 1860/1950, qui crée un « aporte adicional del empleador del 2,5 % »
  (l'IPS en est l'agent recaudador pour le MSPyBS et le MTESS) ;
- art. 9 : affecte ce 2,5 % au Fondo de Enfermedad-Maternidad de l'IPS, progressivement sur 5 ans (+0,5 point par
  an à partir de l'exercice suivant la promulgation) ;
- art. 8 (nouvel art. 24 du Decreto-Ley) : le fonds est financé à 12 % des salaires, avec une montée sur 5 ans à
  partir de 10 % ; les frais d'administration sont financés à 1 % ;
- art. 6 : la période de référence passe de 36 à 120 mois ;
- art. 12 : la loi entre en vigueur le lendemain de sa publication.

**Suite (modèle)** : dans `tasa_empleador_general.yaml`, rattacher le taux général (16,5 %) à l'art. 17 du
Decreto-Ley 1860/1950 modifié (Ley 98/1992), à relire, et non à la Ley 7446. Mettre la Ley 7446 sur le 2,5 %
additionnel. Le chapitre IPS cite-t-il ce 2,5 % ? À contrôler (« NV bloquant : fondement du 2,5 % » au backlog).

## 4. Ley 6380/2019, art. 41 — V (BACN)

https://www.bacn.gov.py/leyes-paraguayas/9332/ley-n-6380-de-modernizacion-y-simplificacion-del-sistema-tributario-nacional
— art. 41, « Contribuyentes y Responsables », dernier alinéa : « El monto del impuesto determinado tendrá carácter de
pago único y definitivo, cuando el accionista o socio sea una persona física residente en el país, o sea una persona
o entidad no residente en el país. » L'article prévoit aussi la retenue à la source et un crédit pour la personne
morale bénéficiaire (non remboursable, sans péremption).

Le caractère « único y definitivo » vaut donc **aussi pour le non-résident**.

## 5. R.G. 69/2020 (SET, IRP) — V partiel

SET, Viceministro de Tributación, Asunción, 5-11-2020 : « Por la cual se reglamentan las disposiciones relativas al
IRP y se aprueban los formularios de declaraciones juradas ». Visas : Ley 6380 ; Decretos 2787/2019 et 3184/2019 ;
R.G. 35, 36, 38 et 42/2020 ; Dictamen DEINT/PN 68 du 29-10-2020.

Articles 1 à 7, lus sur le relais vLex (V-relais) :
- art. 1 : définitions (MNA = ₲ 80 M, arts. 62 et 69 de la loi) ;
- art. 2 : anticipo de herencia ;
- art. 3 : loyers, hors IVA ;
- art. 4 : sociedad conyugal ;
- art. 5 : dividendes décidés jusqu'au 31-12-2019 et perçus à partir du 1-1-2021, retenue de 100 %, pago único y
  definitivo ;
- art. 6 : mutuelles agents de retenue ;
- art. 7 : documentation.

Le reste est derrière un paywall. Le PDF de la DNIT
(https://www.dnit.gov.py/documents/d/global/resolucion-general-n-69_2020_-irp) est injoignable d'ici.

## Reports et lacunes

- R.G. 69/2020 : lire les arts. 8 et suivants, les formulaires et les annexes ; vérifier la date de publication
  (ouvrir le PDF de la DNIT depuis un autre réseau).
- IVA : le décret de mise en vigueur et la Gaceta 1992-1995 manquent toujours.
- Base légale du taux patronal général : relire l'art. 17 du Decreto-Ley 1860/1950 modifié par la Ley 98/1992.
- `reperes-py-gaceta` n'a pas pu être lancé par l'agent (« Failed to spawn »).
