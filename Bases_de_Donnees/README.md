# Bases de données / Databases / قواعد البيانات

## Quoi ouvrir ?

| Dossier | Langue | Dedans |
|---|---|---|
| `fr/` | français | le cours, `Séries/` (5 séries corrigées + examen type), `Diapos/` (5 diaporamas) |
| `en/` | English | the course, `Exercises/` (5 solved sheets + model exam), `Slides/` (5 decks) |
| `ar/` | العربية | الدرس، `التمارين/` (5 سلاسل محلولة + امتحان نموذجي)، `الشرائح/` (5 عروض) |
| `SQL/` | | la boutique à charger dans MySQL : `français/boutique.sql`, `english/shop.sql` (aussi pour l'arabe) |
| `Fabrication/` | | les sources ; à ouvrir seulement pour changer le cours |

## Dans quel ordre ?

1. Le cours, chapitre 1, puis la série 1.
2. Le cours, chapitre 2 (clés, normalisation), puis la série 2.
3. La série 0 : installer MySQL sur Windows, macOS ou Linux. Puis la série 3.
4. Le cours, chapitre 3, puis la série 4.
5. L'examen type, en 1 h 30, sans regarder les corrigés.

## Charger la boutique (après l'installation)

Ouvrir le client `mysql` (voir la série 0), puis taper, avec le chemin de **votre** fichier :

    source C:/Users/VotreNom/Downloads/boutique.sql

Une erreur pendant un exercice ? Recharger le fichier : tout revient à zéro.

## Changer le cours

- Le texte : `Fabrication/sources/` (livre, séries) et `Fabrication/Slides/contenu/` (diapos). Une seule source pour les trois langues : `⟦français¦English¦العربية⟧`.
- Refaire les PDF, dans un terminal Linux : `Fabrication/build.sh`. Une seule langue : `build.sh ar`. Une seule partie : `build.sh fr series`.
- Il faut `python3` avec Pillow, `tectonic`, et MySQL si une requête change (chaque résultat du cours vient d'une vraie exécution).
