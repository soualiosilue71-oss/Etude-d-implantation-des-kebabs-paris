# Pourquoi l'analyse principale reste à l'échelle des carreaux de 200 m

*Note rédigée le 15 novembre 2026, après les vérifications de l'étude de corrélation (`note_verifications.md`).*

## La question
Les vérifications montrent que les corrélations entre la densité de kebabs et le profil des habitants sont **plus fortes** quand on regroupe les carreaux de 200 m en carreaux plus grands :

| Taille des carreaux | Carreaux | Densité de population | Âge médian | Taux de pauvreté | Taux de logement social |
|---|---|---|---|---|---|
| 200 m | 2 170 | +0,28 | −0,22 | +0,11 | +0,10 |
| 400 m | 625 | +0,51 | −0,30 | +0,12 | +0,14 |
| 600 m | 304 | +0,59 | −0,35 | +0,16 | +0,18 |
| 1 km | 130 | +0,70 | −0,39 | +0,23 | +0,26 |

*(Corrélations de Spearman, toutes significatives après correction de Holm.)*

Faut-il alors travailler avec des carreaux plus grands ? **Non** : l'analyse principale reste à 200 m, et les autres tailles servent de vérification.

## Les raisons
1. **C'est la règle fixée au départ.** Le choix du périmètre (`Etape 1/perimettre`) retient les carreaux de 200 m **avant toute analyse**, et prévoit les tailles de 400 m, 600 m et 1 km seulement pour vérifier les résultats. Passer à 1 km parce que les corrélations y sont plus fortes reviendrait à choisir la méthode **après** avoir vu les résultats, ce qui fausserait l'étude.
2. **C'est la taille des données de l'Insee.** Les données carroyées Filosofi sont publiées en carreaux de 200 m : à cette taille, on utilise les chiffres officiels tels quels, sans regroupement ni approximation.
3. **Plus de carreaux, des tests plus solides.** On dispose de 2 170 carreaux à 200 m, contre 625 à 400 m, 304 à 600 m et seulement 130 à 1 km.
4. **Plus de précision pour la suite.** Pour mesurer l'effet des gares (H3), il faut savoir si un kebab est à 100 m ou à 800 m d'une gare : un carreau de 1 km mélangerait les deux.
5. **Une corrélation plus forte n'est pas « meilleure ».** Les grands carreaux lissent les différences : à 200 m, beaucoup de carreaux n'ont aucun kebab un peu par hasard, alors qu'à 1 km ce hasard se compense. La force d'une corrélation dépend toujours de la taille des unités spatiales (c'est un problème connu en géographie, appelé « problème des unités spatiales modifiables »). Ce qui compte, c'est que **le sens des liens reste le même** à toutes les tailles, et c'est le cas.

## Ce que montrent les autres tailles
- Les **quatre liens gardent le même sens** et restent **significatifs** de 200 m à 1 km : les résultats ne dépendent pas de la taille choisie.
- Une fois l'effet de la densité de population retiré, **seul l'âge** reste significatif à toutes les tailles ; le lien avec la pauvreté ne l'est qu'à 200 m, et celui avec le logement social ne l'est jamais.
- Avec 866 kebabs (pire cas où les 90 fusions incertaines sont défaites), les résultats à 200 m sont identiques à 0,01 près.

## Phrase proposée pour le rapport
> L'analyse principale porte sur les carreaux de 200 m, taille fixée avant l'analyse et correspondant aux données de l'Insee. Les mêmes calculs sur des carreaux de 400 m, 600 m et 1 km donnent des liens de même sens, plus forts à mesure que les carreaux grandissent, ce qui confirme la solidité des résultats sans changer leur interprétation.

## Pour l'étape 4 (modèle)
À 200 m, 78 % des carreaux n'ont aucun kebab. Le modèle pourra prédire si un carreau a **au moins un kebab** (oui ou non) à 200 m, avec une vérification à 400 m.
