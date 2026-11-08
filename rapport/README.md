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
`page_de_garde.tex` et `title.tex` viennent de l'ancien rapport. Il manque les deux logos : les placer dans `rapport/images/logo_iut.png` et `rapport/images/logo_but_sd.png` (sans eux, la page de garde affiche un texte à la place).
