# Étape 2 : premiers constats descriptifs

*Produit par `script_constats.py` le 09/11/2026, à partir de la base fusionnée (776 kebabs, fusion pas encore contrôlée à la main) et des fichiers de l'étape 1, non modifiés. Chaque chiffre est donné pour la base actuelle (776) et pour le « pire cas » où les 90 fusions incertaines sont défaites (866). Ces constats décrivent **où** sont les kebabs ; ils ne disent pas **pourquoi** (étape 3).*

## 1. Vue d'ensemble par carreau de 200 m

Grille : les 2 170 carreaux habités de l'Insee touchant Paris. 774 kebabs sur 776 (et 864 sur 866) y tombent ; les 2 autres sont dans un carreau sans habitant.

| Kebabs dans le carreau | Carreaux (776) | Carreaux (866) |
|---|---|---|
| 0 | 1 699 (78,3 %) | 1 699 (78,3 %) |
| 1 | 295 (13,6 %) | 259 (11,9 %) |
| 2 | 116 (5,3 %) | 122 (5,6 %) |
| 3 ou plus | 60 (2,8 %) | 90 (4,1 %) |

- **Concentration** : les 10 % de carreaux les plus fournis (217 carreaux) regroupent **67,2 %** des kebabs (pire cas : 70,6 %).
- **Carreau(x) le(s) plus fourni(s)** : 8 kebabs dans `CRS3035RES200mN2890800E3760800` (commune(s) 75102,75110, surtout rue du faubourg saint denis) ; `CRS3035RES200mN2891200E3761000` (commune(s) 75110, surtout rue du faubourg saint denis). Maximum dans le pire cas : 11.

## 2. Rive droite / rive gauche

Rive gauche : 5e, 6e, 7e, 13e, 14e et 15e ; rive droite : les 14 autres arrondissements (les îles de la Cité et Saint-Louis comptent rive droite, car elles font partie des 1er et 4e).

| Rive | Kebabs (776) | Surface | Habitants | Kebabs par km² | Kebabs pour 10 000 hab. | Kebabs (866) | par km² (866) | pour 10 000 hab. (866) |
|---|---|---|---|---|---|---|---|---|
| droite | 573 | 75,3 km² | 1 358 986 | 7,6 | 4,22 | 632 | 8,4 | 4,65 |
| gauche | 203 | 30,0 km² | 620 872 | 6,8 | 3,27 | 234 | 7,8 | 3,77 |

La rive droite compte 73,8 % des kebabs rangés dans un arrondissement, pour 71,5 % de la surface et 68,6 % des habitants.

## 3. Arrondissements extrêmes

Chaque kebab est rangé dans l'arrondissement qui contient son point (contours de la Ville de Paris). Kebabs hors des contours : 0 (776) et 0 (866). Les surfaces et les habitants viennent du tableau des arrondissements (habitants Insee répartis au prorata, environ 6 % de moins que la population légale).

| Arr. | Kebabs | par km² | pour 10 000 hab. | Kebabs (866) | par km² (866) | pour 10 000 hab. (866) |
|---|---|---|---|---|---|---|
| 1er | 22 | 12,1 | 14,24 | 24 | 13,2 | 15,54 |
| 2e | 22 | 22,2 | 11,55 | 25 | 25,2 | 13,12 |
| 3e | 7 | 6,0 | 2,30 | 7 | 6,0 | 2,30 |
| 4e | 10 | 6,2 | 4,18 | 10 | 6,2 | 4,18 |
| 5e | 45 | 17,7 | 10,22 | 50 | 19,7 | 11,36 |
| 6e | 10 | 4,6 | 3,19 | 11 | 5,1 | 3,51 |
| 7e | 4 | 1,0 | 0,87 | 4 | 1,0 | 0,87 |
| 8e | 13 | 3,4 | 3,48 | 13 | 3,4 | 3,48 |
| 9e | 48 | 22,0 | 8,79 | 51 | 23,4 | 9,34 |
| 10e | 79 | 27,3 | 9,55 | 86 | 29,7 | 10,40 |
| 11e | 56 | 15,3 | 4,20 | 62 | 16,9 | 4,65 |
| 12e | 46 | 2,8 | 3,39 | 55 | 3,4 | 4,05 |
| 13e | 52 | 7,3 | 3,12 | 62 | 8,7 | 3,72 |
| 14e | 50 | 8,9 | 4,21 | 59 | 10,5 | 4,97 |
| 15e | 42 | 4,9 | 1,96 | 48 | 5,7 | 2,24 |
| 16e | 15 | 0,9 | 0,95 | 17 | 1,0 | 1,08 |
| 17e | 52 | 9,2 | 3,35 | 57 | 10,1 | 3,68 |
| 18e | 82 | 13,7 | 5,18 | 87 | 14,5 | 5,49 |
| 19e | 66 | 9,7 | 3,83 | 74 | 10,9 | 4,29 |
| 20e | 55 | 9,2 | 3,01 | 64 | 10,7 | 3,50 |

- **Nombre de kebabs** (776) : le plus : 18e, 10e, 19e ; le moins : 7e, 3e, 6e.
- **Nombre de kebabs** (866) : le plus : 18e, 10e, 19e ; le moins : 7e, 3e, 4e.
- **Kebabs par km²** (776) : le plus : 10e, 2e, 9e ; le moins : 16e, 7e, 12e.
- **Kebabs par km²** (866) : le plus : 10e, 2e, 9e ; le moins : 7e, 16e, 8e.
- **Kebabs pour 10 000 habitants** (776) : le plus : 1er, 2e, 5e ; le moins : 7e, 16e, 15e.
- **Kebabs pour 10 000 habitants** (866) : le plus : 1er, 2e, 5e ; le moins : 7e, 16e, 15e.

## 4. Axes de concentration

Voies qui comptent le plus de kebabs, d'après leur adresse (numéro retiré, abréviations harmonisées). Seuls les kebabs qui ont une adresse sont comptés : 692 sur 776 (735 sur 866) ; les kebabs présents seulement dans OpenStreetMap n'en ont souvent pas.

| Voie | Kebabs (776) | Kebabs (866) |
|---|---|---|
| rue du faubourg saint denis | 16 | 20 |
| avenue de clichy | 13 | 14 |
| rue du faubourg du temple | 13 | 13 |
| rue saint denis | 13 | 15 |
| avenue de flandre | 10 | 11 |
| rue de belleville | 10 | 11 |
| avenue jean jaures | 9 | 9 |
| rue ordener | 9 | 10 |
| boulevard de clichy | 9 | 9 |
| rue de la roquette | 8 | 8 |
| rue d avron | 8 | 9 |
| boulevard ornano | 7 | 7 |
| rue de clignancourt | 7 | 7 |
| rue du chemin vert | 7 | 7 |
| rue de vaugirard | 6 | 8 |

## Limites

- **Fusion non contrôlée** : la base de 776 kebabs dépend de 90 fusions incertaines, pas encore vérifiées à la main ; les chiffres du « pire cas » (866) encadrent l'effet de ce contrôle.
- **Kebabs fermés ou absents** : les sources peuvent contenir des établissements fermés, et oublier des kebabs non répertoriés.
- **Rives** : elles sont définies par arrondissement, ce qui range les îles de la Cité et Saint-Louis rive droite.
- **Habitants** : ceux de l'Insee (2021, ménages fiscaux, répartis au prorata), environ 6 % sous la population légale ; les kebabs pour 10 000 habitants sont donc un peu surestimés, surtout dans le 5e et le 6e.
- **Surfaces** : celles du 12e et du 16e incluent les bois de Vincennes et de Boulogne, ce qui abaisse leurs kebabs par km².
- **Axes** : le comptage par voie dépend de l'écriture des adresses ; une même voie mal orthographiée peut être comptée deux fois, et un long boulevard compte plus de kebabs qu'une petite rue simplement parce qu'il est plus long.
- **Description seulement** : ces constats ne testent aucune hypothèse et n'expliquent rien ; les liens avec la population, les revenus et les gares sont l'objet de l'étape 3.
