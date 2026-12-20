# Format « Les stats de la vraie vie » — DA (série face caméra quotidienne)
Réf : Drive `ScreenRecording_12-14-2026 21-36-23_1.mp4` (id 1G_UHDYzNKvwx4EmaW3MpKo5IOJUFhP-4), réel @alexisblq_coaching ~10 k vues, 30 s.
Déclencheur : chaque vidéo de `face-cam/CALENDRIER.md` se tourne et se monte dans ce format (décision 14/12).

## Script (structure fixe, 30-45 s, ~80-130 mots ; user préfère version détaillée)
1. Accroche signature (0-5 s), toujours la même : « Les stats de la vraie vie que t'as complètement oubliées à cause des réseaux sociaux. »
2. LA stat réelle + relance familière (« mais genre… », « oui, même… »).
3. « Et pourtant, sur Instagram, t'as l'impression que… » = la fausse norme des réseaux.
4. Le vrai repère + exemple chiffré.
4b. Concrètement : exemples du quotidien (aliments, gestes) + idée reçue corrigée en 1 phrase.
5. « Ne laisse pas les réseaux… » (1 phrase).
6. CTA = 1 action simple et personnelle en commentaire (réponse promise, user répond à chaque commentaire) + teaser du sujet du lendemain (lire CALENDRIER.md) : « Abonne-toi, parce que demain <sujet de demain dit comme une promesse>. » Toujours tourner la vidéo annoncée le lendemain.
- RÈGLE (user 14/12) : chaque chiffre dit doit être confirmé par une source réelle LUE à la source (organisme officiel, méta-analyse, Ciqual), jamais un site secondaire ni la mémoire. Tableau Sources (chiffre, source, URL) en bas de chaque script. Chiffre introuvable = on ne le dit pas.
- Hosts ajoutés à l'environnement : anses.fr, ciqual.anses.fr (lire via Playwright), santepubliquefrance.fr, efsa.europa.eu, pubmed, pmc. Pages www.anses.fr = anti-robot, inaccessibles.
- RÈGLE (user 15/12) : chaque phrase de fait (chiffres ET conseils) vérifiée à la source, sans extrapolation ; seules « réseaux » et clôture = opinion. Vérif phrase par phrase + pertinence avant livraison.
- Légende : section « 📚 Sources » avec chaque étude (auteurs, année, revue, PMID).
- Ton : rassurant, anti-pression des réseaux, tutoiement, oral.

## Écran (1080×1920)
- Intro 0-5 s : mosaïque B-roll sport (4 tuiles : salle, piste, coureur, effort) + face cam en petit au centre. Titre fixe 2 lignes en haut (blanc, gras, ~42 px, ombre) = la phrase d'accroche.
- RÈGLE (user 15/12) : la mosaïque 4 images + détourage restent jusqu'à la FIN de « …réseaux sociaux » ; on passe au plein cadre au mot suivant (build.py le fait automatiquement). Détourage = au moins jusqu'à cette fin (+0.2 s).
- (REMPLACÉ 15/12 par coupe directe) passage intro -> plein cadre fluide, jamais de saut : le détourage zoome jusqu'à coïncider avec la face cam (0.4 s), puis mosaïque + titre en fondu (0.22 s) ; fin = 1re image de la prise suivante (coupe de prise JAMAIS pendant le fondu), après « sociaux » (build.py le fait).
- Corps : face cam plein cadre, plan poitrine, intérieur chaud.
- Sous-titres mot à mot (2-3 mots par carton), blanc, sans-serif gras arrondi, ~80 px, ombre douce, centrés à ~47 % de la hauteur.
- B-roll en vignette portrait (~32 % largeur, ~ratio 2:3) centrée sous les sous-titres, change à chaque idée et illustre le mot dit.
- Phrase 5 : plus de vignette. CTA : zoom avant (punch-in ~130 %) sur le visage.
- Son : voix seule en avant, pas de carton de fin.

## Montage (FORMAT FIGÉ 15/12 — ne plus modifier sans demande du user)
- Entre phrases : blancs coupés (~0.25 s). Dans une phrase : seulement les longs blancs (≥0.6 s → 0.3 s), sinon intacte. Accélération globale x1.08 (render_cam.py SPEED, voix atempo). Coupes brutes. Intro : coupe directe au plein cadre sur la coupe de prise après « sociaux ».
- RÈGLE (user 15/12) : NE PAS sur-couper. Dans une phrase, les blancs < 0.6 s restent (phrase telle quelle) ; seuls les blancs ≥ 0.6 s sont ramenés à ~0.3 s. Entre phrases ~0.25 s. (cut.py GAP 0.6 / tighten.py)
- RÈGLE (user 15/12, finale) : coupes BRUTES entre plans. Morph cut dispo en option (render_cam.py MORPH=True) seulement si demandé.
- Mêmes règles que les autres formats : tous les blancs coupés, aucun mot répété, aucun regard hors caméra, aucune image figée.

## Pipeline (1re vidéo : proteines/, 14/12) — tout gratuit
1. Rush Drive → `proteines/tools/cut.py` (prises + pauses) → `render_cam.py` (crop plan poitrine) → facecam.mp4 + voice.wav.
2. Intro détourée : `tools/rvm.py raw/seg/hook_0.mp4 assets/hook_cut.webm` (RVM, ~2 min).
3. Images : `npx hyperframes media-use resolve --type image --intent "..."` (HeyGen asset search gratuit ; CLI `heygen` installé via static.heygen.ai/cli/install.sh + `auth login --device`). Vérifier : pas de filigrane, pas de marque.
4. Sous-titres : whisper mots sur voice.wav → raw/words.json → `tools/build.py` (groupes 1-3 mots, Poppins 700 84 px top 850, vignette 360×500 top 975, intro mosaïque 2×2 + détourage 810×1440 top 560 fondu bas, punch-in ×1.32 sur le CTA).
5. `npx hyperframes check` → snapshot → `render --quality delivery`.

## Pipeline v2 (repetitions/, 15/12)
- Transcription : faster-whisper medium int8 (pip), audio passé en numpy (av.open bug). Vérif après coupe : re-transcrire voice.wav, aucun blanc > 0.3 s.
- tighten.py : micro-plans < 0.1 s supprimés (pas de flash). Prises : fenêtres séparées si bruit au milieu.
- Détourage `repetitions/tools/rvm.py in out 0 x0,y0,x1,y1` : downsample 0.5, préchauffage 20 images, plus grande zone gardée, trous du corps remplis (vêtement clair/mur clair), zone objet clair fixe (lampe) nettoyée par luminance. Contrôle : décoder le webm SANS -ss (sinon alpha faux), composer sur couleur.
- Images : Space HF FLUX schnell gratuit (tools/gen_img.py, ~7 images/quota) ; Openverse via curl (throttle long) ; flickr bloqué -> vignettes Openverse 600 px. CC BY = crédit dans la légende.

## DA mesurée sur le reel de référence (FIGÉE 15/12, coords 1080x1920)
- Référence = reel « coureurs » (piste d'athlé, joggeur) : images dans `reference/` (planche + 2 frames 1080). Toute nouvelle vidéo doit matcher ces images.
- Police Poppins Bold blanche partout. Sous-titres 70 px, top 1054 (centre ≈1091). Titre hook 40 px, top 275.
- Intro : mosaïque 4 images, ligne horizontale à y=1000 ; coupures verticales x=497 (haut) / 520 (bas). Pas de dégradé.
- Petit encadré : détourage 485x862 à (326,570), coupé net à y=1197 (#pwrap), source = cadrage LARGE `raw/hook_wide.mp4` (crop 1640x2916:395:665) ; visage ≈162 px centré (537,865) comme la réf. Ne PAS grossir (erreur vidéo protéines).
- Plein cadre : crop 1140x2026:592:973 du rush 2160x3840 → visage ≈495 px centré (492,658) comme la réf. Si le user est placé autrement dans un nouveau rush : recaler crop pour retrouver ces valeurs (détection visage cv2 haarcascade, opencv-python-headless<5).
- Zoom final : COUPE SÈCHE (pas d'animation) x1.55 sur « Écris », transform-origin 348px 14px.
- Vignettes b-roll : 392x525 à (345,1237), bords nets, SANS ombre (mesuré sur la référence coureurs, image « tapis de course »).
- Valeurs déjà dans `template/tools/build.py` : ne rien retoucher, seul sujet + 4 images changent.
- Fins de phrase (user 15/12) : jamais couper la fin d'un mot qui retombe → seuil silence −45 dB (cut/tighten). Après un chiffre clé, laisser respirer (~0.4 s) avant d'enchaîner : `TAIL` (cut.py) + `HOLD` (tighten.py).

## Décor variable (user 18/12)
- Décor/lieu peut changer d'une vidéo à l'autre (ex. canapé). Ne change PAS : cadrage plan poitrine, regard caméra, téléphone vertical 4K, valeurs visage (encadré ≈162 px, plein cadre ≈495 px) → recaler le crop par détection visage. Zone lampe de rvm.py à adapter (ou retirer) selon le décor.

## Micro-zooms (TEST user 18/12, avant-apres V7 — à généraliser si validé)
- (V7, user 18/12, réf `reference/zoom/ref-zoom.mp4` + pratiques monteurs shorts) : 3 gestes, jamais à chaque phrase, un événement tous les ~3-6 s :
  1. RESPIRATION : poussée/recul très lent continu (sine.inOut), qui enjambe les coupes ;
  2. PUNCH : zoom avant court 0.3 s (expo.out) sur un mot fort / intonation (+5 à +9 %), puis on relâche doucement ;
  3. ANGLE : seulement aux changements de partie (« Et pourtant », « Le vrai repère », « Par contre », « Ne laisse pas »), coupe sèche sur un autre cadrage large 1.00 <-> serré 1.10-1.12 = effet 2 caméras.
  Échelle 1.00-1.15. EDL écrite à la main par vidéo (liste EDL dans build.py). `#drift` origine visage 500,640, remis à 1 au zoom sec « Écris ». Facecam 1296x2304.
- RÈGLE (user 18/12) : avant livraison, transcrire CHAQUE plan séparément + la vidéo finale → aucune phrase/bout de phrase en double (un whisper sur la voix entière masque les doublons). Plans < 0.2 s supprimés.

## Zooms (user 20/12)
- JAMAIS zoom avant puis arrière. Punch = on monte et on reste ; respiration jamais plus basse que l'échelle courante ; on ne redescend que par une coupe sèche d'angle. Outils : sommeil/tools/build.py (base à copier pour les prochaines vidéos).
