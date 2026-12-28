# Arbitrage — cotisation IPS du salarié dans l'IRP-RSP

Date : mode arbitrage, lecture seule. Statut des sources : texte de la Ley 6380/2019 lu sur BACN (fiche 9332), V-secondaire (la Gaceta n'a pas été rouverte pour cet arbitrage).

## Constat
- Lecture A (notre note, `fiscalite-irp-note.md` §8 n°6) : art. 63 exclut la cotisation du travailleur de la renta bruta.
- Lecture B (MICROPAR §3) : cotisation salarié = egreso deducible, art. 64 num. 5. Le modèle openfisca-paraguay (`irp_servicios_gastos_deducibles = ips_aporte_empleado + otros`) suit B.

## Droit
- Art. 63, al. 2 : « Para la determinación de la renta bruta se excluirán las prestaciones realizadas directamente a entidades prestadoras de servicios médicos por parte de empleadores a favor de sus empleados y los aportes del trabajador al régimen de jubilaciones y pensiones, o al sistema de seguridad social creado o admitido por ley. »
- Art. 64 num. 5 : « El aporte patronal a favor del trabajador realizado al Sistema de Seguridad Social creado o admitido por ley o Decreto - Ley. Se incluye en este concepto, los aportes realizados por prestadores de servicio personal independientes a un sistema privado de seguridad social aprobado por ley. »
- Art. 62, al. final : « …una vez que el total de sus ingresos brutos gravados en dicho concepto, computados desde el 1 de enero de ese año, sea superior a G. 80.000.000… »
- Decreto 3184/2019 art. 60 (relais impuestospy.com, V-secondaire) : seuil exprimé en « ingresos gravados relacionados a la prestación de servicios personales » ; art. 62 : cessation si le contribuyable « no supere el monto de G. 80.000.000 » deux exercices consécutifs.
- Indices (non preuves) : consulta DNIT non vinculante « IRP-RSP Deducibilidad de aportes voluntarios » (cite l'art. 63 pour les aportes du trabajador) ; Vouga Abogados, nov. 2024 (« exclusion … établie à l'article 63 ») ; blueliftai.tech.

## Décision : lecture A retenue
Le texte est explicite : le num. 5 de l'art. 64 ne vise que le « aporte patronal » (et les indépendants à un système privé). Le salarié (9 %) est exclu **de la renta bruta** (art. 63), il n'est pas une déduction de l'art. 64. B repose sur une lecture erronée du num. 5.

## Conséquences
1. **Seuil** : l'art. 62 vise les « ingresos brutos gravados » ; la part exclue par l'art. 63 n'est pas gravée. Le test porte donc sur le brut **après** exclusion IPS (lecture la plus cohérente ; Decreto art. 60 : « ingresos gravados »). Pas d'énoncé explicite « après IPS » : certitude moyenne sur ce point précis.
2. **Revenu net** : renta bruta = ingresos − IPS ; renta neta = renta bruta − egresos art. 64 (hors IPS salarié).
3. **Exemple MICROPAR** (8 M/mois, dépenses 40 M) : brut 96 M ; IPS 9 % = 8,64 M ; renta bruta 87,36 M (> 80 M, imposable) ; renta neta = 87,36 − 40 = **47,36 M** ; IRP = 47,36 M × 8 % (sous le 1er palier de 50 M) = **3 788 800**. Résultat numérique **identique** à B pour ce cas (la soustraction est la même) ; la différence ne joue qu'au seuil et dans les plafonds : dons plafonnés sur renta bruta (Decreto art. 57, à relire), seuil 80 M. Cas sensible : brut entre 80 M et 87,9 M (brut × 0,91 ≤ 80 M, c.-à-d. brut ≤ 87 912 088) : non imposable en A, imposable en B/modèle.
4. **Modèle openfisca-paraguay** (`irp_servicios.py`) :
   - `irp_servicios_ingreso_bruto_anual` : `salario + independiente − ips_aporte_empleado` (renta bruta art. 63) ; renommer/libeller « renta bruta ».
   - `irp_servicios_gastos_deducibles` : retirer `ips_aporte_empleado` ; ajouter l'aporte patronal (art. 64 num. 5) et, pour indépendants, l'aporte à un système privé, s'ils existent comme variables.
   - `irp_servicios_base_imponible` : le test `ingreso > mna` reste, mais sur la renta bruta nette d'IPS.
   - Tests à ajuster : seuil à 87 912 088 de brut.

## Certitude
Élevée sur la règle (A) ; moyenne sur le seuil après IPS (texte parle de « ingresos brutos gravados », pratique DNIT non vue). Un salarié du secteur privé ne peut en pratique pas avoir de « aporte patronal » déductible à son propre titre : le num. 5 vise l'employeur-contribuable ou la déduction par un indépendant ; ne pas coder l'aporte patronal pour un salarié.

## Reports et lacunes (backlog)
- Ouvrir la Gaceta (Ley 6380, art. 62–64) pour passer de V-secondaire à vérifié.
- Lire le Decreto 3184/2019 (Anexo) sur la Gaceta et la R.G. 69/2020 (DNIT injoignable) : formulaire 735 / traitement du seuil.
- Chercher la doctrine DNIT sur « ingresos brutos » du seuil (consulta vinculante).
- Corriger MICROPAR (§3 : IPS en num. 5) via retour au projet.
- Vérifier le plafond des dons (Decreto art. 57) : base renta bruta ou ingresos ?

## Mise à jour du 2026-12-26 (41e session)

Lecture A **confirmée par l'administration** : consulta vinculante « IRP — Ingresos percibidos considerados para el IRP »
(SET, PDF mis en ligne le 2-05-2023 ; clé `dnit-cv-irp-ingresos-aporte`) : salaire G 7 200 000 × 12 − aporte 9 %
= G 78 624 000 < G 80 000 000 → pas d'inscription ; le seuil se teste après exclusion de l'aporte (arts. 62-63 Ley 6380 ;
art. 60 Anexo 3184). Portée : vincule l'administration envers le seul consultant. Certitude : moyenne → forte.
Copie : ~/data/policy-guides-sources/paraguay/corpus/dnit/consultas/cv-irp-ingresos-percibidos-aporte.jina.md.
