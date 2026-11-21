# Étape 3, tâche 1 : import et jointure spatiale avec les données carroyées de l'Insee

*Fichier produit : `jointure_kebabs_insee.csv` (2 170 lignes, 33 colonnes), par `script_jointure.R` (R de base, aucun package), à partir des fichiers de l'étape 1, non modifiés. Le script a été lancé deux fois : le fichier produit est identique.*

## Ce qui a été fait
1. **Import** : les 2 170 carreaux habités de 200 m de l'Insee qui touchent Paris (Filosofi 2021, nettoyés à l'étape 1) et les 776 kebabs de la base fusionnée.
2. **Jointure spatiale** : la position de chaque kebab (longitude, latitude) est convertie dans la projection de l'Insee (EPSG:3035), puis le kebab est placé dans le carré de 200 m qui contient son point. On compte ensuite les kebabs de chaque carreau.
3. **Deux comptages** : `nb_kebabs_776` (base actuelle) et `nb_kebabs_866` (« pire cas » où les 90 fusions incertaines sont défaites : chaque paire redevient deux kebabs, à leurs deux positions).
4. **Tableau final** : une ligne par carreau, avec ses deux nombres de kebabs et toutes ses variables de l'Insee (habitants, ménages, ménages pauvres, niveau de vie, logements sociaux, tranches d'âge et les taux calculés à l'étape 1).

## Contrôles
- 776 kebabs : 774 dans un carreau habité et 2 dans un carreau sans habitant, donc absent du fichier de l'Insee (total vérifié : 776).
- 866 kebabs : 864 dans un carreau habité et 2 hors grille (total vérifié : 866).
- 471 carreaux sur 2 170 ont au moins un kebab.
- Les comptages sont identiques à ceux de l'étape 2 (`Etape 2/carte densite 200m/kebabs_par_carreau.csv`).

## Limites
- **Carreaux sans habitant absents** : l'Insee ne publie que les carreaux habités ; les 2 kebabs situés dans un carreau sans habitant ne sont pas dans le tableau (ils ne sont pas supprimés de la base des kebabs).
- **Un point par kebab** : la position vient de kebab-frites (adresse géocodée) ou d'OpenStreetMap ; un kebab tout près d'une limite de carreau peut tomber dans le carreau voisin.
- **Fusion non contrôlée** : d'où les deux comptages (776 et 866).
- **Données de l'Insee** : celles de 2021 (ménages fiscaux), avec des valeurs estimées dans les petits carreaux (colonne `valeurs_estimees`).
