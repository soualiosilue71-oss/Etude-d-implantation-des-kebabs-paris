# Lieux OSM exclus du fichier propre

`kebabs_osm_propre.csv` contient **338 lieux** : les 351 lieux du brut (`../donnee brute/osmap_kebabs_brut.json`), moins les **13 lieux exclus** ci-dessous. L'exclusion est faite par `script_nettoyage_osm.py` (liste `A_EXCLURE`), sur décision de l'utilisateur du 8 novembre 2026.

## Les 13 lieux exclus

| Nom | id_osm | Adresse (selon OSM) | Motif |
|---|---|---|---|
| baba bey | node2917495127 | – | Doublon de *Baba Bey* (même nom, à 9 m) |
| Les délices d'amour | node9695226052 | – | Doublon de *Les délices d'amour* (même nom, à 10 m) |
| Baran | node9833263598 | – | Doublon de *Baran* (même nom, à 4 m) |
| 2A Barber | node7028008453 | 107 Rue Saint-Denis | Salon de coiffure (`shop=hairdresser`), pas un restaurant |
| Crêperie de Turenne | node3685624329 | – | Crêperie : le kebab n'est pas la cuisine principale |
| Bellissimo Piatto | node9434732111 | 103 bis Boulevard Bessières 75017 | Restaurant italien : le kebab n'est pas la cuisine principale |
| Qasti Sharwarma | node702534426 | – | Restaurant libanais (shawarma), pas un kebab |
| Shawar'mama | node13910783778 | 49 Rue de Montreuil 75011 | Restaurant libanais (shawarma), pas un kebab |
| Mezzencore | node14073432370 | – | Restaurant libanais (shawarma), pas un kebab |
| Broche | node13048241365 | 49 Passage des Panoramas | Shawarma et falafel, pas un kebab |
| Café Bangla | node5183064775 | 140 Rue du Faubourg Saint-Denis 75010 | Motif non documenté dans l'ancien nettoyage ; exclu sur décision de l'utilisateur le 8 novembre 2026, après constat de l'absence de justification retrouvée ; à confirmer ou revoir lors du contrôle à la main |
| Atelier Du Veau | node5619872223 | 11 Rue Danielle Casanova 75001 | Motif non documenté dans l'ancien nettoyage ; exclu sur décision de l'utilisateur le 8 novembre 2026, après constat de l'absence de justification retrouvée ; à confirmer ou revoir lors du contrôle à la main |
| O' Portes D'Italie | node12118282237 | – | Motif non documenté dans l'ancien nettoyage ; exclu sur décision de l'utilisateur le 8 novembre 2026, après constat de l'absence de justification retrouvée ; à confirmer ou revoir lors du contrôle à la main |

Pour les 3 doublons, seul le second lieu est retiré : le premier (même nom) reste dans le fichier propre.

## À déclarer dans le rapport
- **Exclusions décidées après avoir vu les données** : la liste a été établie en lisant le fichier, pas avec une règle fixée à l'avance.
- **3 exclusions sans justification** (Café Bangla, Atelier Du Veau, O' Portes D'Italie) : ce sont des fast-foods étiquetés `cuisine=kebab` sur OSM. Leur exclusion peut retirer de vrais kebabs.

## Points à revoir
- **O' Portes D'Italie** est situé à 3 m de *Royal Express* (21 rue Berthollet, 5e), une fiche de kebab-frites. Il s'agit probablement du même local sous un ancien nom. En l'excluant, on risque de perdre un vrai kebab qui aurait été relié à *Royal Express* par la fusion : à revoir avant la fusion.
- **Atelier Du Veau** est à 31 m de *Berliner Das Original* (10 rue Gomboust, kebab-frites) : à vérifier de la même façon.
- **Maison de Gyros** apparaît deux fois à 40 m d'écart. Le second lieu (node2575207516) **n'est pas exclu** : il est seulement signalé par `doublon_possible` = 1.
