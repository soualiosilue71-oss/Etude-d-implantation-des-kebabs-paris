# Note : notes des kebabs et distance aux gares (H5)

Règles fixées avant le calcul : `fiche_regles_notes_gares.md` (21/11/2026), appliquées sans changement.
Script : `../Script R/script_notes_gares.R` (R de base).

## Ce qui a été fait
- **345 kebabs** notés sur kebab-frites et localisés précisément (sur 365 notés) ; 112 ont au moins 5 avis.
- Distance à vol d'oiseau de chaque kebab à la grande gare la plus proche, rangée en 3 tranches (300 m, 800 m) ; zone à pied (isochrones IGN de 4 et 10 minutes) en vérification.
- Tests : Spearman (distance / note) et Kruskal-Wallis (3 tranches), correction de Holm sur ces 2 tests, seuil 5 %.

## Résultats

| Version | Tranche | Kebabs | Note moyenne | Note médiane |
|---|---|---|---|---|
| **Principal (cercles, tous les avis)** | moins de 300 m | 22 | 3,08 | 3,25 |
| | 300 à 800 m | 42 | 3,40 | 3,45 |
| | plus de 800 m | 281 | 3,41 | 3,50 |
| Vérification 1 (zones à pied) | moins de 4 min | 16 | 3,06 | 3,25 |
| | 4 à 10 min | 21 | 3,32 | 3,50 |
| | plus de 10 min | 308 | 3,41 | 3,50 |
| Vérification 2 (au moins 5 avis) | moins de 300 m | 6 | 3,23 | 3,25 |
| | 300 à 800 m | 13 | 3,38 | 3,40 |
| | plus de 800 m | 93 | 3,51 | 3,60 |

| Test | Kebabs | Résultat | p | p corrigé (Holm) |
|---|---|---|---|---|
| Spearman distance / note (principal) | 345 | +0,03 | 0,63 | 0,63 |
| Kruskal-Wallis 3 tranches (principal) | 345 | H = 2,77 | 0,25 | 0,50 |
| Kruskal-Wallis 3 zones à pied (vérif. 1) | 345 | H = 3,03 | 0,22 | – |
| Spearman distance / note (vérif. 2) | 112 | −0,00 | 0,98 | – |
| Kruskal-Wallis 3 tranches (vérif. 2) | 112 | H = 2,03 | 0,36 | – |

Figure : `../visualisation/figure_notes_gares.png`.

## Ce qu'on peut en dire
- **La rumeur n'est pas confirmée** : la corrélation entre la distance et la note est quasi nulle (+0,03) et aucun test n'est significatif, ni dans l'analyse principale ni dans les vérifications.
- On observe pourtant une **tendance dans le sens de la rumeur** : les kebabs à moins de 300 m (ou à moins de 4 minutes à pied) d'une grande gare ont une note moyenne un peu plus basse (3,08 contre 3,41, soit environ 0,3 point). La même tendance apparaît dans les trois versions.
- Mais cet écart repose sur **22 kebabs seulement** (6 avec au moins 5 avis) et peut s'expliquer par le hasard. **Absence de preuve n'est pas preuve d'absence** : nos données ne permettent ni de confirmer ni de rejeter nettement la rumeur. Pour conclure, il faudrait beaucoup plus de kebabs notés près des gares.
- La corrélation sur l'ensemble des distances est nulle : au-delà de 300 m, la distance à la gare ne change rien à la note.

## Limites
- Petits effectifs près des gares : faible puissance des tests (un écart de 0,3 point est difficile à détecter avec 22 kebabs).
- Notes kebab-frites : peu d'avis (médiane de 3), déclaratifs, non vérifiés ; une note reflète aussi le prix, l'accueil, le public.
- Base notée non représentative : les kebabs présents seulement dans OpenStreetMap n'ont pas de note.
- Lien n'est pas cause.
