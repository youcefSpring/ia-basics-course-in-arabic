# حمي دراهمك في بريدي موب

Cours de sensibilisation en darija algérienne : comment on vole l'argent par téléphone (faux agent, faux SMS, malware, NFC, fausse vente) et comment se protéger. 10 histoires dessinées, tableaux, quiz corrigé, affiche à imprimer (dernière page).

Enseignant : Dr. Benabderrezak Youcef

- `cours/baridi_mob.pdf` : **le cours, à ouvrir**
- `slides/slides_ar.pdf` : **les diapositives, à projeter** (les histoires avancent d'une case par clic)
- `slides/diapos.py` : le texte des diapositives (niveau très facile : 1 ligne en haut, 2 au plus, et une grande scène en dessous)
- `moteur/scenes.py` : les scènes des diapositives (décors, personnages, téléphones)
- `personas/` : la fiche de chaque personnage (rôle, visage, vêtements) ; ils restent identiques dans toutes les diapos. `casting.py` peut créer des images IA avec Picsart (payant, facultatif : les diapos n'en ont pas besoin)
- `cours/chapitres/` : les textes (6 chapitres)
- `moteur/histoires.py` : les dialogues et les dessins des histoires
- `art/`, `logos/`, `fonts/` : images et polices

## Refaire le PDF (pas à pas)

1. Ouvrez un terminal : touches `Ctrl` + `Alt` + `T`.
2. Installez tectonic une seule fois : `sudo snap install tectonic`
3. Allez dans le dossier : `cd ~/Desktop/Courses/ENSB/baridi_mob`
4. Lancez : `./build.sh`
5. Vous devez voir `10 histoires`, puis `Writing ... baridi_mob.pdf`, puis `Writing ... slides_ar.pdf`.

Les numéros (1530, 1548, 1055) et les affaires citées ont été vérifiés dans la presse le 25 décembre 2026 ; les liens sont dans le cours. À revérifier chaque année.

## Logos

Logos officiels dans `logos/` : icône BaridiMob (fiche App Store d'ALGERIE POSTE), logo Algérie Poste (Wikimedia Commons), carte Edahabia spécimen avec un numéro fictif (poste.dz), Google Play et App Store (Wikimedia Commons). Ils appartiennent à leurs propriétaires. Le cours est une sensibilisation indépendante, pas un document officiel d'Algérie Poste : c'est écrit sur la couverture des diapositives et au chapitre 1.
