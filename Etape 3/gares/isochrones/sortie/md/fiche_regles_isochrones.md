# Fiche des règles : isochrones autour des grandes gares

Règles fixées le 21/11/2026, **avant tout calcul**, et validées par SILUE Soualio (a : 7 grandes gares ; b : 4 et 10 minutes ; c : vitesse du service IGN ; d : dossier `Etape 3/gares/isochrones`).

## Question
Quelle zone peut-on atteindre **à pied, en suivant les rues**, depuis chaque grande gare, et combien de kebabs s'y trouvent ? Les résultats sont-ils proches de ceux des cercles à vol d'oiseau (300 m et 800 m) de l'étape 3 ?

## Données
- **Gares** : les 7 grandes gares de `Etape 1/donnee/donnee/gare/donnee traiter/gares_paris_propre.csv` (grande_gare = 1), point de départ = coordonnées SNCF de la gare.
- **Isochrones** : service de calcul d'isochrones de la Géoplateforme de l'IGN (`data.geopf.fr/navigation/isochrone`), ressource `bdtopo-valhalla` (réseau BD TOPO), profil **piéton**, sens **départ de la gare**, coût en **temps**. Gratuit, sans clé. Seules les coordonnées publiques des gares sont envoyées.
- Les réponses brutes sont gardées telles quelles (`donnee/donnee brute`), avec le script qui les télécharge et la date.
- **Kebabs** : les 776 kebabs de la base fusionnée (`Etape 1/donnee/donnee fusionner/kebabs_fusion.csv`).

## Temps de marche
- **4 minutes** et **10 minutes**, qui correspondent aux tranches de 300 m et 800 m de l'étape 3 (environ 4 et 10 minutes à pied).
- Vitesse de marche : celle du service IGN (non modifiée), relevée et écrite dans la note des résultats.

## Comptages
- Pour chaque gare : nombre de kebabs à moins de 4 minutes et à moins de 10 minutes, surface de chaque zone (km²) et densité (kebabs par km²).
- Pour l'ensemble des 7 gares, zones réunies (un kebab proche de deux gares n'est compté qu'une fois) : moins de 4 minutes, de 4 à 10 minutes, plus de 10 minutes (reste de Paris), avec la densité de chaque zone.
- Comparaison avec les cercles à vol d'oiseau de 300 m et 800 m autour des mêmes gares, depuis la position de chaque kebab.
- Un kebab est « dans » une zone si son point est à l'intérieur du polygone renvoyé par l'IGN. Surfaces calculées en projection Lambert européenne (EPSG:3035) ; pour les zones réunies, par une grille de points de 10 m.

## Carte
- Carte interactive (fond Plan IGN, légende dépliable comme les autres cartes) : zones de 4 et 10 minutes, grandes gares, kebabs (couche à afficher), cercles de 300 m et 800 m pour comparaison (couche à afficher). Capture pour le rapport.

## Limites connues avant le calcul
- Le départ est un point unique par gare, alors qu'une grande gare a plusieurs sorties : les zones réelles sont un peu plus larges.
- Vitesse de marche moyenne, identique pour tous ; pas de temps d'attente aux feux ni de dénivelé particulier.
- Le réseau piéton de l'IGN peut ignorer des passages (galeries, cours) ou en compter de fermés.
- Comme à l'étape 3 : lien n'est pas cause, et le métro n'est pas pris en compte.
