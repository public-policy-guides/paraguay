# Caja Fiscal : cotisations (aportes) et prestations (jubilaciones) — relevé dans les IFP du MEF

Ce document est un relevé de travail. La série candidate est dans `caja-fiscal-flux-candidat.csv`, avec 58 valeurs, toutes au statut `lu`.
Les PDF se trouvent dans `~/data/policy-guides-sources/paraguay/corpus/mef/` et le texte a été extrait avec `pdftotext -layout`.
Toutes les valeurs sont en miles de millones (mm) de PYG courants, sauf mention contraire. Aucune valeur n'est calculée.

## 1. Sources et pages

| Édition | Section / tableau | Années | Page PDF | Page imprimée |
|---|---|---|---|---|
| ifp-pgn2019 | §1.9, Cuadro Nº 1.9.1 « Flujo de ingresos y gastos de la Caja Fiscal. Periodo 2010-2017 » | 2010-2017 | 47 | 40 |
| ifp-pgn2020 | §1.8, Cuadro Nº 1.8.1 (même titre, 2010-2018) ; texte du 13º haber p. 44 | 2010-2018 | 43 (texte 44) | 36 (37) |
| ifp-pgn2021 | §1.8, Cuadro Nº 1.8.1 (2010-2019) ; l'observation et le texte continuent p. 47 | 2010-2019 | 46 (47) | 38 (39) |
| ifp-pgn2022 | §1.8.2 : déficit global en USD uniquement (2020 : USD 150 M ; 2021 jan-sept : USD 130 M) | — | 56 | 48 |
| ifp-2023 | §1.8.2 : USD uniquement (2021 : USD 167 M ; 2022 jan-juil : USD 85 M) | — | 53 | 53 |
| ifp-2024 | aucun tableau de flux de la Caja Fiscal | — | — | — |
| ifp-2025 | Tabla 34 « Flujo de Caja de Jubilaciones (Miles de millones de PYG) », source DGPMF | 2025 (2026E-2031E exclus) | 69 | pas de folio en pied (sommaire = 69) |
| ifp-2025 | Tabla 33 « Evolución de los saldos de cada sector 2021-2025 (millones de USD) » | 2021-2025 | 67 | idem |
| ifp-2025 | Tabla 35 : déficit de la Caja Fiscal 2025 = -0,8 % du PIB (concorde avec la Tabla 33) | 2025 | 71 | idem |
| ifp-2026 | Tabla 33 « … 2021-2026P (M de USD) » ; 2026P est exclu | 2021-2025 | 94 | 73 |

Valeurs retenues : pour chaque année, celles de la **dernière édition** qui la publie.

- 2010-2019 : ifp-pgn2021.
- 2025 en PYG : ifp-2025, Tabla 34.
- Soldes en USD et en % du PIB 2021-2025 : ifp-2026, Tabla 33. Ces valeurs sont identiques à celles d'ifp-2025.

Colonnes du Cuadro 1.8.1 :

- « Contribuciones (1) » correspond à `cajafiscal.aportes` ;
- « Transferencias (2) » correspond à `cajafiscal.jubilaciones` ;
- « Déficit/Superávit (1)–(2) » correspond à `cajafiscal.saldo` ;
- « % Del PIB » correspond à `cajafiscal.saldo_pib`.

## 2. Périmètre (note du Cuadro, texte intégral)

Texte d'ifp-pgn2021, p. 46-47 :

> Observación: No se incluyen “Otras transferencias” en concepto del 13º haber para todos los programas que se honran con fuente 10. (La Caja Fiscal publica sin este concepto. Con dicho concepto, los pagos por jubilaciones y pensiones del año 2019 ascienden a G. 3.382 mil millones). Fuente: Dirección de Estudios Económicos (SSEE) y Dirección de Jubilaciones y Pensiones (SSEAF).

Le texte qui suit le Cuadro précise ce périmètre : « se reportan los flujos operativos de la Caja, a lo cual se suma una transferencia que el Tesoro Nacional ejecuta en el mes de diciembre para el pago del 13º haber ».

**Périmètre de 2010 à 2019** :
- flux opérationnels de la Caja Fiscal (DGJP) pour les 6 régimes ;
- côté civil : Administración Central, Magisterio, Docentes Universitarios et Magistrados ;
- côté non civil : FF.AA. et Policía ;
- **sans** le 13º haber (aguinaldo) payé en décembre par le Trésor sur FF10.

Les montants « avec 13º haber » et le transfert du Trésor sont imprimés pour trois années seulement :

| Année | Prestations avec 13º | Transfert 13º du Trésor | Source |
|---|---|---|---|
| 2017 | 2.672 | 203 | pgn2019, p. 47 |
| 2018 | 3.054 | 231 | pgn2020, p. 43-44 |
| 2019 | 3.382 | 242 | pgn2021, p. 47 |

Ces valeurs figurent dans le CSV sous `jubilaciones_con_13_tesoro` et `transfert_13_tesoro`. Avant 2017, ces montants ne sont pas imprimés.

**Périmètre de 2025 (Tabla 34, ifp-2025)** : il n'est pas documenté.
- La source est la DGPMF (MFMP), et non la DGJP.
- La couverture du déficit est ventilée en FF10 (1.745) et FF30 (1.270).
- La présence du 13º haber, des devoluciones de aportes (113.043 millions de PYG en 2025, p. 68) et des transferts pour cargos vacantes n'est pas précisée.
- Contrôle indicatif, sans valeur retenue : USD 379 M (Tabla 33) × 7.545 PYG/USD (change moyen 2025, ifp-2026 p. 32) ≈ 2.860 mm de PYG, alors que la Tabla 34 donne un déficit de 3.015. L'écart est d'environ 5 %. Le périmètre de la Tabla 34 est donc probablement plus large que celui de la Tabla 33, ou bien son change est différent. **2025 n'est pas raccordable à 2010-2019 sans réserve.**

**Rupture de recettes en 2022** : selon ifp-2024 p. 19 et note 1, des « transferencias por cargos vacantes a la caja fiscal » existent depuis le PGN 2022. Selon ifp-2025 p. 67, ces « ingresos extraordinarios » expliquent l'excédent civil de 2022-2023. Les aportes postérieurs à 2022 comprendraient donc des transferts publics qui ne sont pas des cotisations.

## 3. Révisions entre éditions

Les aportes, les jubilaciones et les % du PIB de 2010 à 2018 sont identiques dans les trois éditions. Seule la colonne du solde est révisée, d'une unité, par arrondi :

| Année | pgn2019 | pgn2020 | pgn2021 (retenu) |
|---|---|---|---|
| 2010 saldo | -83 | -83 | **-84** |
| 2011 saldo | 8 | 8 | **9** |
| 2017 saldo | -541 | -542 | **-542** |

Le texte d'ifp-pgn2019 p. 47 donne lui-même un déficit 2017 de 542 et contredit son propre Cuadro (-541).

Les Tablas 33 d'ifp-2025 et d'ifp-2026 sont identiques pour 2021-2025. Seuls les cumuls 2021-2025 diffèrent, par arrondi.

## 4. Contrôles

- Aportes − jubilaciones = saldo : vérifié pour 2010-2019 et 2025. Les écarts sont de 1 au plus (2012, 2014, 2018), ce qui reste dans l'arrondi.
- Prestations avec 13º = transferencias + 13º : vérifié pour 2017 et 2018 ; écart de 1 pour 2019 (3.141 + 242 contre 3.382), dans l'arrondi.
- Tabla 33, 2025 : la somme des sous-secteurs civils vaut -170 ; civil + non civil = -380, contre un total imprimé de -379, ce qui reste dans l'arrondi.
- Toutes les valeurs du CSV ont été retrouvées par script sur leur page PDF : 0 absente.

## 5. Années manquantes en PYG

**2020-2024 : aucun flux d'aportes ou de jubilaciones en PYG** dans les IFP pgn2022, 2023, 2024, 2025 et 2026. On ne dispose que :
- du solde en USD et en % du PIB 2021-2025 (Tabla 33) ;
- du déficit 2020 en USD : USD 150 M, imprimé dans le texte d'ifp-pgn2022 p. 56, non mis dans le CSV.

Le Gráfico 64 d'ifp-2025 (p. 68) et le Gráfico 85 d'ifp-2026 (p. 95) donnent le solde en % du PIB de 2011 à 2025. Leurs étiquettes sont dans l'image et ne figurent pas dans la couche texte. Lues à l'œil, elles valent 2020 = -0,4. Leur axe saute 2013 : les étiquettes vont 2011, 2012, 2014, 2015…, avec 14 barres pour 15 ans. Ces valeurs ne sont pas reprises dans le CSV.

## 6. Comparaison avec la ligne MEFP 2001 (non comparable)

`mefp2001-ac-2003-2025-anual.xlsx`, feuille « Serie », ligne « Contribuciones sociales » de l'Administration centrale :

| Année | MEFP 2001 | Aportes Caja Fiscal |
|---|---|---|
| 2017 | 2.409 | 1.927 |
| 2019 | 2.126 | 2.355 |
| 2025 | 3.377 | 3.320 |

Les deux séries **ne coïncident pas** : l'écart change de signe selon les années. Elles ne doivent pas être mélangées.

## 7. Sondage

Cinq valeurs ont été tirées au hasard (seed 7) puis relues dans le texte d'ifp-pgn2021, p. 46 :

- jubilaciones 2019 = 3.141 ;
- aportes 2019 = 2.355 ;
- saldo 2010 = -84 ;
- saldo_pib 2015 = -0,04 % ;
- aportes 2013 = 1.906.

Les cinq sont conformes.

## 8. Mise à jour (24e session, 2026-12-19 à l'horloge du poste) : page MEF « Situación de la Caja Fiscal »

Les § 5 (« 2020-2024 : aucun flux en PYG ») et la figure 2010-2019 sont **dépassés**. La page
<https://www.mef.gov.py/es/situacion-caja-fiscal> (copie : `corpus/mef/mef-situacion-caja-fiscal-2026-12.html`, registre
des sources 686995d) publie « Cifras Anuales por Sectores Contributivos – En millones de guaraníes » : Evolución del
Ingreso, del Gasto, Superávit/Déficit, 6 sectores + total, **2003-2025**. Aucune date ni note de périmètre.

- Contrôle (test `test_caja_fiscal_flux`) : gastos 2010-2019 = jubilaciones du cuadro 1.8.1 (hors 13e haber) à
  l'arrondi ; ingresos 2013-2019 = aportes ; ingresos 2010-2012 **révisés** à la hausse (2010 : 1 141 contre 1 072) ;
  solde publié = ingreso − gasto (±1) pour les 23 années.
- 2025 : ingreso 3 314 ≈ IFP 2025 tabla 34 (3 320) ; gasto 5 874 contre 6 335 (tabla 34 : périmètre non dit ; l'écart,
  ≈ 1/13, est compatible avec le 13e haber, NV).
- Recettes 2022-2023 gonflées par les transferts « cargos vacantes » (IFP 2024 p. 19 n. 1 ; IFP 2025 pdf p. 67 :
  « superávits transitorios explicados por ingresos extraordinarios… La finalización de estos ingresos… déficits
  observados en 2024 y 2025 ») ; la chute de 2024 en découle.
- DÉCIDÉ (mode handoff) : la figure `fig-caja-fiscal-flux` passe sur la page MEF (2003-2025, un seul millésime) ;
  valeurs IFP 2021 gardées dans le CSV sous `cajafiscal.ifp2021_*` comme contrôle. Paragraphes de l'index Retraites
  et § `sec-cf-rendement` de `_caja_fiscal` (déficits par secteur 2003 → 2025) en + es.
- Restes : périmètre (13e haber, transferts) à confirmer par la DGJP ; étude actuarielle au 31-12-2023 (sept. 2024,
  `corpus/mef/caja-fiscal-estudio-actuarial-2023.pdf`) lue par mots-clés seulement ; projections 2024 en PYG de
  l'Informe actuarial 2026-01-30 (tableaux 26, 31, 32, population fermée) non reprises (projections, pas des flux observés).

## 9. 25e session (2026-12-19, horloge) : 13e haber et étude actuarielle 2023

- **13e haber.** Ley 2527/2004 art. 1 (fiche BACN lue ; copie `corpus/bacn/ley-2527-2004-bacn.html`, sources 8e47c6b) :
  nouvel art. 2 de la Ley 2345 — douze mensualités, aguinaldo « expresamente prohibido » sauf lisiados et veteranos de
  la Guerra del Chaco. Étude actuarielle 2023 § 5.4.1 p. 143 : payé « de manera habitual mediante la Ley de
  Presupuesto », sans source de financement ; hypothèse e) p. 94 : 12 beneficios, sans aguinaldo. IFP-PGN 2021,
  observation du cuadro 1.8.1 : « La Caja Fiscal publica sin este concepto ». → Le guide dit que les séries annuelles
  l'excluent (vérifié 2010-2019 ; 2020-2025 : même publication, ratio 2025 6 335 / 5 874 = 1,078 proche de 13/12, NV
  formellement → TODO résiduel DGJP).
- **Étude actuarielle 2023** (172 p., relue par le résumé, la table des matières, § 4.3, § 5.4) : aucune série de flux
  observés (seulement projections 2024-2060, population ouverte) ; repris dans `sec-cf-rendement` (en + es) : réserves
  mathématiques 16 713 M USD, actifs 741, aportes futurs 2 658, déficit actuariel 13 313 (18 663 avec forces) ; 92 %
  des ressources à l'Adm. Pública ; extinction du fonds civil 2028 ; scénario de réforme −60,17 % (5 302), +2 ans.
  Non repris : tableaux par régime (Tablas 10-17), projections (Tablas 18-24), démographie 2019-2023 (Gráficos 5-104).
