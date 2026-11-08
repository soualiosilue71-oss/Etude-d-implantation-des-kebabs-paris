# Rapport (Quarto)

Rapport de la SAE « Étude statistique de l'implantation des kebabs à Paris » (**20 pages maximum**, annexes comprises).

## Rédiger et produire le PDF dans VS Code
1. Installer l'extension **Quarto** dans VS Code, et Quarto lui-même (https://quarto.org) avec une distribution LaTeX (TinyTeX : `quarto install tinytex`).
2. Ouvrir `SILUE_PAMPA_rapport_SAE303EMS01.qmd`, cliquer sur **Preview** (ou `quarto render SILUE_PAMPA_rapport_SAE303EMS01.qmd --to pdf --output-dir _rendu` dans le terminal). Le PDF et les fichiers temporaires ne sont pas versionnés.
3. Les parties `[À COMPLÉTER ...]` se remplissent au fur et à mesure ; `[À VÉRIFIER ...]` signale un chiffre à contrôler.

## Règles
- Pas de code dans le texte du rapport : le code est dans le dépôt et listé en annexe.
- Chaque chiffre vient d'un script enregistré et figure dans `chiffres_du_rapport.md`.
- Les règles choisies après avoir vu les données sont dites comme telles.

## Page de garde
`page_de_garde.tex` et `title.tex` viennent de l'ancien rapport. Les logos (`images/logo_iut.png`, `images/logo_but_sd.png`) et le diagramme de Gantt (`images/diagramme_gantt.png`) sont dans `images/`. La bibliographie est dans `references.bib`.
