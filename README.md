# Étude de l'implantation des kebabs à Paris

Projet de statistique appliquée (SAE, BUT Science des données, IUT de Perpignan) : comment expliquer la répartition spatiale des kebabs à Paris, et la proximité d'une grande gare joue-t-elle un rôle ?

**État : étapes 1 (données) et 2 (exploration spatiale) faites ; contrôle manuel des fusions incertaines à faire. Dépôt privé.**

## Arborescence

```
Etape 1/                    cadrage et données
  perimettre/               choix du périmètre d'analyse (grille de 200 m)
  diagramme de gantt/       planning prévisionnel
  donnee/
    donnee/                 une source par dossier
      base kebab_oms/       kebabs OpenStreetMap
      base_kebab_frite/     fiches du site kebab-frites.com
      gare/                 gares de voyageurs SNCF
      insee/                données carroyées Insee (carreaux de 200 m)
      arrondissements/      contours des 20 arrondissements et tableau par arrondissement
        donnee brute/       fichier téléchargé tel quel + script de collecte (+ limites de la collecte)
        donnee traiter/     1 csv propre + 1 script de nettoyage + limites (+ README des lignes retirées)
    donnee fusionner/       fusion OSM + kebab-frites : csv, script, limites
    controle_fusions/       contrôle manuel d'un échantillon de fusions incertaines
  visualisation/            carte interactive des carreaux Insee et des arrondissements (fichier .html)
Etape 2/                    exploration spatiale des kebabs
  carte points bruts/       carte brute des 776 kebabs (points)
  carte densite 200m/       kebabs par carreau de 200 m (776 et « pire cas » 866) et carte de densité
  constats descriptifs/     rive droite/gauche, arrondissements extrêmes, axes de concentration
rapport/                    rapport Quarto (20 pages maximum), voir rapport/README.md
```

## Ordre de traitement
1. **Brut** : chaque `donnee brute` contient le fichier reçu, jamais modifié, et le script qui l'a téléchargé.
2. **Traité** : chaque script de `donnee traiter` repart du brut et refait tout le nettoyage.
3. **Fusion** : `donnee fusionner/script_fusion.py` relie les kebabs OSM et kebab-frites.
4. **Contrôle** : `controle_fusions/` tire 30 fusions incertaines à vérifier à la main.

Tous les scripts sont en Python, sans bibliothèque à installer, avec des chemins relatifs.

## Chiffres (vérifiés dans les fichiers)

| Fichier | Lignes |
|---|---|
| `osmap_kebabs_brut.json` (OSM, brut) | 351 lieux |
| `kebabs_osm_propre.csv` (OSM, propre) | 338 lieux (13 exclus, voir son README) |
| `kebabfrites_brut.csv` (kebab-frites, brut) | 638 fiches |
| `kebabfrites_propre.csv` (kebab-frites, propre et géocodé) | 632 fiches (1 hors de Paris, 5 mal localisées) |
| `gares_france_brut.csv` (SNCF, brut) | 2 792 gares |
| `gares_paris_propre.csv` (SNCF, propre) | 27 gares de Paris, dont 7 grandes gares |
| `Filosofi2021_carreaux_200m_csv.zip` (Insee, brut) | 2 298 582 carreaux en France métropolitaine (non versionné, voir plus bas) |
| `carreaux_paris_200m.csv` (Insee, propre) | 2 170 carreaux touchant Paris (248 à cheval sur une commune voisine), 2 055 150 habitants |
| `arrondissements_paris_propre.csv` (arrondissements) | 20 arrondissements ; habitants des carreaux répartis au prorata de la surface : 1 979 858 (−5,9 % par rapport à la population légale) |
| `kebabs_fusion.csv` (fusion) | **776 kebabs** : 194 dans les deux sources, 144 seulement OSM, 438 seulement kebab-frites |

Parmi les 194 fusions, **90 sont incertaines** (noms différents, à moins de 15 m) et sont en cours de contrôle manuel sur un échantillon de 30 (`controle_fusions/`).

## Sources et licences
- **OpenStreetMap** (API Overpass) : © les contributeurs d'OpenStreetMap, licence ODbL.
- **SNCF Open Data**, jeu « Gares de voyageurs » (SNCF Gares & Connexions) : licence ODbL.
- **Insee, Filosofi 2021**, données au carreau de 200 m (publiées le 12/02/2026) : Licence Ouverte (Etalab). Le zip brut (92 Mo) n'est pas dans le dépôt : il est retéléchargeable avec `script_collecte_insee.py`.
- **Ville de Paris, Paris Open Data**, jeu « Arrondissements » (version 2016) : licence ODbL.
- **Plan IGN** (IGN Géoplateforme) : fond de la carte interactive, Licence Ouverte.
- **Base Adresse Nationale** (api-adresse.data.gouv.fr) : géocodage des adresses de kebab-frites, Licence Ouverte (Etalab).
- **kebab-frites.com** : données relevées le 4 novembre 2026, **à usage pédagogique uniquement**. Les conditions du site interdisent la redistribution : les pages HTML d'origine (`page html/`) ne sont pas publiées (voir `.gitignore`), et ce dépôt doit rester privé tant que ce point n'est pas réglé.
