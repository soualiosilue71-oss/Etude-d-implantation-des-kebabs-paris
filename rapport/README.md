# Rapport (Quarto)

Rapport de la SAE « Étude statistique de l'implantation des kebabs à Paris » (**20 pages maximum**, annexes comprises).

## Rédiger et produire le PDF dans VS Code
1. Installer l'extension **Quarto** dans VS Code, et Quarto lui-même (https://quarto.org) avec une distribution LaTeX (TinyTeX : `quarto install tinytex`).
2. Ouvrir `rapport.qmd`, cliquer sur **Preview** (ou `quarto render rapport.qmd --to pdf` dans le terminal).
3. Les parties `[À COMPLÉTER ...]` se remplissent au fur et à mesure ; `[À VÉRIFIER ...]` signale un chiffre à contrôler.

## Règles
- Pas de code dans le texte du rapport : le code est dans le dépôt et listé en annexe.
- Chaque chiffre vient d'un script enregistré et figure dans `chiffres_du_rapport.md`.
- Les règles choisies après avoir vu les données sont dites comme telles.

## Page de garde
Copier ici `page_de_garde.tex`, `title.tex` et le logo de l'ancien rapport, puis retirer le `#` devant les trois lignes `include-before-body` / `template-partials` du `rapport.qmd`.
