# Consignes pour les agents — repères socio-fiscaux : Paraguay

Dépôt de rédaction du recueil « repères » (Paraguay) sur le socle `socle-socio-fiscal`.
Dépôts voisins : `../../socle-socio-fiscal`, `../../openfisca-paraguay`.

## Invariants

- **Toujours `uv run`** pour Python.
- **Aucune affirmation sans source vérifiée.** Un chiffre n'entre dans une page que si sa source
  est vérifiée (page ou PDF ouvert) ; les sources et leurs statuts sont tenus dans le dépôt de
  sources, pas ici.
- **Le manifeste est la structure** : `structure-<langue>.yml` ; `socle-structurer` en tire les
  `_quarto.yml` et l'accueil. Ne pas éditer les `_quarto.yml` à la main.
- **Titres et vocabulaire non français** : propositions à relire par un locuteur du pays ; ne
  rien inventer sans source (texte officiel dans la langue).
- **Agents du socle** : déclarés dans `socle.toml`, configurés par `socle-agents --configurer .` ;
  ne jamais éditer `.claude/agents/`, `opencode.json` ni `.pi/settings.json` à la main.
- **Backlog** : `docs/notes/backlog.md`, à tenir à chaque point d'arrêt.
- **Ne committe pas** sans relecture humaine, sauf consigne explicite.
