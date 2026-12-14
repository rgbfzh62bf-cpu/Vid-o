# Face cam : du rush à la vidéo (gabarit)
1. `cp -r formats/face-cam/template <sujet>` ; rush dans `<sujet>/raw/` ; renseigner `project.json` (`src` = nom du rush).
2. `python3 tools/accent.py` → couleur du haut (accent.json) ; reporter l'accent dans les compositions.
3. `python3 tools/islands.py` → raw/islands.json (chaque prise transcrite). Choisir la meilleure prise de chaque phrase → `pick` dans project.json (ordre du script).
4. `python3 tools/cut5.py` (pauses > 0,25 s coupées) → `python3 tools/render_cam.py` → `python3 tools/render_cam2.py` (×1,15, voix traitée) → assets/facecam_fast.mp4.
5. `python3 tools/words_fast.py` → `python3 tools/make_captions.py cutcheck/words.json` (mettre KEY = mots-clés du sujet).
6. Scènes (hook, infos, cta) : textes + temps calés sur cutcheck/words.json ; zooms K et SFX dans index.html ; durées cam/root/cta.
7. Musique calme CC0 -34 LUFS ; `check --safe-zone reels` = 0 ; snapshots ; `render -q delivery`.
Tournage : phrases courtes, débit soutenu, regard caméra jusqu'à la fin de « Demain, on parle X », 2 s immobile après.
