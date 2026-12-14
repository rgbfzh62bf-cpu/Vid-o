# DA série face cam — FIGÉE (validée le 14/12, vidéo protéines V8)
Référence visuelle : proteines/renders/proteines-final-v8.mp4. Ne rien changer à la DA d'une vidéo à l'autre : seuls le texte, les temps et la couleur d'accent (= couleur du haut porté, tools/accent.py remplace automatiquement dans compositions + captions) changent. Partir de formats/face-cam/template/ (WORKFLOW.md).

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
- Format IG : textes dans y 290→1248 (aperçu 4:5 + plein écran sans UI) ; `check --safe-zone reels` = 0 avertissement avant rendu final.
- Écriture écran : question d'abord (« COMBIEN DE PROTÉINES PAR JOUR ? », « ET SANS SPORT ? ») puis réponse révélée au mot dit -> boucle de curiosité.
- Fin (teaser) : « Demain, on parle X » DIT face cam. AUCUN voile noir sur la face cam : « DEMAIN » puis X en accent, révélés sur la vidéo ; textes masqués (opacity 0) jusqu à leur révélation, jamais de fantôme flou sur la tête ; noir seulement après la fin de la phrase. Puis noir : accroche question de demain (mots-clés accent), sous-ligne curiosité, @alexisblq_coaching + « Abonne-toi pour ne pas rater la suite ». Pas d'insert plein écran, jamais d'image figée.

## Finition pro (fixe)
- Étalonnage caméra : `media-treatment` sur #cam : exposure -0.04, contrast 0.14, temperature 0.05, saturation 0.06, vignette 0.2.
- Voix (render_cam2.py) : highpass 80 Hz, débruitage afftdn, -2 dB @250 Hz, +2,5 dB @3,2 kHz, compresseur 3:1, loudnorm -14 LUFS.
- Vitesse ×1,05 ; plans coupés à durée multiple d'image (sync voix/image).
- Caméra (origine 50% 38%) : zooms CONTINUS, jamais de coupe sèche : avance lente vers la tête (sine.inOut, 2-4 s) puis recul lent (4-7 s) ; GROS ZOOM rapide (0,25 s, power3.out) jusqu'à 1,2 max sur chaque info clé, puis recul lent. Max 1,2 (tête sous les titres, menton au-dessus des sous-titres).
- Sons : clic doux (assets/sfx/click.mp3, vol 0,35) sur chaque grande révélation de titre ; musique calme CC0 dans le ton du sujet (sport/nutrition : chill hip-hop), différente à chaque vidéo, -34 LUFS (bien sous la voix), fondu de sortie.

## Chaîne de travail (ordre)
1. Rush Drive -> raw/ ; `tools/islands.py` (îlots transcrits) -> choisir PICK dans `tools/cut5.py` (meilleure prise, jamais de doublon).
2. `tools/render_cam.py` (segments) -> `tools/render_cam2.py 1.15` -> assets/facecam_fast.mp4 ; `tools/accent.py` (couleur du haut).
3. Transcrire facecam_fast -> corriger mots -> `tools/make_captions.py words.json`.
4. Caler data-start des scènes + temps internes sur les mots ; vérifier regards hors caméra (planche de visages) ; `check --safe-zone reels` = 0 ; rendu `-q delivery`.
- Gabarit : formats/face-cam/template/ (copier dans <sujet>/, remplacer les chemins /proteines/ dans tools/, changer textes/temps).
