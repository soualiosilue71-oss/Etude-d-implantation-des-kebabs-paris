# Fiche des règles : notes des kebabs et distance aux gares (H5)

Règles fixées le 21/11/2026, **avant tout calcul et avant d'avoir regardé les notes**, validées par SILUE Soualio (a : cercles 300 / 800 m en analyse principale, zones à pied en vérification ; b : kebabs notés et localisés précisément ; c : tous les avis en principal, au moins 5 avis en vérification ; d : les 7 grandes gares).

## Question (hypothèse H5)
La rumeur dit : « plus c'est près de la gare, moins le kebab est bon ». Les kebabs proches d'une grande gare ont-ils une note plus basse sur kebab-frites.com ?

## Données
- Kebabs : base fusionnée (`Etape 1/donnee/donnee fusionner/kebabs_fusion.csv`), en gardant ceux qui ont une **note kebab-frites** (`note_kf` renseignée) **et une position précise** (`precis = 1`).
- Gares : les **7 grandes gares** (`grande_gare = 1`) de `gares_paris_propre.csv`.
- Distance : à vol d'oiseau entre la position du kebab et la grande gare la plus proche, en projection Lambert européenne (EPSG:3035).

## Analyse principale
- Tranches (déjà fixées pour la rumeur) : **moins de 300 m**, **300 à 800 m**, **plus de 800 m**.
- Pour chaque tranche : nombre de kebabs, note moyenne, note médiane, nombre médian d'avis.
- **Test 1 : corrélation de Spearman** entre la distance et la note. Si la rumeur est vraie, elle est **positive** (plus on s'éloigne, meilleure est la note).
- **Test 2 : test de Kruskal-Wallis** : les notes diffèrent-elles entre les 3 tranches ?
- Tests bilatéraux, **correction de Holm sur ces 2 tests**, seuil de **5 %**.
- Conclusion : la rumeur est confortée seulement si la corrélation est positive **et** significative après correction.

## Vérifications (présentées à part, sans changer la conclusion principale)
1. Les mêmes calculs avec les **zones à pied** (isochrones IGN de 4 et 10 minutes, `Etape 3/gares/isochrones`) : moins de 4 min, 4 à 10 min, plus de 10 min (Kruskal-Wallis).
2. Les mêmes calculs en ne gardant que les kebabs ayant **au moins 5 avis**.

## Limites connues avant le calcul
- Le groupe « moins de 300 m » risque d'être petit : résultats fragiles.
- Notes kebab-frites : peu d'avis par kebab (médiane de 3), déclaratifs, non vérifiés ; une note sur 1 ou 2 avis est très instable.
- Les kebabs présents seulement dans OpenStreetMap n'ont pas de note : la base notée n'est pas représentative de tous les kebabs.
- Une note reflète aussi le prix, l'accueil, le public… pas seulement la qualité.
- Lien n'est pas cause.
