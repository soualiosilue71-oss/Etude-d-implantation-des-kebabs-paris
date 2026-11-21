# Fiche des règles : kebabs et gares (étape 3)

Règles fixées le 15/11/2026, **avant tout calcul**. On ne les modifie pas après avoir vu les résultats.

## Question
La densité de kebabs est-elle plus forte près des gares ?

## Données
- Carreaux : les 2 170 carreaux de 200 m de la jointure (`jointure insee/donnee/jointure_kebabs_insee.csv`), 776 kebabs.
- Gares : `Etape 1/donnee/donnee/gare/donnee traiter/gares_paris_propre.csv` (27 gares SNCF de Paris intra-muros, dont 7 « grandes gares »).

## Deux nouvelles variables
- `dist_grande_gare` : distance (m) entre le centre du carreau et la grande gare la plus proche (grande_gare = 1).
- `dist_gare` : distance (m) entre le centre du carreau et la gare la plus proche, toutes les 27 gares.
- Distance à vol d'oiseau, calculée en projection Lambert européenne (EPSG:3035).

## Tests
- Corrélation de Spearman entre la densité de kebabs et chacune des 2 distances.
- Correction de Holm sur une famille de **6 tests** : les 4 variables déjà étudiées (densité de population, âge médian, taux de pauvreté, taux de logement social) + les 2 distances. Seuil 5 %.
- Corrélations partielles (même calcul en retirant l'effet de la densité de population) pour les 5 variables autres que la densité, avec Holm sur ces 5 tests.
- Attendu si l'idée est vraie : corrélation **négative** (plus on est loin d'une gare, moins il y a de kebabs).

## Lecture par tranches (distance à la grande gare la plus proche)
- moins de 300 m ; 300 à 800 m ; plus de 800 m.
- Pour chaque tranche : nombre de carreaux, de kebabs, densité moyenne de kebabs (kebabs/km²).

## Limites connues avant le calcul
- Seules les gares SNCF/RER sont prises en compte (pas le métro).
- Le centre d'un carreau peut être jusqu'à 141 m d'un kebab situé dans ce carreau.
- Les grandes gares sont assez centrales : la distance à une gare se confond en partie avec la distance au centre et avec la densité de population (d'où la corrélation partielle).
