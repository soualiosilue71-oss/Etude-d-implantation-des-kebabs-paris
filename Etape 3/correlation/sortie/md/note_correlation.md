# Étape 3, tâche 2 : étude de corrélation

*Produit par `Script R/script_correlation.R` (R de base, aucun package), à partir du tableau de la jointure (`../../jointure insee/donnee/jointure_kebabs_insee.csv`, 2 170 carreaux de 200 m), non modifié. Base de 776 kebabs (fusion pas encore contrôlée). Le script a été lancé deux fois : les résultats sont identiques.*

## Méthode (choisie avant le calcul)
- **Variables, par carreau** : densité de kebabs (kebabs ÷ 0,04 km²) ; densité de population (habitants ÷ 0,04 km²) ; âge médian **approché** (âge qui coupe les habitants en deux moitiés, par interpolation dans les tranches d'âge de l'Insee, la dernière bornée à 100 ans) ; taux de pauvreté (ménages pauvres ÷ ménages) ; taux de logement social (logements sociaux ÷ ménages). Tableau : `../donnee/variables_correlation.csv`.
- **Test** : corrélation de Spearman (sur les rangs), adaptée à des données avec beaucoup de zéros (78 % des carreaux sans kebab), quelques valeurs extrêmes et des liens qui ne sont pas forcément en ligne droite. Pearson est donné à titre de comparaison.
- **Tests multiples** : correction de Holm sur les 4 p-valeurs ; seuil 5 %.
- **Effet confondant** : corrélation de Spearman partielle, en retirant l'effet de la densité de population.

## Résultats
| Variable | Spearman | p (Holm) | Pearson | Spearman sans l'effet de la densité | p (Holm) |
|---|---|---|---|---|---|
| Densité de population | **+0,28** | < 0,001 | +0,22 | – | – |
| Âge médian (approché) | **−0,22** | < 0,001 | −0,16 | −0,17 | < 0,001 |
| Taux de pauvreté | **+0,11** | < 0,001 | +0,05 | +0,07 | 0,002 |
| Taux de logement social | **+0,10** | < 0,001 | −0,05 | −0,01 | 0,64 |

*Tableau complet : `../donnee/resultats_correlation.csv`. Graphiques : `visualisation/figure_correlations.png` et `visualisation/figure_quintiles.png`.*

**Densité moyenne de kebabs (kebabs par km²) selon 5 groupes de carreaux de même effectif** (groupe 1 = valeurs les plus basses de la variable, groupe 5 = les plus hautes) :

| Variable | Groupe 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Densité de population | 1,4 | 5,4 | 10,1 | 13,5 | 14,3 |
| Âge médian | 13,5 | 16,1 | 7,2 | 4,9 | 2,8 |
| Taux de pauvreté | 3,4 | 7,4 | 11,3 | 13,6 | 8,9 |
| Taux de logement social | 3,5 | 7,0 | 14,1 | 15,0 | 5,0 |

## Ce que l'on peut dire
- **Les 4 liens sont statistiquement significatifs** (Spearman, après correction de Holm), mais **modestes** : le plus fort, avec la densité de population, vaut +0,28.
- **Densité de population** : plus un carreau est peuplé, plus il a de kebabs, avec un plafond dans les carreaux les plus denses (13,5 puis 14,3 kebabs par km²).
- **Âge médian** : les kebabs sont plus nombreux dans les carreaux jeunes ; la densité de kebabs chute dans les carreaux les plus âgés. Le lien reste quand on retire l'effet de la densité.
- **Pauvreté et logement social** : le lien **n'est pas en ligne droite**. La densité de kebabs monte jusqu'au 4e groupe, puis **retombe** dans les carreaux les plus pauvres ou les plus « sociaux » (souvent de grands ensembles résidentiels, avec peu de commerces). C'est ce qui explique la différence entre Spearman (+0,10) et Pearson (−0,05) pour le logement social. Une fois l'effet de la densité retiré, le lien avec la pauvreté devient très faible (+0,07) et celui avec le logement social disparaît (−0,01, non significatif).

## Limites
- **Lien, pas cause** : une corrélation dit que deux grandeurs varient ensemble, pas que l'une explique l'autre.
- **Variables liées entre elles** : densité, âge, pauvreté et logement social se recoupent ; la corrélation partielle ne retire que l'effet de la densité. Le modèle de l'étape 4 les traitera ensemble.
- **Habitants, pas passants** : les variables décrivent les résidents, pas les personnes qui travaillent ou passent dans le quartier, clients possibles des kebabs.
- **Âge médian approché** : calculé à partir de tranches d'âge, donc approximatif.
- **Données de l'Insee 2021** : ménages fiscaux seulement, valeurs estimées dans les petits carreaux.
- **Taille des carreaux** : les résultats peuvent changer avec des carreaux de 400 m, 600 m ou 1 km (vérification prévue plus tard).
- **Fusion non contrôlée** : la vérification avec le « pire cas » (866 kebabs) est prévue plus tard.
