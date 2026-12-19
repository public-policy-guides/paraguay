# Guide des politiques publiques — Paraguay

Recueil multi-volumes (en, es) sur les politiques sociales et fiscales : Paraguay,
rangé selon la séquence des comptes nationaux (gabarit `sequence-comptes`).

Site : <https://public-policy-guides.github.io/paraguay/> · sources : <https://github.com/public-policy-guides/paraguay>.

Volumes : `cadre`, `marche_travail`, `fiscalite`, `cotisations_sociales`, `retraites`, `prestations_sociales`.

## Rendu

```bash
uv sync --extra site
uv run ppg-structure --manifest structure-en.yml --root site
uv run ppg-assemble --manifest structure-en.yml --root site
uv run ppg-structure --manifest structure-es.yml --root site
uv run ppg-assemble --manifest structure-es.yml --root site
```

Le site assemblé est dans `local_site/`.

## Organisation

- `structure-<langue>.yml` : manifeste d'une édition (parties, volumes, chapitres).
- `site/<langue>/<volume>/` : un livre Quarto par volume.
- `glossaire.yml` : glossaire du recueil (annexes et infobulles des volumes).
- `docs/notes/backlog.md` : suivi des actions.
