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
- Fin : carton noir (handle + teaser) dès la fin de la dernière phrase face cam regardée ; la phrase teaser (« Demain, on parle … ») reste DITE en voix off sur le carton, texte révélé mot à mot synchro. Pas d'insert plein écran. Jamais d'image figée.

## Finition pro (fixe)
- Étalonnage caméra : `media-treatment` sur #cam : exposure -0.04, contrast 0.14, temperature 0.05, saturation 0.06, vignette 0.2.
- Voix (render_cam2.py) : highpass 80 Hz, débruitage afftdn, -2 dB @250 Hz, +2,5 dB @3,2 kHz, compresseur 3:1, loudnorm -14 LUFS.
- Vitesse ×1,15 ; plans coupés à durée multiple d'image (sync voix/image).
- Caméra (origine 50% 46%) : mélange coupes sèches (1 ↔ 1,1) à chaque chapitre + zooms fluides vers gros plan 1,2-1,22 (power2.inOut, 0,3-0,45 s ; montée lente 1,8 s pour un effet dramatique) sur chaque annonce importante (chiffre clé, « double », « pas obligatoire », « abonne-toi »), puis recul fluide 1,05-1,12 ; dérive lente ×1,025 entre les clés. Gros plan max 1,22 (la tête ne touche pas les titres).
- Sons : clic doux (assets/sfx/click.mp3, vol 0,35) sur chaque grande révélation de titre ; musique calme CC0 différente à chaque vidéo (Openverse license=cc0), normalisée -30 LUFS, fondu de sortie ; noter dans CREDITS.md.

## Chaîne de travail (ordre)
1. Rush Drive -> raw/ ; `tools/islands.py` (îlots transcrits) -> choisir PICK dans `tools/cut5.py` (meilleure prise, jamais de doublon).
2. `tools/render_cam.py` (segments) -> `tools/render_cam2.py 1.15` -> assets/facecam_fast.mp4 ; `tools/accent.py` (couleur du haut).
3. Transcrire facecam_fast -> corriger mots -> `tools/make_captions.py words.json`.
4. Caler data-start des scènes + temps internes sur les mots ; vérifier regards hors caméra (planche de visages) ; `check --safe-zone reels` = 0 ; rendu `-q delivery`.
- Gabarit : formats/face-cam/template/ (copier dans <sujet>/, remplacer les chemins /proteines/ dans tools/, changer textes/temps).
