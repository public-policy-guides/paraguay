# Guide des politiques publiques — Paraguay

Recueil multi-volumes (en, es) sur les politiques sociales et fiscales : Paraguay,
rangé selon la séquence des comptes nationaux (gabarit `sequence-comptes`).

Site : <https://public-policy-guides.github.io/paraguay/> · sources : <https://github.com/public-policy-guides/paraguay>.

Volumes : `cadre`, `marche_travail`, `fiscalite`, `cotisations_sociales`, `retraites`, `prestations_sociales`.

## Rendu

```bash
uv sync --extra site
uv run socle-structurer --manifeste structure-en.yml --racine site
uv run socle-assembler --manifeste structure-en.yml --racine site
uv run socle-structurer --manifeste structure-es.yml --racine site
uv run socle-assembler --manifeste structure-es.yml --racine site
```

Le site assemblé est dans `local_site/`.

## Organisation

- `structure-<langue>.yml` : manifeste d'une édition (parties, volumes, chapitres).
- `site/<langue>/<volume>/` : un livre Quarto par volume.
- `glossaire.yml` : glossaire du recueil (annexes et infobulles des volumes).
- `docs/notes/backlog.md` : suivi des actions.
