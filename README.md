# Guide des politiques publiques — Paraguay

Recueil multi-volumes (en, es) sur les politiques sociales et fiscales : Paraguay,
rangé selon la séquence des comptes nationaux (gabarit `sequence-comptes`).

Site : <https://public-policy-guides.github.io/paraguay/> · sources : <https://github.com/public-policy-guides/paraguay>.

Volumes : `cadre`, `marche_travail`, `fiscalite`, `cotisations_sociales`, `retraites`, `prestations_sociales`.

## License

- **Code** (scripts, generators): [GNU AGPL v3 or later](LICENSE). If you run a modified version as a service, you must offer its source code to its users.
- **Content** (texts, tables, series compiled for the guide): [Creative Commons Attribution-ShareAlike 4.0](LICENSE-content.txt) (CC BY-SA 4.0).
- Official texts quoted or reproduced remain subject to their own terms.

Licence : code sous AGPL v3 ou ultérieure, contenu sous CC BY-SA 4.0 (comme les autres guides ; décision de l'utilisateur du 2026-12-26).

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
