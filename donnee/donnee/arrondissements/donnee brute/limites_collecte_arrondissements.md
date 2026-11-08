# Limites de la collecte : arrondissements de Paris

*Fichiers concernés : `arrondissements_brut.geojson` (20 arrondissements, 202 223 octets), jeu « Arrondissements » de Paris Open Data (Direction de l'Urbanisme, Ville de Paris), licence ODbL, version mise à jour le 4 mars 2016 ; et `populations_officielles_brut.json` (20 arrondissements), API officielle des communes (geo.api.gouv.fr). Les deux ont été téléchargés le 8 novembre 2026 par `script_collecte_arrondissements.py`. URL, date et empreintes SHA-256 dans `source.txt`.*

## Ce que contiennent les fichiers
- `arrondissements_brut.geojson` : le contour de chaque arrondissement (polygone en longitude/latitude), avec son numéro (`c_ar`), son code Insee (`c_arinsee`, 75101 à 75120), son nom officiel (`l_aroff`), sa surface (`surface`, en m²) et son périmètre. Les 20 surfaces font 105,37 km² au total.
- `populations_officielles_brut.json` : la population de chaque arrondissement selon la dernière population légale publiée (2 103 778 habitants pour tout Paris).

## Limites
1. **Contours de 2016** : le jeu n'a pas été mis à jour depuis le 4 mars 2016. Les limites des arrondissements n'ont pas changé depuis, mais le tracé reste celui de cette date.
2. **Bois inclus** : le 12e contient le bois de Vincennes et le 16e le bois de Boulogne. Ces deux arrondissements font chacun plus de 16 km², dont une grande partie sans habitant.
3. **Population officielle d'un autre millésime** : l'API donne la dernière population légale publiée, qui n'est pas forcément celle de 2021 (année des données Insee carroyées). La comparaison n'est donc qu'un ordre de grandeur.
4. **Licence ODbL** : les contours doivent être cités (« Ville de Paris, Paris Open Data, licence ODbL ») et une base dérivée diffusée doit rester sous la même licence.
