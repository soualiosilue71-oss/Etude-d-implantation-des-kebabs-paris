# Limites du tableau des arrondissements

*Fichier produit : `arrondissements_paris_propre.csv` (20 lignes, 13 colonnes), par `script_nettoyage_arrondissements.py`, à partir des contours (`../donnee brute/arrondissements_brut.geojson`, version Ville de Paris du 4 mars 2016), des populations officielles (`../donnee brute/populations_officielles_brut.json`) et des carreaux Insee (`../../insee/donnee traiter/carreaux_paris_200m.csv`), non modifiés. Le script a été lancé deux fois : le fichier produit est identique.*

## Méthode

### Règle de départ, abandonnée : le centre du carreau
Chaque carreau Insee de 200 m était d'abord rangé, en entier, dans l'arrondissement qui contenait son centre. Cette règle posait deux problèmes :
- **139 carreaux de bord** avaient leur centre hors de Paris : ils n'étaient rangés nulle part, et leurs **82 154 habitants** étaient perdus, alors qu'une partie habite dans Paris ;
- un carreau à cheval sur deux arrondissements était compté en entier dans l'un des deux, ce qui gonflait certains petits arrondissements (**3e : +7,2 %, 8e : +6,6 %** par rapport à la population officielle).

### Méthode retenue : le prorata de la surface
Chaque carreau est partagé entre les arrondissements **au prorata de sa surface** : on calcule quelle part du carré de 200 m tombe dans chaque arrondissement, et on lui attribue la même part de **toutes les variables additives** (habitants, ménages, ménages pauvres, somme des niveaux de vie, logements sociaux, tranches d'âge). La part du carreau située hors de Paris n'est comptée dans aucun arrondissement. Les taux (niveau de vie moyen, taux de pauvreté, part des moins de 25 ans, logements sociaux) sont calculés ensuite, sur ces sommes réparties.

- **Calcul** : en projection EPSG:3035 (Lambert azimutale équivalente, qui conserve les surfaces), le contour de chaque arrondissement est découpé par le carré du carreau (algorithme de Sutherland-Hodgman), puis on mesure la surface du morceau obtenu.
- **Précision** : sur 10 carreaux de bord, le découpage a été comparé à un comptage de 10 000 points répartis dans chaque carré. L'écart maximal est de 0,08 % de la surface du carreau. Aucun carreau n'est compté plus d'une fois (somme de ses parts au plus égale à 1).
- **Surfaces** : la surface de chaque arrondissement, calculée depuis son contour, correspond à celle fournie par la Ville de Paris à moins de 0,005 km² près.
- **Choix fait après avoir vu le problème** : cette méthode a été adoptée après avoir constaté les défauts de la règle du centre. Elle n'était pas prévue au départ, ce qui est à déclarer dans le rapport.

### Colonnes
| Colonne | Calcul |
|---|---|
| `surface_km2` | surface du contour |
| `nb_carreaux` | carreaux dont une partie est dans l'arrondissement |
| `population` | somme de `ind × part` |
| `densite_hab_km2` | `population / surface_km2` |
| `niveau_vie_moyen` | somme de `ind_snv × part` / somme de `ind × part` (euros par an) |
| `taux_pauvrete` | somme de `men_pauv × part` / somme de `men × part` |
| `part_moins_25` | somme des habitants de 0 à 24 ans × part / somme de `ind × part` |
| `part_log_soc` | somme de `log_soc × part` / somme de `men × part` |
| `population_officielle` | population légale (geo.api.gouv.fr), pour contrôle |
| `rang_densite` | de 1 (le plus dense) à 20 |

## Contrôles
- Carreaux : 1 925 entièrement dans Paris, 242 en partie, 3 sans aucune partie dans Paris.
- Habitants des 2 170 carreaux : 2 055 150, dont **1 979 858 comptés dans Paris** et **75 292 dans la partie des carreaux de bord située hors de Paris** (non comptés).
- Total des 20 arrondissements : 1 972 998 avec la règle du centre, **1 979 858 avec le prorata**, contre **2 103 778** selon la population officielle : l'écart passe de −6,2 % à **−5,9 %**.

### Population par arrondissement, avant et après
| Arr. | Officielle | Règle du centre | Écart | Prorata | Écart |
|---|---|---|---|---|---|
| 1er | 15 114 | 14 421 | −4,6 % | 15 447 | +2,2 % |
| 2e | 19 847 | 19 284 | −2,8 % | 19 049 | −4,0 % |
| 3e | 32 179 | 34 482 | +7,2 % | 30 432 | −5,4 % |
| 4e | 27 332 | 22 800 | −16,6 % | 23 946 | −12,4 % |
| 5e | 55 252 | 42 720 | −22,7 % | 44 024 | −20,3 % |
| 6e | 40 389 | 32 265 | −20,1 % | 31 318 | −22,5 % |
| 7e | 48 015 | 45 873 | −4,5 % | 45 770 | −4,7 % |
| 8e | 35 317 | 37 661 | +6,6 % | 37 410 | +5,9 % |
| 9e | 57 271 | 51 068 | −10,8 % | 54 622 | −4,6 % |
| 10e | 83 873 | 86 285 | +2,9 % | 82 684 | −1,4 % |
| 11e | 138 170 | 131 236 | −5,0 % | 133 440 | −3,4 % |
| 12e | 138 024 | 133 148 | −3,5 % | 135 718 | −1,7 % |
| 13e | 181 271 | 167 460 | −7,6 % | 166 617 | −8,1 % |
| 14e | 136 455 | 116 046 | −15,0 % | 118 686 | −13,0 % |
| 15e | 229 713 | 214 334 | −6,7 % | 214 457 | −6,6 % |
| 16e | 159 386 | 156 674 | −1,7 % | 157 730 | −1,0 % |
| 17e | 159 212 | 155 475 | −2,3 % | 155 065 | −2,6 % |
| 18e | 183 127 | 158 194 | −13,6 % | 158 343 | −13,5 % |
| 19e | 178 691 | 174 403 | −2,4 % | 172 419 | −3,5 % |
| 20e | 185 140 | 179 169 | −3,2 % | 182 681 | −1,3 % |

Avec le prorata, les plus grands écarts restent ceux du **6e (−22,5 %)**, du **5e (−20,3 %)**, du **18e (−13,5 %)**, du **14e (−13,0 %)** et du **4e (−12,4 %)**. 14 arrondissements sur 20 sont à moins de 7 % de la population officielle.

## Limites
1. **Habitants supposés répartis uniformément** : le prorata suppose que les habitants d'un carreau sont répartis de façon égale sur sa surface. Ce n'est pas toujours vrai : un carreau peut avoir ses immeubles d'un côté du périphérique et un parc de l'autre. Pour les carreaux de bord, une partie des habitants comptés dans Paris vit peut-être dans la commune voisine, et inversement.
2. **Écart restant avec la population officielle (−5,9 %)** : le changement de méthode ne le réduit presque pas. *Explications probables, non vérifiées* : les données Insee ne comptent que les ménages fiscaux, sans les personnes vivant en communauté (résidences étudiantes, foyers, maisons de retraite, casernes) ni les sans-domicile, ce qui serait cohérent avec les déficits du 5e et du 6e (Quartier latin), du 14e (Cité universitaire) et du 13e ; la population officielle comparée n'est pas forcément du même millésime que les données de 2021 ; enfin, les carreaux de bord mêlent des habitants de Paris et des communes voisines.
3. **Écarts propres à certains arrondissements** : le 8e reste au-dessus de la population officielle (+5,9 %), et le 1er passe au-dessus (+2,2 %). Ce sont de petits effectifs, sensibles à la répartition de quelques carreaux.
4. **Bois de Boulogne et de Vincennes** : ils sont inclus dans la surface du 16e (16,4 km²) et du 12e (16,3 km²), ce qui écrase leur densité (18e et 20e sur 20) alors que leurs quartiers habités sont denses.
5. **Contours de 2016** : le tracé des arrondissements vient d'un jeu de la Ville de Paris de mars 2016 ; les limites n'ont pas changé depuis.
6. **Description, pas analyse** : avec 20 arrondissements, ce tableau sert à décrire Paris et à illustrer le rapport ; les tests statistiques se font sur les carreaux de 200 m.
