# Contrôle des fusions incertaines : pourquoi et comment

## 1. Le problème
La fusion des deux sources (`../donnee fusionner/kebabs_fusion.csv`, 776 kebabs) relie un lieu OpenStreetMap et une fiche kebab-frites quand ils semblent désigner le même établissement. Sur les 194 kebabs présents dans les deux sources :
- **104 fusions sont sûres** : les noms se ressemblent et les deux points sont à moins de 50 m ;
- **90 fusions sont incertaines** : les deux points sont à moins de 15 m, mais **les noms sont différents** (par exemple *Turkuaz* et *Nazar*, à 2,1 m).

Une fusion incertaine peut être :
- **juste** : c'est le même local, qui a changé de nom entre les deux sources, ou dont le nom est mal saisi ;
- **fausse** : ce sont deux commerces voisins (deux kebabs côte à côte, ou un kebab à côté d'un autre restaurant).

## 2. Pourquoi c'est important pour l'étude
Les 90 fusions incertaines représentent près de la moitié des fusions. Une fusion fausse a deux conséquences :
- **Le nombre de kebabs est faussé** : deux commerces réels sont comptés comme un seul. Si beaucoup de fusions sont fausses, on sous-estime le nombre de kebabs, surtout dans les rues commerçantes où les commerces sont serrés (souvent près des gares). Cela touche directement **H3** (les kebabs sont-ils plus nombreux près des gares ?) et le comptage par carreau de 200 m.
- **La note est attribuée au mauvais lieu** : la note et les avis de kebab-frites sont rattachés au lieu OSM. Si ce n'est pas le même commerce, la note est mal placée. Cela touche **H5** (les kebabs proches des gares sont-ils moins bien notés ?).

Le contrôle sert donc à **vérifier que la règle des 15 m ne fausse pas les comptages et les notes**, et à la corriger si besoin.

## 3. Pourquoi un échantillon et pas les 90
*Les fichiers du contrôle (script de tirage, échantillon à remplir et mode d'emploi) sont dans ce dossier.*

Contrôler une fusion à la main demande de chercher le commerce sur une carte, de regarder les photos et les avis : quelques minutes par fusion. Un échantillon permet d'estimer la part de fusions justes sans tout contrôler.

- **Taille : 30 fusions sur 90 (un tiers).** C'est assez pour estimer la proportion de fusions justes avec une précision d'environ ± 12 points (intervalle de confiance à 95 %, si environ 80 % des fusions sont justes, en tenant compte du fait qu'on tire 30 fusions sur seulement 90). C'est suffisant pour choisir entre les trois décisions ci-dessous, pas pour une estimation fine.
- **Tirage au hasard** : chaque fusion incertaine a la même chance d'être tirée. On évite ainsi de choisir, même sans le vouloir, les cas les plus faciles ou les plus douteux.
- **Graine fixe (2026)** : le tirage est reproductible. Relancer `script_echantillon.py` redonne exactement les mêmes 30 fusions, ce qui permet à n'importe qui de vérifier le travail.
- **Seulement les fusions incertaines** : les 104 fusions par le nom sont jugées fiables (noms ressemblants et distance médiane de 4,1 m), et les kebabs présents dans une seule source ne sont pas concernés par la fusion.

## 4. La règle de décision, fixée avant le contrôle
On compte les verdicts « meme_local » parmi les 30 :

| Résultat | Décision | Raison |
|---|---|---|
| **24 ou plus** (au moins 80 %) | On garde le seuil de 15 m | La règle se trompe rarement ; les quelques erreurs ne changent presque pas les comptages |
| **17 ou moins** (moins de 60 %) | On resserre le seuil à 5 m et on refait la fusion | La règle se trompe trop souvent ; à moins de 5 m, deux points correspondent presque toujours au même local |
| **Entre 18 et 23** | On contrôle les 90 fusions une par une | Le résultat ne permet pas de trancher ; il faut tout vérifier |

Cette règle est écrite **avant** de remplir les verdicts, pour ne pas être tenté de choisir le seuil qui arrange les résultats. Elle ne doit pas être modifiée après le contrôle. Un verdict « incertain » ne compte pas comme « meme_local » : en cas de doute, on considère que la règle n'a pas prouvé qu'elle avait raison.

## 5. Limites du contrôle
- **Contrôle fait aujourd'hui, données de début novembre 2026** : Google Maps montre l'état actuel. Un commerce peut avoir changé de nom ou fermé entre la collecte et le contrôle.
- **Jugement humain** : le verdict dépend de ce que l'on trouve en ligne (photos, avis, Street View parfois ancien). Le commentaire doit noter ce qui a permis de décider.
- **Peu de cas entre 10 et 15 m** : l'échantillon ne contient qu'1 fusion entre 10 et 15 m (contre 6 sur les 90), alors que c'est la tranche la plus douteuse. Le contrôle juge donc surtout les fusions à moins de 10 m. Un tirage par tranches de distance corrigerait ce point, à décider avant de remplir les verdicts.
- **Précision limitée** : avec 30 fusions, l'estimation a une marge d'environ ± 12 points. Un résultat proche des seuils (24 ou 17) doit être interprété avec prudence.

## 6. À quoi servira le résultat
- **Pour la base de données** : garder, resserrer ou corriger à la main les 90 fusions incertaines, puis figer `kebabs_fusion.csv`, qui servira à toutes les analyses.
- **Pour le rapport** : la part de fusions justes (par exemple « 26 fusions sur 30 contrôlées désignent le même local ») justifie la qualité de la fusion. Elle s'écrit dans la partie méthode, avec la règle de décision et ses limites.
- **Pour les hypothèses** : si les fusions sont fiables, le nombre de kebabs par carreau (H3) et les notes rattachées aux lieux (H5) peuvent être utilisés sans correction.
