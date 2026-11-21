# Fiche des règles : fracture est-ouest et centre-périphérie (H4)

Règles fixées le 21/11/2026, **avant tout calcul** (feu vert de SILUE Soualio : « go H4 »). Base : 776 kebabs uniquement, pas de pire cas.

## Question (hypothèse H4)
L'est et le centre de Paris comptent-ils plus de kebabs que l'ouest et la périphérie, **de façon mesurable et pas seulement à l'œil** ? Et cette fracture subsiste-t-elle une fois pris en compte le profil des habitants et les gares ?

## Données
- Les 2 170 carreaux de 200 m (`Etape 4/modele/donnee/donnees_modele.csv` pour les variables, `Etape 3/gares/donnee/jointure_avec_gares.csv` pour la position et le nombre de kebabs).
- Densité de kebabs = kebabs du carreau / 0,04 km².
- **Centre de Paris** : le point zéro des routes de France, parvis de Notre-Dame (48,853406 N ; 2,348800 E).

## Deux nouvelles mesures par carreau
- **Position est-ouest** : distance (km) du centre du carreau au méridien du point zéro, positive à l'est, négative à l'ouest, calculée à partir de l'écart de longitude (1° de longitude = 111,32 km × cos(48,85°)). **Est** = à l'est de ce méridien, **ouest** = à l'ouest.
- **Distance au centre** : distance (km) du centre du carreau au point zéro, en projection Lambert européenne (EPSG:3035). Trois anneaux : **moins de 2 km**, **2 à 4 km**, **plus de 4 km**.

## Tests principaux (correction de Holm sur ces 4 tests, seuil 5 %)
1. Spearman : position est-ouest / densité de kebabs (attendu si H4 : positif).
2. Spearman : distance au centre / densité de kebabs (attendu si H4 : négatif).
3. Mann-Whitney : densité de kebabs à l'est contre à l'ouest.
4. Kruskal-Wallis : densité de kebabs entre les 3 anneaux.
Pour chaque groupe : nombre de carreaux, de kebabs, kebabs par km².

## La fracture résiste-t-elle au profil des habitants ?
- Corrélations partielles de Spearman (position est-ouest, distance au centre) sans l'effet de la densité de population, comme à l'étape 3.
- Régression logistique de l'étape 4 (présence d'au moins un kebab, 5 variables : densité de population, âge médian, pauvreté, logement social, distance à la grande gare), à laquelle on ajoute la position est-ouest et la distance au centre (centrées-réduites). Test du rapport de vraisemblance entre le modèle à 5 variables et le modèle à 7 variables, et rapport de chances de chaque nouvelle variable. Si elles restent significatives, il existe un effet « est » ou « centre » au-delà du profil des habitants et des gares.

## Limites connues avant le calcul
- Le choix du méridien et des anneaux (2 et 4 km) est arbitraire, fixé avant le calcul.
- Les bois de Boulogne (ouest) et de Vincennes (est) ne sont pas des carreaux habités : ils ne pèsent pas.
- Carreaux voisins semblables : tests un peu trop optimistes.
- Lien n'est pas cause.
