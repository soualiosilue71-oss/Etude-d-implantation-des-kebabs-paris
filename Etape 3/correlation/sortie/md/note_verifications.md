# Étape 3 : vérifications de l'étude de corrélation

*Produit par `Script R/script_verifications.R` (R de base, aucun package), à partir du tableau de la jointure, non modifié. Résultats : `../donnee/resultats_verifications.csv` ; graphique : `visualisation/figure_verifications.png`.*

## Règles (fixées avant le calcul, plan du 15/11/2026)
- Même étude que l'analyse principale : 4 variables, corrélation de Spearman, correction de Holm (4 tests), seuil de 5 %, corrélation partielle sans l'effet de la densité de population.
- **Pire cas** : 866 kebabs, les 90 fusions incertaines étant toutes défaites.
- **Carreaux plus grands** : les carreaux de 200 m sont regroupés en carreaux de 400 m, 600 m et 1 km ; on additionne kebabs, habitants, ménages, ménages pauvres, logements sociaux et tranches d'âge, puis on recalcule les variables. Surface d'un grand carreau = nombre de carreaux habités × 0,04 km². Un grand carreau est gardé s'il compte au moins 20 habitants.

## Résultats (corrélation de Spearman ; * = significatif après correction de Holm)
| Version | Carreaux | Densité de population | Âge médian | Taux de pauvreté | Taux de logement social |
|---|---|---|---|---|---|
| 200 m (776 kebabs) | 2 170 | +0,28* | −0,22* | +0,11* | +0,10* |
| 200 m, pire cas (866) | 2 170 | +0,28* | −0,21* | +0,11* | +0,10* |
| 400 m | 625 | +0,51* | −0,30* | +0,12* | +0,14* |
| 600 m | 304 | +0,59* | −0,35* | +0,16* | +0,18* |
| 1 km | 130 | +0,70* | −0,39* | +0,23* | +0,26* |

**Corrélations partielles (sans l'effet de la densité de population)** :

| Version | Âge médian | Taux de pauvreté | Taux de logement social |
|---|---|---|---|
| 200 m (776) | −0,17* | +0,07* | −0,01 |
| 200 m, pire cas (866) | −0,17* | +0,07* | −0,01 |
| 400 m | −0,22* | +0,08 | −0,03 |
| 600 m | −0,22* | +0,10 | +0,00 |
| 1 km | −0,25* | +0,09 | −0,04 |

## Ce que l'on peut dire
- **Le pire cas ne change rien** : avec 866 kebabs, les corrélations sont identiques à 0,01 près. Le contrôle manuel des 90 fusions incertaines ne pourra donc pas modifier ces conclusions.
- **Les conclusions tiennent à toutes les tailles de carreaux** : chaque lien garde le même sens et reste significatif de 200 m à 1 km. Les liens se renforcent quand les carreaux grandissent (densité : de +0,28 à +0,70), parce que les grands carreaux lissent le hasard des petits effectifs (beaucoup de carreaux de 200 m n'ont aucun kebab).
- **Une fois l'effet de la densité retiré**, seul l'âge garde un lien significatif à toutes les échelles. Le lien avec la pauvreté n'est significatif qu'à 200 m, et celui avec le logement social ne l'est jamais : leur lien apparent avec les kebabs passe surtout par la densité de population.

## Limites
- **Moins de carreaux quand ils grandissent** : 130 carreaux de 1 km seulement, donc des tests moins puissants.
- **Effet de l'échelle** : la force d'une corrélation dépend de la taille des unités spatiales (problème connu en géographie) ; c'est pourquoi on regarde surtout si le **sens** des liens reste le même.
- **Carreaux voisins** : des carreaux proches se ressemblent, ce qui rend les p-valeurs un peu trop optimistes.
- **Lien, pas cause** : ces vérifications montrent que les liens sont solides, pas qu'ils sont causaux.
