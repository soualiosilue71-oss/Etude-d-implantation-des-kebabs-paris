# Limites du nettoyage : gares de voyageurs à Paris

*Fichier produit : `gares_paris_propre.csv` (27 gares, 9 colonnes), par `script_nettoyage_gares.py`, à partir de `../donnee brute/gares_france_brut.csv` (2 792 gares, non modifié).*

## Ce qui a été fait
1. On garde les gares dont le code Insee est celui d'un arrondissement de Paris (75101 à 75120) : **27 gares**, réparties dans 11 arrondissements sur 20.
2. La position (« lat, lon ») est séparée en deux colonnes `lat` et `lon`, et l'arrondissement est déduit du code Insee.
3. `grande_gare` = 1 pour les **7 grandes gares**, avec une liste **fixée à l'avance**, avant toute analyse des kebabs : Gare du Nord, Gare de l'Est, Gare de Lyon, Gare d'Austerlitz, Gare Montparnasse, Gare Saint-Lazare, Gare de Bercy. Elles sont repérées par leur nom exact dans le fichier SNCF (« Paris Gare du Nord », « Paris Est », « Paris Gare de Lyon », « Paris Austerlitz », « Paris Montparnasse », « Paris Saint-Lazare », « Paris Bercy Bourgogne - Pays d'Auvergne »). Les 7 sont toutes trouvées, et ce sont exactement les 7 gares de Paris classées en catégorie A (intérêt national) par la SNCF.
4. Contrôles : chaque gare n'apparaît qu'une fois (0 doublon) et aucune grande gare ne manque.

## Limites
1. **Pas de trafic dans ce fichier** : `grande_gare` est un repère fixé à l'avance, pas une mesure. Le nombre de voyageurs de chaque gare n'est pas dans ce fichier ; pour tester l'effet de la fréquentation, il faudrait ajouter le jeu SNCF « Fréquentation en gares ».
2. **Seulement les gares SNCF** : les 27 gares ne comprennent ni les stations de métro ni les gares RER gérées seulement par la RATP. Une étude des flux de voyageurs à Paris resterait donc très incomplète avec ce seul fichier.
3. **Couverture inégale** : 9 arrondissements n'ont aucune gare SNCF : 1er, 2e, 3e, 4e, 6e, 11e, 14e, 19e et 20e. La distance d'un kebab à la gare la plus proche y sera forcément grande.
4. **Gares secondaires** : les 20 autres gares sont de simples arrêts de RER C, RER E ou de Transilien (par exemple Avenue Foch, Javel, Rosa Parks). Elles sont gardées, mais elles ont un poids très différent des grandes gares.
5. **Gares voisines séparées** : deux gares proches sont parfois listées à part (Paris Saint-Lazare et Haussmann Saint-Lazare, Paris Est et Magenta, Neuilly - Porte Maillot et Neuilly Porte Maillot RER E). Seule la gare principale est marquée comme grande gare ; un kebab proche de Haussmann Saint-Lazare n'est donc pas compté comme proche d'une grande gare s'il est plus près de cette gare que de Paris Saint-Lazare.
6. **Plusieurs codes UIC par gare** : 4 grandes gares regroupent 2 ou 3 codes UIC (Paris Austerlitz, Paris Gare de Lyon, Paris Gare du Nord, Paris Montparnasse). Ils sont gardés tels quels dans `codes_uic`, et l'identifiant unique de la ligne est `id_gare`.
7. **Un point par gare** : une grande gare est un bâtiment étendu, avec plusieurs entrées, mais elle est représentée par un seul point. Les distances aux kebabs sont donc approximatives de quelques dizaines de mètres.
