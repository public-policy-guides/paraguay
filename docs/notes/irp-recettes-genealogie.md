# Recettes de l'IRP : généalogie des séries (49e session, 26-12-2026)

Règle de l'auteur (roadmap, 26-12) : partir des données les plus en amont, et documenter le producteur, la diffusion et
les retraitements avant de choisir une série.

## Producteur et diffusions

| Niveau | Document | Concept | Années | État |
|---|---|---|---|---|
| 0, le plus en amont | DNIT, page « Estadísticas » : xlsx annuels « 5. Recaudación por Impuesto – Departamento – Distrito – Actividad Económica » (une ligne par année × mois × catégorie de contribuable × activité CIIU × type de contribuable × type de société × département × district × type d'impôt [INTERNOS/ADUANEROS] × impôt) | recaudación **bruta** (internes + douanes) | 2016-2025 | 2023 seul obtenu (Wayback 20261217034751) ; 2016-2022 et 2024-2025 sans capture, dnit.gov.py injoignable |
| 1 | DNIT, reportes de recaudación (mensuel, annuel) | brute, totaux et écarts par impôt | 2023-2025 lus | au corpus (`reporte-recaudacion-2023`, `reporte-anual-recaudacion-2024`, `reporte-extenso-recaudacion-2025-12`) |
| 1 | DNIT/SET, Balances anuales de gestión pública (BAGP), informes de gestión | efectiva + créditos fiscales, hors douanes ; et efectiva seule | 2012-2022 | série du guide (`sec-irp-rendement`), s'arrête en 2022 |
| 2, retraitement | MEF, Informe de Finanzas Públicas (IFP-PGN), Tabla 2 | exécution budgétaire (Mm PYG) | 2022-2025 | `tbl-irp-recaudacion-ifp`, `macro.csv` (ifp.irp) |

## Lecture du xlsx 2023 (copie en attente : `~/projets/attente-corpus-paraguay/dnit/recaudacion-por-impuesto-dpto-distrito-actividad-2023-wayback20261217034751.xlsx`, sha256 f4e31ad7…0debe, 31 177 073 octets, 571 190 lignes)

- Total 32 292 452 M PYG, dont INTERNOS 18 526 430 M (57,4 %) : c'est la part de 57 % « Impuestos Internos » que donne le
  reporte de recaudación 2023 pour la recaudación total bruta. Le fichier est donc la recaudación bruta. Ce recoupement
  porte sur la part seulement, le reporte lu ne donnant pas de total annuel en clair.
- IRP (INTERNOS) : 482 873 M en 2023, dont 482 802 M de personnes physiques et 72 M de personnes morales. Mars à lui seul :
  267 320 M (déclaration annuelle).
- Ce concept n'est pas celui de la série BAGP (efectiva + créditos, 434 302 M en 2022), ni celui de l'IFP (455 Mm en
  2023). De plus, la hausse 2022-2023 que donne le reporte DNIT (+24 986 M) ne se raccorde pas à 482 873 − 434 302. **Ne
  pas enchaîner** 2023 (xlsx) à la série BAGP 2016-2022.

## Conséquences

- L'IFP (niveau 2) reprend sans doute les chiffres de la DNIT ; ses 433 Mm de 2022 = BAGP 434 302 M. La règle : citer la
  DNIT quand elle publie le même chiffre.
- Pour une série IRP 2016-2025 homogène, il faut les xlsx du niveau 0 pour toutes les années (un seul concept, ventilé).
  À obtenir sur un autre réseau ou par le navigateur de l'utilisateur. Le xlsx 2022 permettrait de raccorder la
  recaudación bruta au concept BAGP.
- Le xlsx 2023 n'entre pas dans le guide avant son versement au corpus (écriture sous ~/data, accord requis) et le
  raccord à 2022.
