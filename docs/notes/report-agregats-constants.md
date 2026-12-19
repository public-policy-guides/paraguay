# Report : agrégats en monnaie constante (règle « nature → enrichissement » du socle)

Origine : session socle, 19/12/2026. Règle (socle `099056e`, convention §11 de
`docs/conventions/controles-editoriaux-sources.md`) : **un agrégat budgétaire ne se met jamais en
monnaie constante** ; son poids se lit en part du PIB, de la dépense ou des recettes de l'État. Les
montants individuels (seuil, salaire minimum, prestation, montant moyen par bénéficiaire) gardent
leur vue en monnaie constante.

Non fait par la session socle : `src/reperes_paraguay/figures_poids.py` porte des modifications non
commitées d'une autre session. À faire ici :

1. `figures_poids.py` : retirer les colonnes dérivées `aux_prix(…, 2025)` des figures
   `iva-recaudacion-ifp` (`ifp.iva@2025`, l. ~412-414), `iva-recaudacion-ac` (`ifp_ac.iva@2025`,
   l. ~429-431), `irp-recaudacion-ifp` (`ifp.irp@2025`, l. ~446-448) ; titres « current and 2025
   prices » à corriger. Les parts (`*_part`) restent, ajouter si possible la part du PIB.
2. `figures_poids.py` l. ~730-750 : figure `caja-fiscal-secteurs-prix-2025` (résultat financier de
   la Caja Fiscal aux prix de 2025) : agrégat → retirer, ou remplacer par le résultat en part du PIB
   ou des dépenses de la Caja.
3. Prose : `site/es/fiscalite/_iva.qmd` l. ~502 et ~517, `site/es/fiscalite/_irp.qmd` l. ~449
   (« A precios de 2025… ») et leurs pendants `site/en/` ; `site/*/retraites/_caja_fiscal.qmd`
   (« × 2,97 entre 2003 y 2025… ») : reformuler en parts.
4. Plans (TODO « monnaie constante » sur des agrégats) : `docs/notes/cotisations_sociales-ips*-plan.yml`
   (recettes IPS), `fiscalite-irp*-plan.yml`, `fiscalite-iva*-plan.yml`,
   `retraites-caja_fiscal*-plan.yml`, `retraites-ips*-plan.yml` (dépenses) : remplacer par « part du
   PIB / des recettes ». Garder la monnaie constante pour `marche_travail-salaire_minimum*` et le seuil
   de l'IRP (montants individuels).

Puis `ppg-generate`, rendu, golden des pages touchées.
