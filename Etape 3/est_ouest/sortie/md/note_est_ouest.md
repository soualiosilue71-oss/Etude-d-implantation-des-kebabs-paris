# Note : fracture est-ouest et centre-périphérie (H4)

Règles fixées avant le calcul : `fiche_regles_est_ouest.md` (21/11/2026), appliquées sans changement. Base : 776 kebabs (774 dans un carreau habité), pas de pire cas.
Script : `../Script R/script_est_ouest.R` (R de base).

## Les groupes

| Découpage | Groupe | Carreaux | Kebabs | Kebabs par km² | Carreaux avec kebab | Kebabs pour 10 000 hab. |
|---|---|---|---|---|---|---|
| Est-ouest | ouest | 1 192 | 346 | 7,3 | 18 % | 3,4 |
| | **est** | 978 | 428 | **10,9** | 26 % | 4,2 |
| Centre-périphérie | moins de 2 km | 288 | 144 | **12,5** | 27 % | 6,8 |
| | 2 à 4 km | 878 | 427 | 12,2 | 29 % | 4,6 |
| | plus de 4 km | 1 004 | 203 | **5,1** | 14 % | 2,2 |

Centre et méridien : point zéro des routes de France (Notre-Dame). Figure : `../visualisation/figure_est_ouest.png`.

## Les tests

| Test | Résultat | p corrigé (Holm) |
|---|---|---|
| Spearman position est-ouest / densité de kebabs | +0,10 | < 0,001 |
| Spearman distance au centre / densité de kebabs | −0,19 | < 0,001 |
| Mann-Whitney est contre ouest | significatif | < 0,001 |
| Kruskal-Wallis 3 anneaux | significatif | < 0,001 |

**Sans l'effet de la densité de population** (Spearman partielle) : est-ouest +0,08 (p < 0,001) ; distance au centre −0,18 (p < 0,001).

**Dans le modèle de l'étape 4** (5 variables : densité de population, âge, pauvreté, logement social, distance à la grande gare), l'ajout des deux mesures améliore significativement le modèle (rapport de vraisemblance, p < 0,001), mais :
- **est-ouest** : rapport de chances 1,09 par écart-type (IC 95 % : 0,93 – 1,27 ; p = 0,28) → **plus significatif** ;
- **distance au centre** : rapport de chances 0,67 par écart-type (IC 95 % : 0,56 – 0,80 ; p < 0,001) → **reste significatif**.

## Ce qu'on peut en dire
- **Il y a bien une fracture est-ouest** : l'est compte environ 1,5 fois plus de kebabs par km² que l'ouest (10,9 contre 7,3), et la différence est significative.
- **Mais elle s'explique par le profil des quartiers** : une fois la densité, l'âge, la pauvreté, le logement social et les gares pris en compte, la position est-ouest n'apporte plus rien. L'est a plus de kebabs parce qu'il est plus dense, plus jeune, plus populaire et proche des gares du Nord et de l'Est, pas « parce qu'il est à l'est ».
- **La fracture centre-périphérie est plus forte et résiste au profil** : au-delà de 4 km de Notre-Dame, la densité de kebabs est 2,5 fois plus faible (5,1 contre 12,2 à 12,5), et cet effet reste net dans le modèle. Le centre attire les kebabs au-delà de ce qu'expliquent ses habitants : ce sont des quartiers de passage (commerces, bureaux, tourisme, étudiants) que nos variables ne mesurent pas.
- H4 est donc **confirmée pour le centre-périphérie** et **confirmée mais expliquée par le profil des habitants pour l'est-ouest**.

## Limites
- Méridien et anneaux (2 et 4 km) arbitraires, fixés avant le calcul.
- Carreaux voisins semblables : tests un peu optimistes.
- L'effet « centre » mesure ce que nos variables ne voient pas (passage, commerces) : c'est une interprétation, pas une preuve.
- Lien n'est pas cause.
