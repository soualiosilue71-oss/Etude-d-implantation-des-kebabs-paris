# Limites de la collecte : gares de voyageurs SNCF

*Fichier concerné : `gares_france_brut.csv` (2 792 gares, 7 colonnes : nom, libellecourt, segment_drg, position_geographique, codeinsee, codes_uic, id). Jeu « Gares de voyageurs » (gares-de-voyageurs) de SNCF Gares & Connexions, téléchargé le 8 novembre 2026 par `script_collecte_gares.py` ; version du jeu mise à jour le 7 novembre 2026. Date, URL et licence sont notées dans `source.txt`.*

## Ce que la collecte permet de dire
- Le fichier est la **liste officielle des gares de voyageurs gérées par SNCF Gares & Connexions**, pour toute la France, avec leur position et leur catégorie (`segment_drg`).
- Il est reçu tel quel, sans aucune modification.

## Limites
1. **Une liste, pas une mesure du trafic** : le fichier dit où sont les gares, pas combien de voyageurs y passent. La catégorie `segment_drg` (A = gare d'intérêt national, B = régional, C = local) donne une idée de l'importance d'une gare, mais ce n'est pas une fréquentation. La SNCF publie la fréquentation dans un autre jeu (« Fréquentation en gares »), qui n'a pas été téléchargé.
2. **Seulement les gares SNCF** : les stations de métro et les gares RER gérées uniquement par la RATP ne sont pas dans la liste. À Paris, une grande partie des flux de voyageurs passe par ces stations, qui ne sont donc pas prises en compte.
3. **Gares secondaires et arrêts RER** : la liste mêle les grandes gares et de simples arrêts de RER ou de Transilien (par exemple Avenue Foch ou Javel). Sans tri, une petite halte compte autant qu'une grande gare.
4. **Une gare peut avoir plusieurs codes** : une grande gare regroupe parfois plusieurs codes UIC (grandes lignes, RER, banlieue) sur une seule ligne. À l'inverse, deux gares voisines peuvent être listées séparément (par exemple Paris Saint-Lazare et Haussmann Saint-Lazare).
5. **Dépend de la version du jeu** : la SNCF met le jeu à jour régulièrement. Relancer la collecte plus tard peut donner une liste un peu différente. Par rapport à la version téléchargée lors de la première collecte (2 792 gares aussi), aucune gare n'a été ajoutée ni retirée, mais 6 lignes ont changé.
6. **Licence ODbL** : les données doivent être citées (« SNCF Gares & Connexions, jeu Gares de voyageurs, licence ODbL ») et toute base dérivée diffusée doit rester sous la même licence.
7. **Identité de la collecte** : le script s'identifie par `SAE-IUT-Perpignan (projet etudiant)`, sans adresse personnelle.
