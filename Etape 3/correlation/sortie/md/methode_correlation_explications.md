# Étude de corrélation : méthode, choix et lecture des résultats

*Note explicative rédigée le 15/11/2026. Elle explique les choix faits pour l'étude de corrélation (étape 3) et comment lire les résultats. Les chiffres viennent des fichiers `Etape 3\correlation\` (résultats et vérifications).*

## 1. La question

Pour chacun des 2 170 carreaux de 200 m de Paris (grille de l'Insee), la **densité de kebabs** va-t-elle avec :
- la densité de population,
- l'âge médian (approché à partir des tranches d'âge de l'Insee),
- le taux de pauvreté,
- le taux de logement social ?

Densité de kebabs = nombre de kebabs ÷ 0,04 km² (surface d'un carreau). Tous les carreaux ont la même surface : le classement est donc le même que celui du simple nombre de kebabs.

## 2. D'où viennent les variables

L'Insee (Filosofi 2021) fournit des **effectifs** par carreau, pas des pourcentages. Les taux sont **calculés par nos soins** (étape 1, `script_nettoyage_insee.py`) :

| Variable | Calcul |
|---|---|
| Part des moins de 25 ans | habitants de 0 à 24 ans ÷ habitants du carreau |
| Taux de pauvreté | ménages pauvres ÷ ménages du carreau |
| Logements sociaux par ménage | logements sociaux ÷ ménages du carreau |
| Niveau de vie moyen | somme des niveaux de vie ÷ habitants du carreau |

Chaque pourcentage se rapporte **au carreau lui-même**, pas à Paris ni à l'arrondissement. L'âge médian est approché en cherchant l'âge qui coupe les habitants du carreau en deux moitiés égales, à partir des tranches d'âge.

## 3. Pourquoi la corrélation de Spearman (et pas seulement Pearson)

- **Pearson** utilise les valeurs exactes et cherche une ligne droite. Il est très sensible aux valeurs extrêmes.
- **Spearman** utilise le **classement** (rang) des carreaux et cherche seulement que les deux variables « montent ensemble », droite ou courbe.

Deux raisons de préférer Spearman ici :
1. **78 % des carreaux n'ont aucun kebab** (1 699 sur 2 170 ; 471 en ont au moins un). Quelques carreaux extrêmes (jusqu'à 8 kebabs) peuvent fausser Pearson. Pour Spearman, le plus grand carreau n'est qu'un rang au-dessus du suivant.
2. Les liens ne sont pas forcément en ligne droite.

Exemple (5 carreaux, kebabs 1, 2, 3, 4, 100) : Pearson ≈ 0,72, Spearman = 1.

Limite : comme beaucoup de carreaux sont à égalité (0 kebab), Spearman est moins précis entre eux. Pearson est affiché à côté pour comparer.

## 4. Pourquoi la correction de Holm

Un test à 5 % se trompe une fois sur 20 par hasard. Avec 4 tests, le risque d'au moins une fausse alerte monte à environ 19 %. La méthode de **Holm** rend les tests plus exigeants :

1. On range les p-valeurs de la plus petite à la plus grande.
2. On les compare à 5 % ÷ 4, 5 % ÷ 3, 5 % ÷ 2, puis 5 %.
3. Au premier test qui échoue, on s'arrête : lui et les suivants sont jugés non significatifs.

Holm protège autant que Bonferroni, en étant un peu moins sévère. Nos quatre p-valeurs sont minuscules (la plus grande est d'environ 0,000008) : les quatre liens restent significatifs.

## 5. Pourquoi une corrélation partielle

Un quartier très peuplé a plus de tout, y compris de kebabs. La **corrélation partielle** mesure le lien entre les kebabs et une variable **une fois l'effet de la densité de population retiré**. Elle répond à : « ce lien existe-t-il en plus de l'effet de la population ? ».

## 6. Résultats à 200 m (776 kebabs)

| Variable | Spearman | Après retrait de la densité |
|---|---|---|
| Densité de population | +0,28 | (sans objet) |
| Âge médian | −0,22 | −0,17, significatif |
| Taux de pauvreté | +0,11 | +0,07, très faible |
| Logement social | +0,10 | −0,01, non significatif (p corrigée 0,64) |

Les quatre premiers liens sont significatifs après Holm, mais **modestes** (1 serait un lien parfait). Pour la pauvreté et le logement social, la relation n'est pas une droite : elle monte puis retombe dans les carreaux les plus pauvres ou sociaux (l'explication « grands ensembles résidentiels » est une hypothèse, non vérifiée).

## 7. Pourquoi garder 200 m comme grille principale

- C'est la grille publiée par l'Insee : aucun regroupement de notre part.
- Elle est assez fine pour distinguer des quartiers.
- Le sujet la propose (« ex. 200 m de côté »).

Les corrélations montent avec la taille du carreau (densité : +0,28 à 200 m, +0,70 à 1 km). Ce n'est **pas** un lien plus réel : regrouper les carreaux lisse le hasard et fait monter mécaniquement les corrélations. Choisir la taille qui donne le plus beau résultat serait trompeur. Le résultat de référence est donc celui à 200 m, les autres tailles servent de contrôle.

## 8. Vérifications (Spearman, \* = significatif après Holm)

| Version | Densité pop. | Âge médian | Pauvreté | Logement social |
|---|---|---|---|---|
| 200 m, 776 kebabs | +0,28\* | −0,22\* | +0,11\* | +0,10\* |
| 200 m, pire cas 866 | +0,28\* | −0,21\* | +0,11\* | +0,10\* |
| 400 m (625 carreaux) | +0,51\* | −0,30\* | +0,12\* | +0,14\* |
| 600 m (304 carreaux) | +0,59\* | −0,35\* | +0,16\* | +0,18\* |
| 1 km (130 carreaux) | +0,70\* | −0,39\* | +0,23\* | +0,26\* |

- **Pire cas (866)** : les 90 fusions incertaines sont supposées fausses. Écart de 0,01 au maximum : le contrôle des fusions ne remettra pas ces conclusions en cause.
- **Autres tailles** : chaque lien garde le même sens et reste significatif.
- Après retrait de la densité, seul l'âge reste significatif partout (−0,17 à −0,25).

## 9. Limites à écrire dans le rapport

- Ce sont des **liens, pas des causes** : les quartiers peuplés, jeunes ou centraux ont aussi plus de passage et de commerces.
- 78 % de carreaux à 0 kebab : liens plus bruités à 200 m.
- Taux calculés par nous à partir d'effectifs de l'Insee, parfois estimés sur de petits carreaux.
- La fusion des deux sources de kebabs n'est pas encore contrôlée (sans effet ici d'après le pire cas).
- **Non vérifié** : la version sans les carreaux « à cheval » sur une autre commune ni ceux aux valeurs estimées.
- **Ordre des règles** : la méthode (variables, Spearman, Holm, seuil de 5 %, corrélation partielle) a été décrite **avant** le calcul dans le plan, mais il n'existe pas de fiche de règles séparée et datée pour cette première partie. Le découpage en 5 groupes des graphiques a été ajusté pendant le calcul, sans effet sur les corrélations. Pour les vérifications, la règle a été fixée avant le calcul.

## 10. Formulation proposée pour le rapport

> « Les taux sont calculés à partir des effectifs de l'Insee (Filosofi 2021). La corrélation de Spearman est préférée à celle de Pearson car 78 % des carreaux n'ont aucun kebab et que le lien n'est pas nécessairement linéaire. Les p-valeurs sont corrigées par la méthode de Holm (quatre tests). Les résultats à 200 m sont confirmés avec 866 kebabs et avec des carreaux de 400 m à 1 km ; la hausse des corrélations avec la taille du carreau est un effet du découpage et non un lien plus fort. Ces liens ne sont pas des relations de cause à effet. »
