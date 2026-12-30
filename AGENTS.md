# Consignes pour les agents — repères socio-fiscaux : Paraguay

Renvois et particularités du pays seulement. Les règles communes (suivi des tâches, backlog, questions à l'auteur
versées à `roadmap/decisions.yml`, délégation, mémoire, données, autonomie) sont dans `~/.pi/agent/AGENTS.md` et les
conventions de core (`../core/docs/conventions/`).

- **Démarrer une session** : `uv run --project ../core ppg-session start .` (réglages : `[session]` de `socle.toml`).
- **Backlog du dépôt** : `docs/notes/backlog.md`, à tenir à chaque point d'arrêt ; relais : `.claude/reprise.md`.
- **Présentation, installation, usage** : `README.md`.
- **Sources et corpus** : dépôt de sources `~/data/policy-guides-sources/paraguay` (registre, corpus, index Gaceta) et
  Gaceta Oficial `~/data/policy-guides-sources/paraguay/corpus/official-gazettes` ; écritures par branche et PR. Les statuts des
  sources sont tenus là, pas ici.
- **Structure** : le manifeste `structure-<langue>.yml` fait foi ; `ppg-structure` en tire les `_quarto.yml` et l'accueil
  (commandes dans `README.md`). Ne pas éditer les `_quarto.yml` à la main.
- **Agents** : génériques de core + propres au dépôt (`.pi/agents/herites/`), câblés par `socle.toml`
  (`ppg-agents --configure .`) ; ne jamais éditer les fichiers générés (`.pi/agents/*.md` hors `herites/`,
  `.claude/agents/`, `opencode.json`, `.pi/settings.json`). Convention : `../core/docs/conventions/core-et-surcharges.md`.
- **Modèle** : `~/projets/openfisca-paraguay` (corrections par le modeliste, en worktree depuis `origin/main`).

## Invariants du dépôt

- Toujours `uv run` pour Python.
- Aucune affirmation sans source vérifiée (page ou PDF ouvert ; loi à la Gaceta Oficial ou à la BACN, pas le modèle).
- Titres et vocabulaire espagnols : propositions à relire par un locuteur du pays ; rien sans texte officiel en espagnol.
- Seconde langue (consigne du rédacteur) : `../core/docs/conventions/traduction.md` (Q280 a). Modification courante =
  co-rédaction en + es dans le même commit, sans realign ; traduction machine puis relecture réservée à une première
  traduction de volume ou à un rattrapage. À chaque PR, le contrôle traduction de `ppg-verify-all` (blocking = "new") ;
  `ppg-translate parity --meaning DIR` sur les chapitres touchés quand le changement porte des chiffres ou des dates.
- Politique IA : `../core/docs/conventions/politique-ia.md` (Q308 a). Trailer `Assisted-by: <modèle>` sur tout commit
  produit avec un agent, sous-agents compris ; phrase type sur la page « About » (`site/<langue>/about.qmd`) ; case
  « relu » = `verification.yml`.
