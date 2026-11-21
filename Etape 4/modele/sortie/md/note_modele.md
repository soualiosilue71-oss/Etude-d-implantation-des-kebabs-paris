# Note : modèle explicatif (étape 4)

Règles fixées avant le calcul : `fiche_regles_modele.md` (19/11/2026), appliquées sans changement.
Script : `../Script R/script_modele.R` (R de base + `randomForest`). Relançable : graine fixée, mêmes résultats à chaque lancement.

## Ce qui a été fait
- **Question** : le carreau de 200 m a-t-il au moins un kebab ? 2 170 carreaux, dont 471 avec kebab (21,7 %). Aucun carreau retiré.
- **5 variables**, centrées-réduites : densité de population (log), âge médian, taux de pauvreté, taux de logement social, distance à la grande gare (log).
- **Deux modèles** : régression logistique (principal) et forêt aléatoire (500 arbres).
- **Validation croisée par arrondissement** : chaque carreau est prédit par un modèle entraîné sur les 19 autres arrondissements. 139 carreaux de bord, dont le centre est hors de Paris, sont rattachés à l'arrondissement le plus proche.
- **Seuil** : « kebab oui » si la probabilité prédite dépasse 22 %.

## Qualité de prédiction (validation croisée par arrondissement)

| Modèle | AUC | Bien classés | Sensibilité | Spécificité | Précision | F1 |
|---|---|---|---|---|---|---|
| Naïf (toujours « pas de kebab ») | 0,50 | 78,3 % | 0 % | 100 % | – | 0 |
| **Régression logistique** | **0,76** | 66,9 % | 75,4 % | 64,6 % | 37,1 % | **0,50** |
| Forêt aléatoire | 0,75 | 66,3 % | 72,0 % | 64,7 % | 36,1 % | 0,48 |

**Matrice de confusion de la régression logistique** (2 170 carreaux) :

| | Prédit « kebab » | Prédit « pas de kebab » |
|---|---|---|
| **A un kebab** (471) | 355 trouvés | 116 manqués |
| **N'a pas de kebab** (1 699) | 602 fausses alertes | 1 097 bien écartés |

Figure : `../visualisation/figure_courbes_roc.png`.

**Lecture** :
- Les deux modèles font nettement mieux que le hasard (AUC 0,76 contre 0,50) : le profil d'un carreau aide vraiment à prévoir la présence d'un kebab.
- Le modèle trouve 3 carreaux à kebab sur 4, mais au prix de nombreuses fausses alertes : sur les carreaux qu'il désigne, un peu plus d'un sur trois seulement a vraiment un kebab. Beaucoup de carreaux « favorables » n'en ont pas.
- Le modèle naïf a plus de « bien classés » (78 %) parce qu'il répond toujours « non », mais il ne trouve aucun kebab (F1 = 0) : le taux de bien classés n'est pas une bonne mesure ici.
- La forêt aléatoire ne fait pas mieux que la régression logistique : il n'y a pas de lien « courbe » important que la régression manquerait. On garde la régression logistique, plus simple à expliquer.

## Les variables qui comptent (régression logistique sur les 2 170 carreaux)

| Variable (un écart-type de plus) | Rapport de chances | IC à 95 % | p |
|---|---|---|---|
| Densité de population (log) | **3,90** | 3,06 – 4,98 | < 0,001 |
| Taux de pauvreté | 1,40 | 1,20 – 1,63 | < 0,001 |
| Âge médian | 0,67 | 0,57 – 0,78 | < 0,001 |
| Taux de logement social | 0,69 | 0,59 – 0,80 | < 0,001 |
| Distance à la grande gare (log) | 0,61 | 0,55 – 0,69 | < 0,001 |

Rapport de chances > 1 : plus de chances d'avoir un kebab ; < 1 : moins de chances. Figure : `../visualisation/figure_rapports_chances.png`.

**Importance dans la forêt aléatoire** (baisse de précision quand la variable est brouillée) : densité 27,4 ; distance à la grande gare 17,6 ; pauvreté 17,4 ; logement social 16,6 ; âge 11,7. Figure : `../visualisation/figure_importance_foret.png`.

**Lecture**, toutes les autres variables étant égales :
- **Densité de population** : de loin le premier facteur. Un carreau plus peuplé d'un écart-type a environ 4 fois plus de chances d'avoir un kebab.
- **Grande gare** : 2ᵉ facteur dans les deux modèles. Plus on s'éloigne d'une grande gare, moins il y a de chances d'avoir un kebab (chances × 0,61 par écart-type).
- **Âge** : les quartiers jeunes ont plus de chances d'avoir un kebab, même une fois la densité et les gares prises en compte. C'est la réponse à la question de l'étape 3 : l'effet de l'âge ne vient pas seulement des gares.
- **Pauvreté** : à densité, âge et gare égaux, les carreaux plus pauvres ont plus de chances d'avoir un kebab (× 1,40).
- **Logement social** : le sens **s'inverse** par rapport à l'étape 3 (corrélation simple +0,10). À pauvreté égale, plus il y a de logements sociaux, moins il y a de kebabs. Une explication possible, non vérifiée : les grands ensembles de logements sociaux sont souvent des quartiers résidentiels avec peu de commerces, alors que la pauvreté dans le vieux Paris dense va de pair avec des rues commerçantes. Les deux variables se recoupent (corrélation de Spearman +0,51), donc ce résultat est à présenter avec prudence.

## Vérification : pire cas (866 kebabs)
Les résultats sont **strictement identiques**. Ce n'est pas une erreur : les 90 fusions incertaines rapprochent deux points à moins de 15 m, qui tombent toujours dans le même carreau. Défaire ces fusions change le **nombre** de kebabs d'un carreau, mais jamais sa réponse oui/non (vérifié : 0 carreau différent sur 2 170).

## Limites
- **Lien, pas cause** : la densité et la gare signalent probablement des quartiers animés et commerçants, que nos données ne mesurent pas (nombre de commerces, passage, loyers commerciaux).
- **Beaucoup de fausses alertes** : le modèle repère les quartiers favorables, pas les emplacements exacts. Le choix d'une rue ou d'un local dépend de facteurs absents du modèle.
- **Oui/non seulement** : on perd la différence entre 1 et plusieurs kebabs.
- **Carreaux voisins** : même découpée par arrondissement, la validation garde des carreaux de bord proches de part et d'autre d'une limite ; les scores restent peut-être un peu optimistes.
- **Seuil de 22 %** : un autre seuil changerait la matrice de confusion et le F1 (pas l'AUC).
- **Variables corrélées** : pauvreté et logement social (Spearman +0,51), densité et logement social (+0,38). Leurs effets séparés sont moins sûrs que l'effet d'ensemble ; les autres variables sont peu corrélées entre elles (moins de 0,25 en valeur absolue).
- Données Insee de 2021 pour des kebabs relevés en 2026 ; modèle valable pour Paris seulement.

## Interface interactive
`../visualisation/interface_modele.html` (script : `../Script R/script_interface.R`, R de base), s'ouvre par double-clic. Version 2 du 21/11/2026, simplifiée à la demande de SILUE Soualio (la version précédente était jugée trop chargée et peu compréhensible) :
- **Un seul modèle** (régression logistique), **seuil fixe de 22 %** (règle de la fiche) : plus de chiffres contradictoires.
- **Scores en français simple** : 75 % des carreaux à kebab sont trouvés ; 37 % des « OUI » ont vraiment un kebab ; fiabilité 0,76 sur 1 (AUC).
- **Carte à 2 vues** : « Ce que prédit le modèle » (chances de chaque carreau) et « Le modèle face à la réalité » (bien trouvé, fausse alerte, inattendu, rien). Case pour afficher les **776 vrais kebabs** en points (nom, adresse, note au clic).
- **Fiche d'un carreau** au clic : verdict en clair (bonne prédiction, fausse alerte…), kebabs réels et leurs noms, ce que disait le modèle, habitants, densité, âge, pauvreté, logement social, grande gare la plus proche (nom et distance).
- **Simulateur** : gros « KEBAB : OUI / NON », 5 curseurs, phrase « ce qui aide / ce qui freine » par rapport à un carreau parisien moyen (médian). Régression entraînée sur tous les carreaux : la probabilité d'un carreau peut différer de quelques points de celle de la fiche (modèle entraîné sans son arrondissement).
- **Résumé par arrondissement** : kebabs, carreaux avec kebab réels / attendus (somme des chances prédites), et si l'arrondissement en a plus ou moins que prévu ; un clic zoome sur l'arrondissement.
- Contrôle : chaque kebab est replacé dans son carreau ; 0 écart avec la jointure de l'étape 3.
- Bandeau du simulateur en 3 niveaux (ajout du 21/11/2026) : « OUI » (30 % ou plus), « OUI DE JUSTESSE » (entre 22 et 30 % : à peine plus que la moyenne de Paris), « NON » (moins de 22 %). Le seuil de 22 % de la fiche n'est pas modifié.
