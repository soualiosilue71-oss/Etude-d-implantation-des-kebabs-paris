# Fiches kebab-frites retirées du fichier propre

`kebabfrites_propre.csv` contient **632 fiches** : les 638 fiches du brut (`../donnee brute/kebabfrites_brut.csv`), moins 1 fiche hors de Paris et **5 fiches qui ne passent pas la règle de score** du géocodage. Les retraits sont faits par `script_nettoyage_kebabfrites.py`, par calcul (pas avec une liste écrite à la main), sur décision de l'utilisateur du 8 novembre 2026.

## Règle de score
Une fiche est gardée si la Base Adresse Nationale (BAN) trouve son adresse dans Paris avec un score d'au moins **0,7**, ou d'au moins **0,5 avec le même numéro de rue et le même code postal** que le site. Sinon, elle est retirée.

## Fiche retirée car hors de Paris

| id_kf | Nom | Code postal | Motif |
|---|---|---|---|
| kebab-du-15eme--xveme--paris-15 | Pizza kebab express | 93270 (Sevran) | Hors de Paris, pourtant rangée dans le 15e par le site |

## Les 5 fiches retirées par la règle de score

| id_kf | Nom | Rue (nettoyée) | Score BAN | Type trouvé | CP site | CP BAN | Motif |
|---|---|---|---|---|---|---|---|
| allokeb-paris-02 | AlloKeb | 320 Rue Saint Martin | 0,627 | rue seulement | 75002 | 75002 | Score trop bas, numéro non trouvé |
| kebab-paris-16 | Kebab | 28 Rue des Belles Feuilles | 0,47 | numéro | 75016 | 75016 | Score trop bas (moins de 0,5) |
| snack-2000-paris-10 | Snack 2000 | 165 Avenue Jean Jaurès | 0,412 | rue seulement | 75010 | 75010 | Score trop bas |
| berliner-das-original-paris-01-1 | Berliner Das Original | Westfield Forum des Halles Porte Berger | – | – | 75001 | – | Non localisée (adresse dans un centre commercial) |
| restaurant-camoluk-paris-20 | Restaurant Çamoluk | Place Edith Piaf | – | – | 75020 | – | Non localisée dans Paris |

**Snack 2000** : l'avenue Jean Jaurès est dans le 19e arrondissement. Le code postal du site (75010) est probablement faux, ce qui explique en partie le mauvais score.

## À déclarer dans le rapport
- **Règle fixée après coup** : la règle de score a été précisée après un premier essai et la lecture des résultats. Elle n'était pas fixée avant d'avoir vu les données, et ses seuils (0,7 et 0,5) restent arbitraires.
- **Kebabs peut-être perdus** : ces 5 établissements peuvent être de vrais kebabs. Les retirer entraîne une légère sous-estimation du nombre de kebabs, surtout dans les quartiers concernés (1er, 2e, 10e ou 19e, 16e, 20e).

## Ce qui n'est pas retiré
Les **5 adresses partagées par 2 fiches** (10 fiches, `adresse_partagee` = 1) sont gardées. Il peut s'agir de doublons ou de deux commerces distincts : elles restent à contrôler plus tard.
