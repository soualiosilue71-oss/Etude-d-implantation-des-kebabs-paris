# Note : kebabs et gares (étape 3)

Règles fixées avant le calcul : `fiche_regles_gares.md`. Script : `../Script R/script_gares.R` (R de base).

## Ce qui a été fait
- Pour chacun des 2 170 carreaux, on a calculé la distance à vol d'oiseau, depuis le centre du carreau, jusqu'à la **grande gare** la plus proche (7 gares) et jusqu'à la **gare** la plus proche (27 gares SNCF/RER).
- Contrôle de la projection : en reprojetant les centres des carreaux, on retombe sur les coordonnées de l'Insee à 0,06 m près.
- Les deux distances ont été ajoutées à la jointure (`../../donnee/jointure_avec_gares.csv`) et étudiées avec les 4 variables socio-démographiques : Spearman, Holm sur 6 tests, puis corrélation partielle sans l'effet de la densité de population.

## Résultats (2 170 carreaux, 774 kebabs dans un carreau habité)

| Variable | Spearman | Significatif (Holm) | Partielle (sans densité de pop.) | Significatif |
|---|---|---|---|---|
| Densité de population | +0,28 | oui | – | – |
| Âge médian | −0,22 | oui | −0,17 | oui |
| Taux de pauvreté | +0,11 | oui | +0,07 | oui |
| Taux de logement social | +0,10 | oui | −0,01 | non |
| **Distance à la grande gare** | **−0,24** | **oui** | **−0,21** | **oui** |
| Distance à la gare (27) | −0,04 | oui, de justesse (p = 0,046) | −0,06 | oui (p = 0,014) |

Figure : `../visualisation/figure_correlations_gares.png` (barres : Spearman ; croix : partielle).

**Lecture par tranches (distance à la grande gare la plus proche) :**

| Tranche | Carreaux | Kebabs | Kebabs/km² | Kebabs pour 10 000 hab. | Carreaux avec au moins un kebab |
|---|---|---|---|---|---|
| moins de 300 m | 37 | 45 | 30,4 | 17,4 | 51 % |
| 300 à 800 m | 206 | 111 | 13,5 | 6,0 | 30 % |
| plus de 800 m | 1 927 | 618 | 8,0 | 3,4 | 20 % |

Figure : `../visualisation/figure_tranches_gares.png`.

## Ce qu'on peut en dire
- **Les kebabs sont nettement plus nombreux près des grandes gares** : environ 4 fois plus denses à moins de 300 m qu'au-delà de 800 m. La baisse est régulière d'une tranche à l'autre.
- Le lien tient quand on retire l'effet de la densité de population (−0,21) : ce n'est donc pas seulement « il y a plus de monde autour des gares ». C'est même la 2ᵉ corrélation la plus forte, derrière la densité de population.
- Avec **toutes** les gares (dont les petites gares RER du 16ᵉ), le lien est presque nul (−0,04). C'est le flux des **grandes** gares qui compte, pas la présence d'une gare.

## Limites
- Corrélation n'est pas cause : les grandes gares sont dans des quartiers commerçants et passants ; une partie de l'effet « gare » peut être un effet « quartier animé ».
- La tranche « moins de 300 m » ne compte que 37 carreaux : le chiffre de 30,4 kebabs/km² est fragile.
- Métro non pris en compte.
- Résultats calculés avec 776 kebabs (base actuelle) ; le pire cas (866) n'a pas été refait ici.
