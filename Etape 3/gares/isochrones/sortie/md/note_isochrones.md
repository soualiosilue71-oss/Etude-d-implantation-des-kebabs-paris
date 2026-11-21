# Note : isochrones à pied autour des grandes gares (étape 3)

Règles fixées avant le calcul : `fiche_regles_isochrones.md` (21/11/2026), appliquées sans changement.
Scripts (R de base) : `../Script R/script_collecte_isochrones.R` (téléchargement), `../Script R/script_isochrones.R` (comptages, graphique, carte).

## Ce qui a été fait
- 14 isochrones téléchargées le 21/11/2026 auprès du service de la Géoplateforme de l'IGN : 7 grandes gares × 2 temps (4 et 10 minutes), à pied, en partant du point SNCF de chaque gare. Réponses brutes et adresses des requêtes dans `../../donnee/donnee brute` (`source.txt`).
- Chaque zone est un polygone simple ; les sommets des zones de 10 minutes sont tous dans Paris.
- Les 776 kebabs sont rangés selon la zone où tombe leur point. Les zones de plusieurs gares sont réunies : un kebab proche de deux gares compte une fois.
- Même calcul avec des cercles à vol d'oiseau de 300 m et 800 m autour des mêmes gares, depuis la position de chaque kebab, pour comparer.

## Vitesse de marche du service
Le service ne donne pas sa vitesse. En 10 minutes, le point le plus éloigné atteint est à 630 à 705 m à vol d'oiseau de la gare, soit au plus 4,2 km/h « à vol d'oiseau » : le trajet réel suit les rues, plus long. Les zones de 10 minutes sont donc **plus petites** que les cercles de 800 m.

## Résultats : zones réunies

| Méthode | Zone | Kebabs | Surface (km²) | Kebabs par km² |
|---|---|---|---|---|
| Isochrones (à pied, rues) | moins de 4 min | 33 | 0,87 | **37,9** |
| | 4 à 10 min | 58 | 4,53 | 12,8 |
| | plus de 10 min (reste de Paris) | 685 | 100,0 | 6,9 |
| Cercles (vol d'oiseau) | moins de 300 m | 45 | 1,94 | 23,2 |
| | 300 à 800 m | 108 | 9,29 | 11,6 |
| | plus de 800 m (reste de Paris) | 623 | 94,2 | 6,6 |

Figure : `../visualisation/figure_isochrones.png`. Carte : `../visualisation/carte_isochrones.html` (capture : `carte_isochrones.png`).

## Résultats : par gare (à moins de 10 minutes à pied)

| Gare | Kebabs à < 4 min | Kebabs à < 10 min | Kebabs par km² (< 10 min) |
|---|---|---|---|
| Gare de l'Est | 6 | 34 | 40,0 |
| Gare du Nord | 11 | 26 | 30,4 |
| Saint-Lazare | 7 | 19 | 19,3 |
| Gare de Lyon | 4 | 12 | 14,7 |
| Montparnasse | 2 | 10 | 11,2 |
| Austerlitz | 2 | 9 | 9,7 |
| Bercy | 1 | 3 | 5,0 |

(Les zones de 10 minutes de la gare du Nord et de la gare de l'Est se recouvrent en partie : un même kebab peut compter pour les deux dans ce tableau, pas dans le tableau des zones réunies.)

## Ce qu'on peut en dire
- **Le résultat de l'étape 3 se confirme, et il est même plus net à pied** : à moins de 4 minutes de marche d'une grande gare, on compte 37,9 kebabs par km², soit environ **5,5 fois plus** que dans le reste de Paris (6,9). Avec les cercles, l'écart n'était que d'environ 3,5 fois (23,2 contre 6,6).
- Les isochrones suivent les rues réellement praticables : elles excluent les voies ferrées, la Seine ou les emprises des gares, où il n'y a pas de kebab. C'est pourquoi la densité « tout près » est plus forte qu'avec un cercle.
- **L'effet n'est pas le même pour toutes les gares** : il est très fort autour des gares du Nord et de l'Est (et de Saint-Lazare), faible autour d'Austerlitz et de Bercy. Il dépend donc du quartier de la gare (nord-est populaire et commerçant contre bords de Seine et quartiers de bureaux), pas seulement de la présence d'une grande gare.

## Limites
- Départ depuis un seul point par gare, alors que les grandes gares ont plusieurs sorties : les zones réelles sont un peu plus grandes.
- Vitesse et réseau piéton du service IGN, non vérifiés sur le terrain ; deux versions du réseau ont répondu (18/11 et 20/11/2026), sans effet visible.
- Petits effectifs autour de certaines gares (1 à 4 kebabs à moins de 4 minutes) : chiffres par gare fragiles.
- Comme à l'étape 3 : lien n'est pas cause ; métro non pris en compte ; 776 kebabs (pas de pire cas).
