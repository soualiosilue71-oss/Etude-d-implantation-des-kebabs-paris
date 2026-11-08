# Limites du nettoyage : kebabs OpenStreetMap (Paris)

*Fichier produit : `kebabs_osm_propre.csv` (338 lieux, 13 colonnes), par `script_nettoyage_osm.py`, à partir de `../donnee brute/osmap_kebabs_brut.json` (351 lieux, non modifié). Base OSM du 2 novembre 2026 (16 h 47 UTC), interrogée avec l'API Overpass. Données sous licence ODbL.*

## Ce qui a été fait
1. Chaque lieu du JSON devient une ligne : identifiant OSM, nom, cuisine, type de lieu, adresse (numéro, rue, code postal), coordonnées, date de vérification sur OSM, numéro SIRET. Pour le seul polygone (way), on prend son centre.
2. Les adresses viennent des étiquettes `addr:*`, sinon des étiquettes `contact:*`. Rien n'est inventé et aucune adresse n'est géocodée.
3. Les espaces en trop sont retirés ; une rue écrite tout en minuscules reçoit une majuscule au début.
4. `sans_nom` = 1 pour les 3 lieux sans nom.
5. **13 lieux sont exclus** (3 doublons, 1 salon de coiffure, 1 crêperie, 1 restaurant italien, 4 restaurants libanais ou de shawarma, 3 lieux sans motif documenté) : il reste 338 lieux. La liste et les motifs sont dans `README.md`.
6. `doublon_possible` = 1 pour 1 lieu qui porte le même nom qu'un autre lieu situé à moins de 50 m : le second *Maison de Gyros* (40 m), signalé mais pas exclu.

## Limites
1. **Carte collaborative** : OSM est rempli par des bénévoles. Un kebab existe dans la base seulement si quelqu'un l'a ajouté ; un kebab fermé peut y rester tant que personne ne l'a retiré. Seuls 183 lieux sur 338 ont une date de vérification (`check_date`), dont 101 vérifiés en 2026 et 16 avant 2024.
2. **Couverture inégale** : la précision de la carte dépend de l'activité des contributeurs dans chaque quartier. Une zone peu cartographiée peut sembler avoir moins de kebabs qu'en réalité.
3. **Définition de « kebab »** : un lieu est retenu si son étiquette `cuisine` contient kebab, kebap, doner, döner, shawarma ou gyros. Un kebab mal étiqueté (par exemple seulement `cuisine=turkish` ou `burger`) nous échappe. À l'inverse, après exclusion, 28 lieux ont encore une autre cuisine principale (burger, pizza, sandwich…) : le kebab n'est que l'une de leurs cuisines, et ils sont gardés.
4. **Lieux qui ne sont pas des kebabs** : le brut contenait un salon de coiffure (2A Barber), une crêperie, un restaurant italien et 4 restaurants libanais ou de shawarma, ainsi que 3 doublons (même nom, à moins de 10 m). Ils sont exclus, mais d'autres lieux mal étiquetés peuvent rester.
5. **Règle d'exclusion décidée après avoir vu les données** : la liste des 13 a été établie à la main en lisant le fichier, pas avec une règle fixée à l'avance. Pour 3 d'entre eux (Café Bangla, Atelier du Veau, O' Portes d'Italie), le motif de l'ancien nettoyage n'est pas documenté : ils sont exclus sur décision de l'utilisateur, ce qui peut retirer de vrais kebabs (O' Portes d'Italie est à 3 m de la fiche kebab-frites *Royal Express*). Le doublon possible *Maison de Gyros* (deux lieux à 40 m) n'est pas exclu.
6. **Noms incomplets** : 3 lieux n'ont pas de nom. Ils ne peuvent pas être reliés à kebab-frites par le nom, seulement par la distance.
7. **Adresses très incomplètes** : 190 lieux sur 338 n'ont pas de rue, seuls 145 ont un numéro et une rue, et 120 ont un code postal. Les coordonnées, elles, sont présentes pour tous les lieux : la position vient de la carte, pas de l'adresse.
8. **Type de lieu manquant** : 3 lieux (Expo Food, Le soleil d'Anatolie, Graiky) n'ont pas d'étiquette `amenity`. Il peut s'agir de lieux mal décrits ou fermés.
9. **Pas d'avis ni de note** : OSM ne donne aucune information sur la fréquentation ou la qualité. Ces informations viennent seulement de kebab-frites.
10. **Photographie datée** : les données sont celles du 2 novembre 2026. Relancer la récolte plus tard donnera un résultat différent, car la carte change en permanence.
