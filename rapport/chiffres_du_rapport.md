# Chiffres du rapport (source : fichiers du dépôt)

| Chiffre | Valeur | Source |
|---|---|---|
| Lieux OSM bruts | 351 | Etape 1/donnee/donnee/base kebab_oms/donnee brute |
| Lieux OSM exclus | 13 (3 doublons, 1 coiffeur, 2 kebab pas spécialité, 4 libanais/shawarma, 3 sans motif documenté) | README.md de donnee traiter OSM |
| Lieux OSM propres | 338 (3 sans nom, 190 sans rue) | limites_nettoyage_osm.md |
| Fiches kebab-frites brutes | 638 | kebabfrites_brut.csv |
| Fiches retirées | 1 hors Paris (Sevran) + 5 sous le seuil de score | README.md de donnee traiter kebab-frites |
| Fiches kebab-frites propres | 632 (592 au numéro, 40 à la rue, 15 sans numéro ; 365 avec avis, 267 sans) | limites_nettoyage_kebab_frites.md |
| Gares de Paris | 27 dont 7 grandes gares | limites_nettoyage_gares.md |
| Fusion | 776 kebabs : 194 dans les deux (104 sûrs + 90 incertains), 144 OSM seul, 438 kebab-frites seul | limites_fusion.md |
| Carreaux Insee bruts (France métropolitaine) | 2 298 582 | Etape 1/donnee/donnee/insee/donnee brute (limites_collecte_insee.md) |
| Carreaux Insee de Paris | 2 170 (248 à cheval sur une commune voisine, 149 à valeurs estimées, 0 à population nulle) | limites_nettoyage_insee.md |
| Population des carreaux de Paris | 2 055 150 (dont 1 943 362 dans les carreaux entièrement parisiens) ; population officielle 2 103 778 (geo.api.gouv.fr), écart d'environ 2,3 % | limites_nettoyage_insee.md |
| Kebabs dans un carreau habité | 774 sur 776 | limites_nettoyage_insee.md |
| Arrondissements : population (prorata de la surface des carreaux) | 1 979 858 (règle du centre abandonnée : 1 972 998) ; écart à la population légale −5,9 % | limites_nettoyage_arrondissements.md |
| Arrondissements à moins de 7 % de la population légale | 14 sur 20 ; plus gros écarts : 6e −22,5 %, 5e −20,3 %, 18e −13,5 %, 14e −13,0 %, 4e −12,4 % | limites_nettoyage_arrondissements.md |
| Carreaux de bord (règle du centre) | 139 non rangés, 82 154 habitants | limites_nettoyage_arrondissements.md |
| Densité la plus forte / la plus faible | 11e 36 397 hab./km² / 12e 8 316 hab./km² (bois inclus) | arrondissements_paris_propre.csv |
| Kebabs hors des carreaux habités | 2 sur 776 (2 sur 866) | Etape 2/carte densite 200m (script_densite.py) |
| Carreaux sans kebab / concentration | 78,3 % des 2 170 carreaux sans kebab ; 10 % des carreaux = 67,2 % des kebabs (70,6 % sur 866) ; maximum 8 (11 sur 866) | Etape 2/constats descriptifs/constats_etape2.md |
| Rive droite / rive gauche | 573 / 203 kebabs ; 7,6 / 6,8 par km² ; 4,2 / 3,3 pour 10 000 hab. | constats_etape2.md |
| Arrondissements extrêmes | nombre : 18e (82), 10e (79), 19e (66) ; par km² : 10e, 2e, 9e ; pour 10 000 hab. : 1er, 2e, 5e ; 7e parmi les 3 derniers partout | kebabs_par_arrondissement.csv |
| Axes de concentration | rue du Faubourg Saint-Denis 16 ; avenue de Clichy, rue du Faubourg du Temple, rue Saint-Denis 13 (sur 692 kebabs avec adresse) | constats_etape2.md |
| Contrôle des 90 fusions incertaines | EN COURS | Etape 1/donnee/controle_fusions |

*Valeurs à recontrôler dans les fichiers avant tout rendu.*
