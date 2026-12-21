# Format « Top 10 exercices du pire au meilleur » — COPIE CONFORME (DA verrouillée)

RÉF UNIQUE : Drive `ScreenRecording_12-16-2026 10-53-43_1.mp4` (id 1xUGt9Y3dB5tpEoGrj4H5DnVkJEFG58GG, top 10 épaules ibraheem.fit, 97 s ; 0-1,2 s = navigation IG, à ignorer).
RÈGLE USER : tout à l'identique de la réf (polices, tailles, couleurs, contours, positions, zoom tête, timing des apparitions, structure du script). Seuls changent : texte du titre, sous-titres, illustrations, photo d'intro, temps. Toute autre valeur = interdit sans accord user. Anciennes DA (triceps / biceps / dos) = abandonnées.
Gabarit : `template/` (copier dans `top10-<muscle>/`). Toutes les valeurs ci-dessous sont dans `template/compositions/overlay.html` et ont été vérifiées le 16/12 au pixel (rendu superposé à une image de la réf, écart ≤ 3 px).

## Repère
Réf = enregistrement d'écran 888×1920. Reel 1080×1920 = écran ×1,111 + 47 px en x (+0 en y).

## Textes
| Élément | Police | Taille / position (1080×1920) | Style |
|---|---|---|---|
| Titre « Top 10 Exercices <Muscle> 📈 » | Inter 600 (≈ SF Pro réf) | 58 px max (réduit auto si > 792 px), centré x540, centre y369 | blanc, contour noir 4 px + halo noir |
| 📈 | SVG `assets/ui/chart.svg` (copie Apple) | 50×62, 23 px après le texte | — |
| « appuie ici pour / la vitesse x2 ⏩ » (= « hold here for 2x speed ») | Inter 500 | 28 px, interligne 37, aligné à droite x1030, top 506 | blanc, ombre légère ; ⏩ = `assets/ui/ff.svg` 29×29 |
| Sous-titres | Barlow Bold Italic (91 % de correspondance pixel) | 60 px, MAJUSCULES, centrés, top 1548 (capitales y1561-1601) | blanc, contour noir 7 px + ombre noire ; 2-3 mots, ponctuation gardée, nom d'exo jamais coupé (liste « noms » de top10.json) ; « Numéro 10 » écrit « N°10 » ; entrée fondu 0,1 s, sortie sèche |
| Chiffres de l'échelle | Barlow Bold Italic | 50 px | noir, contour blanc 3 px |

## Échelle (tout le long, dès la 1re image)
- 10 cases x54→258 (204×87, rayon 12), top 587, pas 91, pas de décalage par ligne.
- Couleurs (pixel réf) : 1 rgb(39,241,37) · 2 (85,239,35) · 3 (133,241,36) · 4 (176,240,36) · 5 (222,240,34) · 6 (244,218,38) · 7 (243,171,35) · 8 (244,124,36) · 9 (245,80,36) · 10 (245,34,37).
- Cases grises vides x260→470 (210×87), gris translucide + liseré clair fin.

## Images (coupes sèches, aucune animation)
- INTRO : photo physique (torse, bras croisés) dans la grande case dès 0 s → coupée au « Numéro 10 ».
- Grande illustration fond blanc, taille selon la forme de l'image (réf : 453×371 haute, 486×322 large, 380×350) → max 490×365, bord gauche x520, bas y1545 : apparaît sur le NOM de l'exo, disparaît au « Numéro » suivant. Les sous-titres passent par-dessus.
- Vignette (max 118×60, forme de l'image) centrée dans la case grise : apparaît au « Numéro » SUIVANT (au moment où la grande image disparaît), puis reste.
- N°1 : grande image jusqu'à la fin ; sa vignette n'apparaît jamais (case 1 vide).
- ILLUSTRATIONS (règle user 16/12, remplace l'ancien style 3D) : PHOTOS GRATUITES d'UNE SEULE SOURCE pour toutes les vidéos du format = free-exercise-db (domaine public, même studio, ~870 exos ; github yuhonas/free-exercise-db). Photo départ | photo arrivée côte à côte, recadrées sur la personne, séparateur blanc 8 px : `tools/ex_fdb.py` (table CROP).
  Autre source gratuite SEULEMENT si l'exo n'existe pas dans free-exercise-db (ex. chaise contre le mur) — le signaler au user. JAMAIS de génération payante (RunComfy etc.) sans accord explicite.
- COHÉRENCE (exigence user 16/12) : l'image doit montrer SANS AMBIGUÏTÉ l'exercice nommé. Aucun personnage parasite (ex. bonhomme debout derrière le mur de la chaise → recadré), position clé reconnaissable (sissy squat = sur la pointe des pieds, genoux loin devant, ligne droite genoux-tête penchée en arrière).
  Vérifier les 10 sur une planche avant rendu (exo reconnaissable, aucun personnage parasite).

## Caméra
- Face cam plein cadre, sans miroir, coupes sèches entre phrases.
- Visage (détecteur haar, 186 images mesurées) : centre x690 y979, largeur 462 px ; zoom alterné ×0,97 / ×1,03 d'une phrase à l'autre (réf 430-491 px).
- Cadre FIXE par plan (pas de suivi caméra, refusé par le user 16/12) : position = médiane du visage dans le plan (`tools/track_faces.py`, YuNet). `FOLLOW=False` dans render_cam.
- Réglages dans `tools/render_cam_top10.py` (TX=690, TY=987, REFW=462/1.189 en unités YuNet, ALT=[0.97,1.03]).

## Son
- Voix seule au premier plan, musique beat discrète vol .10 DÈS LA 1re SECONDE (silence de tête de bed.mp3 retiré, boucle sans trou), final -14 LUFS.

## Script (structure réf, ~95 s, AUCUN CTA à la fin)
1. Accroche : « Voici mon classement des 10 meilleurs exercices pour <muscle>, du pire au meilleur. »
2. N°10, N°9 : défaut + « oublie / passe ». N°8 : gros exo de force, mais autre chose lâche avant le muscle.
3. « Si tu fais surtout ces trois-là, tu gâches la moitié… mais à partir de maintenant, ça monte. »
4. N°7 (exo impressionnant mais inutile), N°6 (bien mais dur à charger lourd).
5. CTA 1 avant le top 5 : enregistre + abonne, un muscle classé chaque semaine.
6. N°5 (classique avec un défaut), N°4 (lourd, mais mieux dans le top 3).
7. « Les 3 suivants, mets-les tous, 2×/semaine. » + CTA 2 : programme / coaching, lien en bio (jamais « commente X »).
8. N°3, N°2 (machine guidée, échec en sécurité), « Pour le numéro 1, le réglage change tout… » puis « Le numéro 1, c'est <exo>. » → FIN (la vidéo boucle).
- Même nombre de phrases, longueurs proches de la réf ; jamais une phrase recopiée ; justifs appuyées sur des études (sources dans SCRIPT.md).

## Montage (pipeline)
- Punch-in alterné à chaque coupe (×1,06-1,09, yeux immobiles) : masque les sauts entre prises (comme dos, biceps 09/12, épaules).
- Blancs : seuil voix -58 dB, pauses > 0,25 s coupées (garder 0,10 s), marges 0,04/0,07 s.
1. `tools/cut_top10.py <rush>` → plan.json (1 îlot par phrase, dernière bonne prise).
   FLUIDITÉ (exigence user 16/12, VERROUILLÉE) : blancs trop longs coupés MAIS parole fluide et naturelle.
   - aucune coupe dans une phrase si pause < 0,6 s ; pause ≥ 0,6 s → raccourcie à 0,3 s ;
   - ENTRE PHRASES (règle user 16/12, toutes les vidéos) : AUCUN grand blanc ni respiration entre la fin d'une phrase et le début de la suivante (ex. fin du n°6 → « Numéro 7 »).
     Bornes = voix nette (> -30 dB) prolongée sur les attaques/fins douces (> -60 dB, creux ≤ 40-60 ms tolérés), puis 0,08 s avant / 0,12 s après → blanc ~0,16 s une fois accéléré.
     Contrôle : blanc début+fin de chaque plan ≈ 0,18 s ; plan seul transcrit sans mot rogné (« cuisses », « Et »…) sinon FORCE/FIX.
   - fragments < 0,25 s (clic, souffle) supprimés ; FIX = bornes forcées au cas par cas.
1b. `tools/track_faces.py` → raw/track.json. Puis planche 1re/dernière image de CHAQUE plan : regard caméra, pas de clignement, pas de flou de mouvement → sinon décaler la borne (FIX).
2. `tools/render_cam_top10.py` → assets/facecam.mp4 (segments = nb entier d'images, son ET image, sinon décalage).
3. whisper mots sur facecam → raw/fcwords.json.
4. `tools/data_top10.py .` (lit top10.json) → remplit INTRO / E / S + durée.
5. Rendu hyperframes → -14 LUFS → contrôle planche d'images vs réf.
Règles : pas de mot répété, jamais d'image figée, pas de regard hors caméra, aucun saut dans une phrase, aucun bug.
Contrôle final OBLIGATOIRE avant livraison (prendre le temps, ne JAMAIS livrer avec un défaut) :
- `tools/qa_alone.py` : chaque plan transcrit SEUL = ce qu'on entend (aucun bout de mot au début/à la fin).
- bornes dans un silence (< -55 dB), blanc de début ≤ 0,12 s ; sinon FIX.
- planche regard 1re/dernière image de chaque plan (pas de clignement, pas de flou).
- `tools/qa_words.py` : texte entendu du montage relu phrase par phrase.
- `tools/qa_frames.py <vidéo> plan.json 1.15` : 0 image figée, sauts uniquement aux raccords / images.
- `tools/qa_cuts.py <vidéo> planche.jpg` : planche avant|après de chaque raccord.
- Vitesse : SPEED=1.15 dans render_cam (débit ~3,35 mots/s ; user parle lentement). Export -14 LUFS 2 passes, couper les images figées de fin.

## Légende Insta (même modèle pour toutes les vidéos du format)
```
<Muscle> : mon top 10 des exercices, du pire au meilleur 📈

Et toi, c'est quoi ton classement ? Dis-le en commentaire 👇

📌 Enregistre pour ta prochaine séance <jambes/haut du corps…>
➕ Abonne-toi : un nouveau muscle classé chaque semaine

#<muscle> + 6-7 hashtags fitness FR actuels
```
LÉGENDE redonnée en entier à chaque livraison.

## Miniature (DA ACTUELLE, choix user 17/12 = style 63 « échelle ») — l'ancienne couverture sans visage est ABANDONNÉE
- Photo du rush (regard caméra, bouche fermée/léger sourire), visage ≈35 % de la largeur, yeux ≈ y 1000-1100/1920, centré.
- Pipeline : ffmpeg frame (étalonnage de formats/miniatures/rush/make.sh + crop ratio 992:1832) → frame.png → `python3 -I formats/miniatures/rush/matte.py` (BiRefNet portrait formats/models/birefnet-portrait.onnx, source : github.com/danielgatis/rembg releases BiRefNet-portrait-epoch_150.onnx) → `da/fg.py <dir>` → `da/center.py <dir>` → `node formats/miniatures/da/one.js da2.html 11 <dir>/photo_c.png <dir>/fg_c.png entrainement "TOP 10" "exercices <muscle>" miniature.png`.
- Rendu : échelle 1→10 vert→rouge à gauche, « TOP 10 » Anton blanc + « exercices <muscle> », fond flouté. Exemples : top10-biceps-2/miniature.png, miniatures/lot2/styles/06-top10-triceps.png (branche nice-ride).
- Livraison = vidéo + miniature + légende.
