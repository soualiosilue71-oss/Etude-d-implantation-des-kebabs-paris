# Limites du nettoyage : carreaux Insee de 200 m à Paris

*Fichier produit : `carreaux_paris_200m.csv` (2 170 carreaux, 31 colonnes), par `script_nettoyage_insee.py`, à partir de `../donnee brute/Filosofi2021_carreaux_200m_csv.zip` (lu directement dans le zip, non modifié). Le script a été lancé deux fois : le fichier produit est identique.*

## Ce qui a été fait
1. Sur les 2 298 582 carreaux de France métropolitaine, on garde les **2 170 carreaux** dont la colonne `lcog_geo` contient au moins une commune de Paris (codes Insee 75101 à 75120).
2. `a_cheval` = 1 pour les **248 carreaux** qui touchent aussi une commune hors de Paris. Ils sont gardés en entier, sans réduire leur population.
3. Le centre de chaque carreau est calculé à partir de son identifiant (`CRS3035RES200mN…E…`, coin sud-ouest) : `x_3035`, `y_3035` en mètres (projection EPSG:3035), et `lon`, `lat` en degrés. La conversion utilise la projection azimutale équivalente de Lambert, écrite en Python (formules de l'IOGP, méthode EPSG 9820) et validée sur l'exemple officiel de l'IOGP (écart inférieur à 1 cm). Les 2 170 centres sont dans Paris, et 774 des 776 kebabs de la base fusionnée tombent dans un carreau du fichier.
4. Colonnes gardées : identifiant, centre, `lcog_geo`, `a_cheval`, `valeurs_estimees` (colonne `i_est_200` de l'Insee renommée), `ind`, `men`, `men_pauv`, `ind_snv`, `log_soc`, `men_coll`, `men_prop` et les 11 tranches d'âge (`ind_0_3` à `ind_80p`, `ind_inc`). Les dates de construction et les identifiants des carreaux de 1 km et 2 km ne sont pas gardés.
5. Cinq taux sont ajoutés (une division par zéro donne une case vide, jamais 0) :

| Colonne | Formule | Sens |
|---|---|---|
| `part_18_24` | `ind_18_24 / ind` | part des habitants de 18 à 24 ans |
| `part_moins_25` | `(ind_0_3 + ind_4_5 + ind_6_10 + ind_11_17 + ind_18_24) / ind` | part des moins de 25 ans |
| `part_log_soc` | `log_soc / men` | logements sociaux par ménage |
| `taux_pauvrete` | `men_pauv / men` | part des ménages pauvres |
| `niveau_vie_moyen` | `ind_snv / ind` | niveau de vie moyen par habitant (en euros par an) |

`ind_snv` est, selon le dictionnaire des variables de l'Insee, la somme des niveaux de vie (winsorisés) des habitants du carreau : le diviser par `ind` donne bien le niveau de vie moyen.

## Contrôles
- Carreaux de Paris : 2 170, dont 248 à cheval sur une commune voisine.
- Carreaux à valeurs estimées par l'Insee (`valeurs_estimees` = 1) : 149.
- Carreaux à population nulle : 0 (le fichier ne contient que des carreaux habités).
- Population totale des carreaux (somme de `ind`) : **2 055 150 habitants**, dont 1 943 362 dans les carreaux entièrement parisiens.
- Population officielle de Paris : 2 103 778 habitants selon l'API officielle des communes (geo.api.gouv.fr, dernière population légale publiée). La somme des carreaux est inférieure d'environ 2,3 %. L'écart n'est pas corrigé.

## Limites
1. **Population plus faible que la population officielle** : Filosofi ne compte que les personnes des ménages fiscaux. Les personnes vivant en communauté (foyers, résidences étudiantes, maisons de retraite) ou sans domicile n'y sont pas. De plus, la population officielle comparée n'est pas forcément du même millésime que les données (2021).
2. **Carreaux à cheval** : les 248 carreaux à cheval comptent aussi des habitants hors de Paris (par exemple à Saint-Mandé ou Montreuil). Ils gonflent légèrement la population « parisienne » (environ 111 800 habitants dans ces carreaux), alors que d'autres habitants de Paris sont peut-être dans des carreaux classés dans une autre commune.
3. **Valeurs estimées** : les 149 carreaux à `valeurs_estimees` = 1 ont des valeurs calculées par l'Insee pour respecter le secret statistique. Leurs effectifs ne sont souvent pas entiers, et les taux calculés sur eux sont peu fiables, surtout quand la population est faible.
4. **Taux instables dans les petits carreaux** : dans un carreau de 12 habitants, un seul jeune de 18 à 24 ans représente 8 % de la population. Pour les analyses, il faudra pondérer par la population ou regrouper les carreaux (400 m, 1 km).
5. **Logements sociaux rapportés aux ménages** : `part_log_soc` divise des logements par des ménages, qui sont proches mais pas identiques (dans ce fichier, elle ne dépasse 1 dans aucun carreau).
6. **Carreaux non habités absents** : les zones sans habitant (parcs, gares, bureaux, Seine) n'ont pas de carreau. Les 2 kebabs qui tombent hors des carreaux du fichier sont dans de telles zones ; il faudra les compter dans un carreau à population nulle lors du croisement.
7. **Données de 2021** : la population et les revenus datent de 2021, cinq ans avant le relevé des kebabs.
