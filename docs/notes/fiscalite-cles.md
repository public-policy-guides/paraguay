# Clés de références : table d'unification (volume fiscalité)

Convention retenue : `<type><numéro>_<année>` en minuscules (`ley6380_2019`, `decreto3184_2019`,
`rg69_2020`) ; sources non législatives : `<émetteur>_<objet>_<année>` avec tirets bas. Les squelettes
et dispositifs ne citent aucune clé (ils portent titre, article, `jo`, `url`) : la forme de l'IVA
(`ley6380_2019`) l'emporte, comme dans les deux notes. Fichier : `references.json` (racine) ; copies
identiques dans `site/en/references.json` et `site/es/references.json` (celles que lit le `bibliography:`
du manifeste, `../references.json` depuis chaque volume).

| Ancienne clé (note) | Clé retenue |
|---|---|
| `py-ley-6380-2019` (IRP) ; `ley6380_2019` (IVA) | `ley6380_2019` |
| `py-decreto-2787-2019` | `decreto2787_2019` |
| `py-decreto-3184-2019` | `decreto3184_2019` |
| `py-set-rg-69-2020` | `rg69_2020` |
| `py-ley-4673-2012` | `ley4673_2012` |
| `py-ley-2421-2004` ; `ley2421_2004` (IVA) | `ley2421_2004` |
| `py-ley-6535-2020` | **exclue** (Código Penal, hors sujet) |
| `una-recaudacion-irp-2018` | `una_recaudacion_irp_2018` |
| `decreto3107_2019`, `decreto8175_2022`, `ley7067_2023`, `ley125_1991` (IVA) | inchangées |
| `mef-ifp-2024`, `mef-ifp-2025` | `mef_ifp_2024`, `mef_ifp_2025` |
| `mef-comparacion-ley125-ley2421-2025` | `mef_comparacion_ley125_ley2421` |

Ajoutées (citées par les dispositifs, absentes des listes candidates) : `decreto3667_2020`,
`decreto5584_2021`, `decreto6738_2022`, `decreto9371_2012`, `decreto6560_2016`.

Gaceta Oficial établie par les dispositifs (champs `container-title`, `issue`, `note`) : Ley 6380 n° 186
(25-09-2019) ; Decreto 2787 n° 214 (04-11-2019) ; Decreto 3184 n° 253 (30-12-2019) ; Decreto 8175
n° 217 (08-11-2022). Les notes disaient la Gaceta de la Ley 6380 « non identifiée » : le dispositif la
donne (n° 186), à confirmer sur la Gaceta elle-même.
