# Template « Les stats de la vraie vie » — montage IDENTIQUE pour chaque vidéo (seul le sujet change)
Accroche mot pour mot : « Les stats de la vraie vie que t'as complètement oubliées à cause des réseaux sociaux. »
Référence montage : repetitions/ (15/12) et proteines/ (14/12). DA : ../DA.md.

## Étapes (depuis un dossier projet neuf, ex. `glucides/`)
1. `mkdir -p <projet>/raw <projet>/assets/img && cp -r formats/stats-vraie-vie/template/{tools,hyperframes.json} <projet>/` ; rush Drive -> raw/ (curl drive.usercontent…).
2. Son : `ffmpeg -i raw/RUSH.MOV -vn -ac 1 -ar 16000 raw/a16.wav -vn -ac 1 -ar 48000 raw/a48.wav`.
3. Transcription rush : `python3 tools/transcribe.py raw/a16.wav raw/words_full.json` (pip faster-whisper) -> choisir la bonne prise de chaque phrase (jamais regard hors caméra, jamais mot répété).
4. `tools/cut.py` (liste S) -> `tools/tighten.py` -> `tools/render_cam.py` (crop 1140:2026:592:973 = cadrage réf. coureurs, visage ≈495 px ; vérifier 1 image).
5. Vérif : re-transcrire assets/voice.wav -> raw/words.json ; aucun blanc > 0.3 s ; planche regard (1 image/plan).
6. Détourage intro : `ffmpeg -i raw/hook_wide.mp4 -t <fin accroche+0.1> raw/hook.mp4` (cadrage large, créé par render_cam.py) puis `python3 tools/rvm.py raw/hook.mp4 assets/hook_cut.webm 0 560,0,1080,470` (zone lampe du cadrage large) (modèle ~/.u2net/rvm_resnet50_fp32.onnx, github PeterL1n/RobustVideoMatting v1.0.0 ; pip scipy).
   - LAMPE du décor retirée par défaut (zone 640,0,1080,500 en coords 1080x1920). Si cadrage différent : passer la zone `x0,y0,x1,y1`, ou `none`.
   - Contrôle OBLIGATOIRE : décoder le webm SANS -ss, composer sur vert, planche 1 image/6 + zoom cheveux/mains/bas du pull.
7. Images : `tools/gen_img.py k "prompt" …` (FLUX gratuit) + réutiliser assets précédents. Mosaïque intro = 4 images sport.
8. `tools/build.py` -> `hyperframes check` -> snapshot -> `render --quality delivery --output ../renders/<projet>_v1.mp4`.
9. Légende Insta avec 📚 Sources (+ crédit images CC BY).
