# Fiche des règles : modèle (étape 4)

Règles fixées le 19/11/2026, **avant tout calcul**, et validées par SILUE Soualio (a : forêt aléatoire oui ; b : seuil 22 % ; c : dossier Etape 4/modele ; validation croisée par arrondissement ; oui/non seulement ; pire cas en vérification). On ne les modifie pas après avoir vu les résultats ; tout écart sera signalé comme tel dans la note des résultats.

## 1. Question
Peut-on prévoir si un carreau de 200 m a **au moins un kebab** à partir du profil de ses habitants et de sa distance à une grande gare ? Quelles variables comptent, les autres étant égales ?

## 2. Données
- Les 2 170 carreaux habités de 200 m de l'étape 3 : `Etape 3/gares/donnee/jointure_avec_gares.csv` (lecture seule), base actuelle de 776 kebabs.
- Un carreau dont une variable ne peut pas être calculée (aucun ménage) est retiré ; leur nombre sera indiqué.
- Les 2 kebabs situés dans un carreau sans habitant (hors grille Insee) ne sont pas comptés.

## 3. Ce qu'on prédit
- `kebab = 1` si le carreau a au moins un kebab, `0` sinon (environ 22 % de 1).
- On ne prédit pas le nombre de kebabs : on perd la différence entre 1 et plusieurs kebabs (limite assumée).

## 4. Les 5 variables explicatives
| Variable | Transformation |
|---|---|
| Densité de population (hab./km²) | logarithme (variable très étalée) |
| Âge médian approché | aucune |
| Taux de pauvreté | aucune |
| Taux de logement social (logements sociaux / ménages) | aucune |
| Distance à la grande gare la plus proche (m) | logarithme (variable très étalée) |

- Les petites gares ne sont pas utilisées : leur lien avec les kebabs est presque nul (étape 3).
- Toutes les variables sont centrées-réduites (même échelle) pour comparer leur poids.

## 5. Modèles
- **Modèle principal : régression logistique** (R de base, `glm`, famille binomiale).
- **Second modèle : forêt aléatoire** (package `randomForest`, 500 arbres, réglages par défaut). Le package doit être installé par l'utilisateur ; s'il manque, le script s'arrête avec un message.

## 6. Évaluation
- **Validation croisée découpée par arrondissement** (20 groupes) : on retire un arrondissement, on entraîne le modèle sur les 19 autres, on prédit les carreaux de l'arrondissement retiré ; on recommence pour chacun des 20. Chaque carreau est ainsi prédit par un modèle qui n'a vu **aucun carreau de son arrondissement**, ce qui évite que des carreaux voisins (qui se ressemblent) se retrouvent à la fois dans l'apprentissage et dans le test.
- **Arrondissement d'un carreau** : celui qui contient le centre du carreau (contours de la Ville de Paris) ; pour un carreau de bord dont le centre est hors de Paris, l'arrondissement le plus proche du centre.
- Graine fixée (`set.seed(2026)`) pour la forêt aléatoire, qui utilise du hasard.
- Mesures, calculées sur l'ensemble des 2 170 prédictions ainsi obtenues :
  - **AUC** (mesure principale : 0,5 = hasard, 1 = parfait) ;
  - **matrice de confusion** ;
  - **F1-score** ;
  - part de carreaux bien classés, sensibilité (kebabs trouvés), spécificité.
- **Seuil** : un carreau est classé « kebab oui » si la probabilité prédite dépasse **22 %**, la part réelle de carreaux avec kebab (et non 50 %, qui ferait presque toujours répondre « non »).
- **Point de comparaison** : un modèle naïf qui dit toujours « pas de kebab » (environ 78 % de bien classés, F1 = 0, AUC = 0,5).

## 7. Interprétation
- Régression logistique : sens et force de chaque variable (rapport de chances pour un écart-type de plus), intervalle de confiance à 95 %, test de chaque variable au seuil de 5 %.
- Forêt aléatoire : importance des variables.
- On parle de **lien**, jamais de cause.

## 8. Vérification
- Refaire la régression logistique avec le **pire cas** (866 kebabs, les 90 fusions incertaines défaites).

## 9. Rangement
- Dossier `Etape 4/modele` : `donnee`, `sortie/Script R`, `sortie/visualisation`, `sortie/md`, comme les étapes précédentes.
- Scripts en R ; aucune donnée d'entrée n'est modifiée.

## Limites connues avant le calcul
- Des carreaux voisins se ressemblent : c'est pour cela que la validation croisée est découpée par arrondissement. Elle est plus sévère qu'un tirage au hasard, donc les scores seront plus bas mais plus honnêtes. Les carreaux de bord de deux arrondissements voisins restent proches l'un de l'autre.
- Le modèle n'est évalué que sur Paris : rien ne dit qu'il marcherait ailleurs.
- Les variables viennent de l'Insee 2021, les kebabs de 2026.
- Un modèle qui prédit bien ne prouve pas de cause : la densité et les gares peuvent signaler des quartiers animés et commerçants, que nos données ne mesurent pas.
