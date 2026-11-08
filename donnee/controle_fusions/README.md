# Contrôle manuel d'un échantillon de fusions incertaines

## Objectif
La fusion OSM + kebab-frites (`../donnee fusionner/kebabs_fusion.csv`) contient **90 fusions incertaines** (règle `distance_15m`) : un lieu OSM et une fiche kebab-frites à moins de 15 m l'un de l'autre, mais avec des **noms différents**. Il peut s'agir du même local (changement de nom, nom mal saisi) ou de deux commerces voisins. Ce contrôle sert à vérifier si le seuil de 15 m est raisonnable.

## Échantillon
`script_echantillon.py` tire au hasard **30 fusions sur les 90**, avec une graine fixe (**2026**, écrite dans le script). Relancer le script redonne exactement le même échantillon. Le fichier de fusion n'est pas modifié.

## Critère de décision (fixé AVANT le contrôle)
On compte les verdicts « meme_local » parmi les 30 fusions :
- **au moins 80 % (24 ou plus)** : on garde le seuil de 15 m ;
- **moins de 60 % (17 ou moins)** : on resserre le seuil à 5 m ;
- **entre les deux (18 à 23)** : on contrôle les 90 fusions une par une.

Les verdicts « incertain » ne comptent pas comme « meme_local ». Ce critère ne doit pas être modifié après avoir vu les résultats.

## Comment remplir `echantillon_fusions.csv`
1. Ouvrir le fichier dans Excel (séparateur « ; »).
2. Pour chaque ligne, cliquer sur `lien_carte` : Google Maps s'ouvre à la position du kebab. Regarder le nom du commerce à cette adresse (fiche Google, photos, Street View, avis récents).
3. Écrire dans la colonne `verdict` l'une de ces 3 valeurs, sans accent :
   - `meme_local` : les deux noms (`nom_osm` et `nom_kf`) désignent le même commerce (par exemple un ancien et un nouveau nom) ;
   - `deux_commerces` : ce sont deux commerces différents, voisins ;
   - `incertain` : impossible de trancher.
4. Noter dans `commentaire` ce qui a permis de décider (par exemple « Google : ancien nom Alaçati, devenu Art kebab en 2024 »).
5. Enregistrer le fichier en CSV (séparateur « ; »), sans changer les autres colonnes.

Attention : relancer `script_echantillon.py` réécrit `echantillon_fusions.csv` et **efface les verdicts saisis**. Une fois le contrôle commencé, ne plus relancer le script.
