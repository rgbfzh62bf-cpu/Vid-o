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
