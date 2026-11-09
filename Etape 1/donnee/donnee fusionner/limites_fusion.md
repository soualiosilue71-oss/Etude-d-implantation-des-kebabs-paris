# Limites de la fusion : OpenStreetMap + kebab-frites.com (Paris)

*Fichier produit : `kebabs_fusion.csv` (776 kebabs, 21 colonnes), par `script_fusion.py`, à partir de `../donnee/base kebab_oms/donnee traiter/kebabs_osm_propre.csv` (338 lieux) et `../donnee/base_kebab_frite/donnee traiter/kebabfrites_propre.csv` (632 fiches), non modifiés. Le script a été lancé deux fois : le fichier produit est identique.*

## Règles de fusion (fixées avant de regarder les résultats)
Les noms sont comparés après normalisation (minuscules, sans accents ni ponctuation, sans mots généraux comme kebab, restaurant, snack, grill, le, la, chez…), avec une similarité `difflib` d'au moins **0,8** (`SEUIL_NOM`). Les distances sont calculées avec la formule de haversine (sphère de rayon 6 371 km).

1. **« nom »** : noms ressemblants et distance de moins de **50 m** → fusion sûre.
2. **« distance_15m »** : noms différents mais distance de moins de **15 m** → fusion incertaine (`fusion_incertaine` = 1).
3. **« nom_rue »** : noms ressemblants, même rue (le lieu OSM doit avoir une rue ; similarité des noms de rue d'au moins **0,9**) et distance de moins de **200 m** → fusion incertaine.
4. Une fiche kebab-frites sans position précise (`precis` = 0) ne fusionne que par le nom (règles 1 et 3), jamais par la seule distance.
5. Appariement **1 à 1** : chaque lieu n'est utilisé qu'une fois ; les règles sont appliquées dans l'ordre 1, 2, 3, et dans chaque règle les paires les plus proches passent d'abord.
6. Aucun doublon n'est retiré : ils sont signalés par `doublon_possible` = 1.

Pour un kebab fusionné, la position est celle de kebab-frites si elle est précise, sinon celle d'OSM (colonne `source_position`).

## Résultat
| | Nombre |
|---|---|
| Kebabs présents dans les deux sources (`les_deux`) | 194 |
| dont règle « nom » (fusion sûre) | 104 |
| dont règle « distance_15m » (fusion incertaine) | 90 |
| dont règle « nom_rue » (fusion incertaine) | 0 |
| Kebabs seulement dans OSM | 144 |
| Kebabs seulement dans kebab-frites | 438 |
| **Total** | **776** |

Contrôles : 0 égalité de distance dans l'appariement, 0 position hors de Paris. Pour les fusions par le nom, la distance médiane est de 4,1 m et la plus grande de 46,3 m.

## Limites
1. **Fusion par nom et distance imparfaite** : deux kebabs voisins peuvent être fusionnés à tort, et un même kebab peut rester en double. Les 90 fusions de la règle « distance_15m » réunissent des lieux dont les noms diffèrent (par exemple *Turkuaz* et *Nazar* à 2,1 m, *O'Mega Food* et *Restaurant Titanic* à 1,4 m) : il peut s'agir d'un changement de nom ou de deux commerces voisins.
2. **Contrôle manuel non fait** : les 90 fusions incertaines n'ont pas été vérifiées à la main. Elles sont repérables par `fusion_incertaine` = 1.
3. **Fusions probablement manquées** : 7 paires de noms ressemblants restent séparées, car elles ne remplissent aucune règle. Par exemple *Hot snack* / *Hot Snack* à 83 m et *Délices Saint-Marcel* / *Les Délices Saint-marcel* à 145 m, où le lieu OSM n'a pas de rue et la fiche kebab-frites n'est localisée qu'au milieu de la rue. Autres exemples : *Istanbul Grill* / *Istambul* à 188 m, et *Maison de Gyros* (deux lieux OSM) / *Maison du Gyros* et *MG Maison de Gyros* à environ 100 m. Le nombre de kebabs est donc peut-être un peu surestimé. Les règles n'ont pas été modifiées après coup pour les rattraper.
4. **Règle « nom_rue » inopérante** : elle n'a produit aucune fusion. 190 lieux OSM sur 338 n'ont pas de rue, ce qui la rend rarement applicable.
5. **Positions non précises** : 39 kebabs (venant seulement de kebab-frites) ne sont localisés qu'au milieu de la rue. Ils ne peuvent fusionner que par le nom, et leur position est trop imprécise pour un carreau de 200 m.
6. **Noms généraux ou absents** : beaucoup de noms se ressemblent (« Istanbul », « Bosphore », « Berliner »…) et 3 lieux OSM n'ont pas de nom. Retirer les mots généraux aide, mais peut aussi rapprocher deux commerces différents ou en éloigner deux identiques (*Berliner* et *Berliner Das Original* ne sont pas jugés ressemblants).
7. **Seuils arbitraires** : 0,8, 0,9, 15 m, 50 m et 200 m ont été fixés à l'avance, mais restent arbitraires. D'autres seuils donneraient un nombre de fusions un peu différent.
8. **Appariement 1 à 1** : un lieu ne peut être relié qu'à une seule fiche. Si une source contient un doublon, le second exemplaire reste seul.
9. **Doublons non traités** : 11 kebabs sont signalés comme doublons possibles (`doublon_possible` = 1) : les 5 adresses partagées de kebab-frites et le second *Maison de Gyros* d'OSM. Ils sont tous gardés.
10. **Notes seulement pour kebab-frites** : les 144 kebabs présents seulement dans OSM n'ont ni note ni avis. Une analyse des notes ne porte donc que sur les kebabs présents dans kebab-frites.
11. **Code postal incomplet** : pour les kebabs présents seulement dans OSM, le code postal n'est connu que s'il est saisi sur la carte (96 des 144 n'en ont pas). Pour compter par arrondissement, il vaudra mieux partir des coordonnées.
