# Série face caméra — DA « couleur du haut »
Réf : `proteines/` (14/12/2026). Simple, sans encadrés ni barres, sans sources à l'écran.

## Couleurs
- Texte blanc + 1 couleur d'accent = couleur du haut porté dans le rush (ex. sweat noir/blanc/rouge -> rouge).
- `python3 tools/accent.py` détecte la couleur sur `assets/facecam.mp4` (zone poitrine) et l'applique partout ; `python3 tools/accent.py "#HEX"` pour forcer. Haut uni noir/blanc/gris -> accent blanc.
- Accent uniquement sur chiffres/mots clés (titre, chiffre, mots clés des sous-titres).

## Écran (1080×1920)
- Visage bien visible : textes du haut entre y 290 et ~600 max, jamais sur la tête. Dégradé noir léger en haut (45 %→0 sur 700 px).
- Montserrat 800-900, ombre forte (mur clair). Pas de cadres, pas de bulles, pas de barres.
- Animations « qui donnent envie » : textes révélés lettre par lettre ou mot par mot flou→net (blur 34px, illisible tant que flou, y+26, scale 1.25, stagger 0,035-0,1 s), synchronisés au mot dit ; légère dérive scale 1→1,04 pendant le maintien ; sortie net→flou. Image 0 : mot-clé du hook TRÈS FLOU, illisible (blur 42px) (curiosité), net lettre par lettre quand il est prononcé. Sous-titres : PAS de flou, chaque mot apparaît net (léger pop) à son début, défilement simple.
- Sources : seulement en bas du script + légende/chat, PAS à l'écran.
- Fin : fondu au noir 100 % (0,25 s) dès la fin de la voix (cache les rushes hors caméra), puis + @alexisblq_coaching + « Abonne-toi : une vidéo sport chaque jour ».
- Format IG : textes dans y 290→1248 (aperçu 4:5 + plein écran sans UI) ; `check --safe-zone reels` = 0 avertissement avant rendu final.
- Écriture écran : question d'abord (« COMBIEN DE PROTÉINES PAR JOUR ? », « ET SANS SPORT ? ») puis réponse révélée au mot dit -> boucle de curiosité.
- Regard hors caméra en fin de vidéo : finir sur le carton noir (handle + teaser « Demain : … » écrit) qui tombe avant le regard ; PAS d'insert plein écran (user n'aime pas). Jamais d'image figée.
