# Série face caméra — DA « couleur du haut »
Réf : `proteines/` (14/12/2026). Simple, sans encadrés ni barres, sans sources à l'écran.

## Couleurs
- Texte blanc + 1 couleur d'accent = couleur du haut porté dans le rush (ex. sweat noir/blanc/rouge -> rouge).
- `python3 tools/accent.py` détecte la couleur sur `assets/facecam.mp4` (zone poitrine) et l'applique partout ; `python3 tools/accent.py "#HEX"` pour forcer. Haut uni noir/blanc/gris -> accent blanc.
- Accent uniquement sur chiffres/mots clés (titre, chiffre, mots clés des sous-titres).

## Écran (1080×1920)
- Visage bien visible : textes du haut entre y 290 et ~600 max, jamais sur la tête. Dégradé noir léger en haut (45 %→0 sur 700 px).
- Montserrat 800-900, ombre forte (mur clair). Pas de cadres, pas de bulles, pas de barres.
- Animations : tout texte entre flou→net (blur 14-16px, 0,16-0,22 s) et sort net→flou ; sous-titres par groupe de 1-3 mots, mots clés en accent, léger pop du mot dit, bas du bloc à 640 px du bas (sous le menton).
- Sources : seulement en bas du script + légende/chat, PAS à l'écran.
- Fin : fondu au noir 100 % (0,25 s) dès la fin de la voix (cache les rushes hors caméra), puis + @alexisblq_coaching + « Abonne-toi : une vidéo sport chaque jour ».
- Format IG : textes dans y 290→1248 (aperçu 4:5 + plein écran sans UI) ; `check --safe-zone reels` = 0 avertissement avant rendu final.
