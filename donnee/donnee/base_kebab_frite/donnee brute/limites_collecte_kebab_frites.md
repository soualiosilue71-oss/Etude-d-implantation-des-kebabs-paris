# Limites de la collecte : kebab-frites.com (Paris)

*Fichier concerné : `kebabfrites_brut.csv` (638 fiches, 7 colonnes : nom, rue, cp, ville, note, nb_avis, fichier). Données relevées le 4 novembre 2026.*

## Ce que la collecte permet de dire
- Les 638 fiches de Paris forment **un échantillon, pas un recensement** : le fichier mesure la présence sur le site, pas le nombre réel d'établissements.
- Il décrit un **stock cumulé de fiches** plus qu'une photographie exacte de 2026.

## Limites
1. **Définition de « kebab »** : c'est celle du site. Sa catégorie peut mêler kebab et restauration rapide, et nous n'avons pas filtré selon l'offre.
2. **Dépendance au sitemap officiel** : un établissement que le site n'y a pas inscrit nous échappe. Dans le 15e arrondissement, le total annoncé par le site dépasse d'une fiche le nôtre, sans que nous puissions dire s'il s'agit d'une fiche absente ou d'une fiche mal rangée (Sevran).
3. **Listes par arrondissement incomplètes** : elles n'affichent qu'une partie des fiches, le reste étant chargé par un dossier que le fichier `robots.txt` interdit aux robots. Nous l'avons respecté et sommes passés par le sitemap.
4. **Conditions d'utilisation** : elles interdisent le scraping. L'usage de ces données est donc limité à un cadre pédagogique, **sans redistribution** (les pages HTML d'origine ne sont pas publiées).
5. **Photographie datée** : les données sont celles du 4 novembre 2026, et nos programmes dépendent de la structure actuelle du site.
6. **Présence ≠ ouverture** : rien ne garantit qu'un établissement listé est ouvert (8 fiches portent un commentaire signalant une fermeture, il peut y en avoir d'autres).
7. **Avis peu nombreux** : 271 fiches n'ont ni note ni avis, et les autres reposent sur peu d'avis (environ 6,6 par fiche notée), déclaratifs et non vérifiés. La note ne mesure donc pas la qualité réelle.
8. **Adresses saisies à la main**, sans format uniforme (voir les limites du nettoyage).
9. **Pas de coordonnées GPS** dans le brut : les positions viennent d'un géocodage ultérieur.
10. **Identité de la collecte** : le robot s'identifie par `SAE-IUT-Perpignan (projet etudiant)`, sans adresse personnelle.
11. **Erreurs de classement du site** : le brut contient une fiche hors de Paris (*Pizza kebab express*, à Sevran, rangée dans le 15e) et 2 fiches rangées dans un autre arrondissement que celui de leur adresse (*Le Soleil d'Anatolie*, *Restaurant Méditerranée*). Le classement par arrondissement du site n'est donc pas fiable à lui seul.
12. **Fiches en double sur le site** : plusieurs fiches peuvent décrire le même local (même adresse, nom différent), par exemple après un changement de nom. Le site ne les signale pas ; elles sont repérées au nettoyage.
13. **Noms non uniques** : plusieurs établissements portent le même nom (7 « Berliner Das Original », 5 « Restaurant Istanbul »). Seul le nom de la fiche (colonne `fichier`) identifie chaque établissement sans ambiguïté.
