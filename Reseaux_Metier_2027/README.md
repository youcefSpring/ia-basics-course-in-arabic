# Réseaux : prêt pour l'emploi en 2027

Un **cours complet**, **11 TP** et **11 diaporamas** par langue (**arabe**, **anglais**, **français**), pour préparer un premier poste en réseaux.

| Dossier | Contenu |
|---|---|
| `Courses/{ar,en,fr}` | le livre : un seul PDF par langue (environ 125 pages) |
| `TP/{ar,en,fr}` | un PDF par TP, noté sur 20, corrigé en dernière page |
| `Slides/{ar,en,fr}` | un diaporama par module |

Le TP n° 3 va avec le module 3 du livre et le diaporama 3, et ainsi de suite.

- Chaque sujet commence par une petite histoire : **le problème**, puis **la solution**.
- La langue est simple (niveau A1). En arabe, les mots importants portent des harakat.
- Le module 1 ne demande **aucune connaissance** : on part de « Un réseau, c'est quoi ? ».
- Le nom et le titre de chaque PDF sont dans la langue du PDF.

Le cours théorique est dans `../Reseaux` ; ici, on apprend les gestes du métier.

## Contenu

Les PDF sont dans `Slides/ar`, `Slides/en` et `Slides/fr`.

| N° | Module | Sujets |
|---|---|---|
| 1 | Premiers pas | c'est quoi un réseau, switch, routeur, premier ping, le métier, le labo gratuit |
| 2 | Câbles et adresses | câbles, IPv4, sous-réseaux, passerelle, IPv6 |
| 3 | Le switch et les VLAN | table MAC, VLAN, trunk, STP, EtherChannel, PoE, LLDP |
| 4 | Le routage | entre VLAN, table, routes statiques, OSPF, HSRP / VRRP |
| 5 | Les services | DHCP, relais, DNS, NAT / PAT, NTP |
| 6 | Wi-Fi et postes | bandes, canaux, WPA3, dépannage Windows et Linux |
| 7 | Protéger le réseau | SSH, AAA, ACL, sécurité du switch, VPN, pare-feu, zero trust |
| 8 | Serveurs | Linux, Active Directory, VM, conteneurs, sauvegarde |
| 9 | Dépanner et surveiller | méthode, ping, syslog, SNMP, Wireshark, copie des réglages |
| 10 | Automatiser | Python, Ansible, cloud, IA |
| 11 | Décrocher le poste | annonce, projet, CV, CCNA v2.0, entretien, premiers mois |

`scripts/` contient les programmes Python du module 10, plus `subnets.py` (découpage VLSM, en bonus).

## Comment se passe une séance

Le même chemin dans chaque module (`Slides/pedagogie.py`) :

1. **On se souvient ?** Une question sur le module d'avant (au module 1 : comment se passe une leçon).
2. **Les trois mots du jour**, avec une image de la vie courante.
3. **Les sujets** : une histoire (problème, solution), l'idée en dessin, puis la commande.
4. **Pause** au milieu : une question, pour vérifier avant d'avancer.
5. **Ensemble** : tu fais, tu vois, pourquoi. Le professeur montre, puis les étudiants refont.
6. **Les erreurs du débutant**.
7. **Teste-toi**, la carte résumé, puis le **bilan** à cocher.
8. **Devoir** (labo).

Conseil : la réponse des questions arrive au clic suivant. Laisse d'abord les étudiants chercher.

## D'où viennent les informations

- CCNA v2.0 (domaines, poids, sujets) : [PDF officiel de Cisco](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).
- Dates du CCNA (v1.1 jusqu'au 2 février 2027, v2.0 dès le 3 février 2027) : [page CCNA de Cisco](https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html).
- L'annonce du module 11 : [emploitic.com](https://emploitic.com/offres-d-emploi/services/administrateur-systeme-et-reseaux-m98j8), lue le 26 décembre 2026 (l'annonce peut disparaître). C'est **un seul exemple**, pas une statistique.
- Durée des certificats web (200, 100 puis 47 jours) : [CA/Browser Forum, SC-081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/).

## Logos

`logos/` contient les logos officiels (PNG tirés de Wikimedia Commons, comme dans `Logiciels_Libres`). Les marques appartiennent à leurs propriétaires.
Le générateur colle le logo à côté du nom, à la première mention dans chaque diapositive ; il faut seulement écrire « Cisco » ou « Python » dans le texte.
Sans logo : LibreNMS, CompTIA, LPIC, ANEM et Emploitic (pas de fichier officiel trouvé sur Commons, ou pas cherché). Packet Tracer porte le logo Cisco, Active Directory celui de Microsoft.

## Écrans réels et écrans d'exemple

- **Réels** : Python, `ping` et `dig`.
- **Exemples écrits à la main** : tous les écrans Cisco IOS. Les commandes Cisco, Ansible, PowerShell et Docker n'ont pas été exécutées ici : essaie-les d'abord dans un labo.

## Modifier le cours et les TP

- Le livre reprend les histoires et dessins de `Slides/content_ch*.py`. Ses explications sont dans `Courses/textes.py`.
- Les fiches « Installer » (avant la première commande de chaque outil) sont dans `Courses/installation.py`.
- Chaque ligne de code a son commentaire, pris dans `Courses/commandes.py`. Une ligne sans commentaire arrête la fabrication, avec un message.
- Les TP sont dans `TP/tps.py`. Pour distribuer un TP sans réponses, n'imprime pas la dernière page.
- `Courses/build.sh` refait les trois livres ; `TP/build.sh fr --only 3` refait un seul TP.
- Les TP Packet Tracer n'ont pas été rejoués dans le logiciel : fais-les une fois avant la séance.

## Refaire les PDF (pas à pas)

1. Ouvre un terminal (`Ctrl + Alt + T`).
2. Installe les outils, une seule fois :
   - `sudo snap install tectonic`
   - `sudo apt install python3 python3-pip`
   - `pip install playwright`, puis `playwright install chromium` (seulement pour créer de nouveaux personnages)
3. Va dans le dossier : `cd ~/Desktop/Courses/ENSB/Reseaux_Metier_2027/Slides`
4. Lance :
   - `./build.sh` : tout ;
   - `./build.sh ar` : une langue ;
   - `./build.sh ar --only 3` : un seul module.
5. Une ligne `OK ...pdf` s'affiche pour chaque PDF.

Pour changer un texte, ouvre `Slides/content_chN.py`. Chaque phrase y est écrite trois fois : français, anglais, arabe.
Les harakat automatiques sont dans `Slides/harakat.py`.
