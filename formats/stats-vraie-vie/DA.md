# Format « Les stats de la vraie vie » — DA (mesurée sur réf)
Réf : Drive ScreenRecording_12-13-2026 21-46-19_1.mp4 (id 1QKBE-I9L_yTBpDjkCX_5Qww44iTUkWGs, 888×1920 60 i/s, enreg. écran IG ; reel commence à 0,78 s).
Projet 1 : `stats-vraie-vie/` (SCRIPT.md, assets/photos/ nettoyées). Conversion écran→reel 1080×1920 : x_reel=(x+42.6)×1.11, y_reel=y×1.11.

## Structure (~23,5 s, parole non-stop, coupes sèches, AUCUNE anim d'entrée)
- 0–3,3 s accroche : collage 4 photos plein écran (haut-g salle c_gym | haut-d piste c_track, split x≈497 y≈1004 ; bas-g traîneau c_sled | bas-d coureur c_run, split x≈518) + face cam incrustée rectangle ~x361-702 y793-1293 (reel) + titre 3 lignes centré haut (~y 300-440 reel, ~47 px, ombre).
- Puis face cam plein écran, sous-titres 2-3 mots centrés y≈1082 reel, blanc gras serré (sans-serif bold type SF/Inter 800, tracking −0.04em, ombre douce), minuscules, sans ponctuation.
- Photo B-roll fixe, coupe sèche, rectangle centre-bas devant le torse (≈390×560-690 reel), change à chaque bloc (cut précis sur 1er mot du bloc).
- Bloc 10 sans photo. Bloc 11 « abonne-toi » = plan rapproché visage (rush filmé près, ou punch-in).
- Pas de carton fin, pas de musique audible (voix seule).

## Coupes réf (temps reel = écran − 0,78)
Accroche 0,8→4,05 · p1 4,05 · p2 6,45 · p3 7,48 · p4 9,38 · p5 10,55 · p6 12,02 · p7 14,29 · p8 16,79 · p9 18,39 · sans photo 21,65 · zoom 24,12 (écran).
Rects photos écran (x0,y0,x1,y1) : p1 270,1040,617,1660 · p2 262,1040,625,1665 · p3 255,1140,632,1617 · p4 280,1155,608,1595 · p5 312,1105,577,1575 · p6 265,1145,623,1612 · p7 300,1065,588,1572 · p8 268,1112,620,1582 · p9 293,1047,595,1582.

## Script (règles)
12 blocs, nb de mots par bloc imposé : 16 · 8 · 4 · 10 · 7 · 4 · 12 · 9 · 10 · 17 · 9 · 2 ; chaque bloc colle à sa photo. Si user demande « à l'identique » : reprendre le script de la réf mot pour mot (fautes corrigées), sinon réécrire.

## Pipeline (validé V1)
1. Rush → raw/ ; whisper mots (tools/tr2 : audio numpy) ; îlots énergie (tools/tools_islands.py) ; choisir dernières prises propres → plan.json.
2. Prises multiples : TOUJOURS la dernière.
2b. tools/render_cam.py (crop échelle réf, zoom dernier bloc, segments à l'image près).
2c. Face cam accroche détourée (personne par-dessus le collage, bord bas droit, zéro liseré) : VEED video-background-removal RunComfy (vp9) → tools/inset_cutout.py. Contrôler toutes les images sur fond sombre.
3. Transcrire facecam.mp4 → temps CAP + SEG dans tools/build.py → check → snapshot vs réf → render delivery → loudnorm 2 passes.

## Gabarit réutilisable (`formats/stats-vraie-vie/template/`)
Déclencheur : user demande une vidéo « Les stats de la vraie vie ». Copier `template/` dans `<sujet>/`, ne changer QUE rush, script, temps.
- `assets/photos/` : p1-p9 (B-roll) + c_gym/c_track/c_sled/c_run (collage accroche), nettoyées (UI IG retirée). Même photo = même bloc. Nouvelles photos ? → `tools/rc_edit.py` (nano-banana) pour nettoyer.
- `SCRIPT_exemple.md` : script Partie 1 (12 blocs). Si « à l'identique » → script de la réf mot pour mot, fautes corrigées.
- Titre accroche : 2 lignes « les stats de la vraie vie / que t'as oubliées à cause des réseaux », SANS « (Partie N) » (user).
- Légende : courte. 1er mot = mot clé (« Sport : … »), 1 ligne accroche, 1 ligne message, CTA « Abonne-toi pour la suite », 5 hashtags.

### Chaîne complète
1. Rush Drive → `raw/` (curl drive.usercontent…), `ffmpeg -vn -ac 1 -ar 16000 work/a.wav`, `tools/transcribe.py work/a.wav work/words.json` (faster-whisper medium).
2. Choisir prises : TOUJOURS la dernière prise de chaque phrase. Bornes = `tools/tools_islands.py` (énergie) ; doute → `tools/tools_isl_tr.py a:b` ; regard caméra vérifié (images début/fin). → `plan.json` [[bloc,in,out]…], bloc 11 = zoom.
3. `tools/render_cam.py` (adapter SRC, MAIN/ZOOM crop à la position du visage : visage échelle réf, yeux ~39 % hauteur) → `assets/facecam.mp4`.
4. `RUSH=IMG_xxxx.MOV python3 tools/veed_cutout.py <projet>/` puis `tools/inset_cutout.py` → `assets/inset.webm`. Contrôler TOUTES les images sur fond sombre : zéro liseré blanc.
5. Transcrire `assets/facecam.mp4` → mettre à jour dans `tools/build.py` : DUR, SEG (fins de morceaux), PH (bascules photo), CAP (2-3 mots, temps 1er mot), SENT (fins de phrases). Chemins B= dans chaque outil.
6. `hyperframes check` → snapshot vs réf → `render --quality delivery --video-frame-format png` → loudnorm 2 passes −14 LUFS.
