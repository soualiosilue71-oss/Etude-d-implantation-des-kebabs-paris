# Limites de la collecte : données carroyées de l'Insee (carreaux de 200 m)

*Fichier concerné : `Filosofi2021_carreaux_200m_csv.zip` (91 614 618 octets), téléchargé le 8 novembre 2026 par `script_collecte_insee.py` depuis la page officielle de l'Insee « Données au carreau de 200m (y compris données imputées) », publiée le 12 février 2026 (millésime 2021). URL, date, taille et empreinte SHA-256 dans `source.txt`. Licence Ouverte (Etalab).*

## Ce que contient le fichier
Le zip contient 3 fichiers CSV (séparateur « , ») :

| Fichier | Zone | Lignes (carreaux) |
|---|---|---|
| `carreaux_200m_met.csv` | France métropolitaine | 2 298 582 |
| `carreaux_200m_mart.csv` | Martinique | 11 222 |
| `carreaux_200m_reun.csv` | La Réunion | 14 773 |

Chaque ligne est un carreau habité de 200 m de côté, avec 34 colonnes :
- **identifiants** : `idcar_200m` (carreau de 200 m), `idcar_1km`, `idcar_nat` (carreaux englobants), `lcog_geo` (code(s) Insee de la ou des communes du carreau) ;
- **indicateurs d'imputation** : `i_est_200`, `i_est_1km` ;
- **population et ménages** : `ind` (habitants), `men` (ménages), `men_pauv` (ménages pauvres), `men_1ind`, `men_5ind`, `men_prop` (propriétaires), `men_fmp` (familles monoparentales), `men_surf` (surface des logements), `men_coll` (logements collectifs), `men_mais` (maisons) ;
- **revenus** : `ind_snv` (somme des niveaux de vie des habitants) ;
- **logements** : `log_av45`, `log_45_70`, `log_70_90`, `log_ap90` (date de construction), `log_inc` (date inconnue), `log_soc` (logements sociaux) ;
- **âge** : `ind_0_3`, `ind_4_5`, `ind_6_10`, `ind_11_17`, `ind_18_24`, `ind_25_39`, `ind_40_54`, `ind_55_64`, `ind_65_79`, `ind_80p`, `ind_inc` (âge inconnu).

Pour Paris : **2 170 carreaux** ont au moins une commune parisienne (codes 75101 à 75120) dans `lcog_geo`.

## Limites
1. **Millésime 2021** : les revenus et la population sont ceux de 2021, alors que les kebabs ont été relevés en novembre 2026. Le décalage de cinq ans est inévitable : c'est la version la plus récente publiée par l'Insee.
2. **Seulement les carreaux habités** : un carreau sans ménage fiscal (parc, gare, zone de bureaux, Seine) n'apparaît pas dans le fichier. L'absence d'un carreau signifie « pas d'habitant », pas une donnée manquante.
3. **Secret statistique et valeurs imputées** : pour protéger la vie privée, l'Insee estime les valeurs des carreaux trop peu peuplés. Les carreaux concernés sont signalés par `i_est_200` = 1 (1 809 025 carreaux sur 2 298 582 en France métropolitaine, 149 des 2 170 carreaux touchant Paris). Leurs valeurs sont des estimations, souvent non entières (1 020 carreaux parisiens ont un nombre d'habitants non entier).
4. **Carreaux à cheval sur plusieurs communes** : 595 des 2 170 carreaux touchant Paris ont plusieurs codes de commune. Pour la plupart, il s'agit de deux arrondissements parisiens ; 248 touchent aussi une commune hors de Paris (par exemple `75112,94069`, entre le 12e arrondissement et Saint-Mandé). Le fichier ne dit pas quelle part du carreau est dans chaque commune.
5. **Revenus fiscaux, pas revenus réels** : les données viennent des déclarations fiscales (Filosofi). Les personnes sans domicile, en communauté (foyers, résidences étudiantes) ou non déclarées ne sont pas comptées.
6. **Projection et coordonnées** : la position d'un carreau n'est donnée que par son identifiant, en projection européenne LAEA (EPSG:3035), par exemple `CRS3035RES200mN2884400E3767200` (coin sud-ouest à 2 884 400 m au nord et 3 767 200 m à l'est). Il faudra la convertir en longitude et latitude pour la croiser avec les kebabs.
7. **Fichier volumineux** : le zip pèse environ 92 Mo et le fichier métropolitain décompressé 468 Mo. Il dépasse la taille conseillée par GitHub (50 Mo) et ne doit pas y être envoyé : `script_collecte_insee.py` permet de le retélécharger.
8. **Dépend de la version publiée** : l'Insee peut corriger ou remplacer le fichier. L'empreinte SHA-256 de `source.txt` permet de vérifier qu'on utilise bien la même version.
