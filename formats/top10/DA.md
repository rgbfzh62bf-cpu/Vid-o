# Format « Top 10 exercices du pire au meilleur » — DA VERROUILLÉE

RÉF UNIQUE : Drive `ScreenRecording_12-16-2026 10-53-43_1.mp4` (id 1xUGt9Y3dB5tpEoGrj4H5DnVkJEFG58GG, top 10 épaules ibraheem.fit, 97 s).
Les anciennes versions (triceps, biceps, dos, épaules des autres branches) sont ABANDONNÉES : leurs mesures divergeaient.
RÈGLE : copie conforme de la réf. Ne changent QUE : texte du titre, sous-titres, illustrations, temps. Toute autre valeur = interdit sans accord user.
Gabarit : `template/` (overlay.html déjà aux mesures ci-dessous, vérifié par superposition sur la réf le 16/12).

## Mesures (1080×1920 ; réf écran 888×1920 → reel = écran ×1,111 + 47 en x)
- Titre « Top 10 Exercices <Muscle> 📈 » : Inter 700, blanc ombré, centré x540, centre y369, 66 px max, réduit auto pour tenir dans 792 px de large.
- « appuie ici pour / la vitesse x2 ⏩ » : Inter 600 26 px, interligne 34, aligné droite à x1030, top 512, tout le long.
- Échelle : 10 cases x54→258 (204×87), top 587, pas 91, aucun décalage par ligne. Couleurs pixel réf : 1 rgb(54,255,43) → 10 rgb(226,13,38). Chiffre Inter 700 italique 46 px noir.
- Cases grises vides à côté : x260→470 (210×87), gris 55 %.
- Vignette : illustration ~118×60 centrée dans la case grise, apparaît au « Numéro X » (coupe sèche) et reste.
- Grande illustration : fond blanc, coin bas-droit x936 / y1572, 380×350, coupe sèche au « Numéro X », disparaît au numéro suivant. Les sous-titres passent PAR-DESSUS.
- Sous-titres : MAJUSCULES, Montserrat 800 italique 82 px, scaleX .84, blanc ombre noire, top 1542, 2-3 mots par bloc, fondu 0,1 s.
- Caméra : face cam plein cadre, SANS miroir. Visage à droite de l'échelle sans la toucher, yeux ≈ y900, largeur visage ≈ 480-520 px, zoom alterné léger (±6 %) par phrase.
- Musique beat discrète vol .10, final -14 LUFS.

## Illustrations (style réf)
Planche anatomique 3D grise sur fond BLANC, 2 vues côte à côte (départ / arrivée), muscle ciblé en ROUGE, pas de décor. 1 image par exo, EXACTEMENT l'exo nommé, vérifiée en grand.

## Script (structure de la réf, ~95 s)
1. Accroche : classement des 10 meilleurs exos <muscle>, du pire au meilleur.
2. N°10, 9 : défaut + « oublie / passe ». N°8 : gros exo de force, mais autre chose lâche avant le muscle.
3. Transition : « Si tu fais surtout ces trois-là… ça monte à partir de maintenant. »
4. N°7 (exo « stylé » inutile), N°6 (bien mais dur à charger).
5. CTA 1 avant top 5 : enregistre + abonne, un muscle classé chaque semaine.
6. N°5 (classique avec un défaut), N°4 (lourd, mais mieux dans le top 3).
7. « Les 3 suivants, mets-les tous, 2×/semaine. » + CTA 2 coaching : lien en bio (jamais « commente X »).
8. N°3, N°2 (machine guidée, échec en sécurité), N°1 en suspense (réglage qui change tout) → « Le numéro 1, c'est <exo>. »
- Même nb de phrases et longueurs proches de la réf ; jamais reprendre une phrase mot pour mot. Sources scientifiques dans SCRIPT.md.

## Montage
Pipeline template/tools : cut_top10.py → render_cam_top10.py (segments = nb entier d'images, son ET image) → re-whisper → data_top10.py (E/S) → render → -14 LUFS. Blancs coupés, pas de mot répété, jamais d'image figée, dernière bonne prise.
