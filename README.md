# Étude de l'implantation des kebabs à Paris

Projet de statistique appliquée (SAE, BUT Science des données, IUT de Perpignan) : comment expliquer la répartition spatiale des kebabs à Paris ?

**État : étape 1 (collecte) en cours de finalisation. Dépôt privé, en construction.**

## Contenu

```
data/brutes/   données téléchargées telles quelles, jamais modifiées
scripts/       scripts qui produisent les données brutes
perimetre/     choix du périmètre d'analyse
gantt/         diagramme de Gantt prévisionnel
```

## Données brutes

| Fichiers | Source | Contenu |
|---|---|---|
| `osmap_kebabs_brut.csv` / `.json` | OpenStreetMap (API Overpass), licence ODbL | 351 lieux évoquant le kebab, avec coordonnées |
| `kebabfrites_brut.csv` | kebab-frites.com | 638 fiches parisiennes : adresse, note, avis (pas de coordonnées) |
| `gares_france_brut.csv` | SNCF Open Data, licence ODbL | 2 792 gares de voyageurs en France |
| `gares_brut.csv` / `.json` | OpenStreetMap (API Overpass) | 301 stations de Paris (surtout du métro) |

Le HTML brut des fiches de kebab-frites n'est pas publié, car les conditions d'utilisation du site limitent la réutilisation de ses données. Ce dépôt est privé ; il faudra revoir ce point avant toute publication.

## Données traitées

Retirées du dépôt pour l'instant (nettoyage, géocodage, fusion et contrôle manuel en cours). Elles seront de nouveau ajoutées dans `data/traitees/` une fois le contrôle terminé.
