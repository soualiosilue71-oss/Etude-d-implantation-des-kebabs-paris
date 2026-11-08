# Chiffres du rapport (source : fichiers du dépôt)

| Chiffre | Valeur | Source |
|---|---|---|
| Lieux OSM bruts | 351 | donnee/donnee/base kebab_oms/donnee brute |
| Lieux OSM exclus | 13 (3 doublons, 1 coiffeur, 2 kebab pas spécialité, 4 libanais/shawarma, 3 sans motif documenté) | README.md de donnee traiter OSM |
| Lieux OSM propres | 338 (3 sans nom, 190 sans rue) | limites_nettoyage_osm.md |
| Fiches kebab-frites brutes | 638 | kebabfrites_brut.csv |
| Fiches retirées | 1 hors Paris (Sevran) + 5 sous le seuil de score | README.md de donnee traiter kebab-frites |
| Fiches kebab-frites propres | 632 (592 au numéro, 40 à la rue, 15 sans numéro ; 365 avec avis, 267 sans) | limites_nettoyage_kebab_frites.md |
| Gares de Paris | 27 dont 7 grandes gares | limites_nettoyage_gares.md |
| Fusion | 776 kebabs : 194 dans les deux (104 sûrs + 90 incertains), 144 OSM seul, 438 kebab-frites seul | limites_fusion.md |
| Carreaux Insee bruts (France métropolitaine) | 2 298 582 | donnee/donnee/insee/donnee brute (limites_collecte_insee.md) |
| Carreaux Insee de Paris | 2 170 (248 à cheval sur une commune voisine, 149 à valeurs estimées, 0 à population nulle) | limites_nettoyage_insee.md |
| Population des carreaux de Paris | 2 055 150 (dont 1 943 362 dans les carreaux entièrement parisiens) ; population officielle 2 103 778 (geo.api.gouv.fr), écart d'environ 2,3 % | limites_nettoyage_insee.md |
| Kebabs dans un carreau habité | 774 sur 776 | limites_nettoyage_insee.md |
| Contrôle des 90 fusions incertaines | EN COURS | donnee/controle_fusions |

*Valeurs à recontrôler dans les fichiers avant tout rendu.*
