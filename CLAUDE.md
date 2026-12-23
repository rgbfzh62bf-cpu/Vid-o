# Vid-o — montage vidéo

## Source des vidéos
Dossier Google Drive de l'utilisateur (à utiliser pour toutes les prochaines vidéos) :
https://drive.google.com/drive/folders/1I8DcpoQFZ1X8O-xlSVBVariQqq_rnVWP

Lister le dossier :
```
python3 -c "import gdown; [print(f.id, f.path) for f in gdown.download_folder('https://drive.google.com/drive/folders/1I8DcpoQFZ1X8O-xlSVBVariQqq_rnVWP', skip_download=True, quiet=True)]"
```
Télécharger un fichier (gdown passe par des serveurs googleusercontent non autorisés ; utiliser plutôt) :
```
curl -sSL -o FICHIER "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"
```
Hôtes réseau déjà autorisés dans l'environnement : drive.google.com, drive.usercontent.google.com,
huggingface.co, us.aws.cdn.hf.co (modèles Whisper ; mettre `HF_HUB_DISABLE_XET=1`).

## Outils
- `pip install gdown faster-whisper opencv-contrib-python-headless`
- ffmpeg est installé (libass disponible pour les sous-titres ASS, police « Inter » installée).

## Scripts (dossier `montage/`)
- `build.py` + `captions.json` : sous-titres animés mot par mot + motion design.
- `build_drole.py` : montage mème (arrêts sur image, zooms, boom).
- `detourage.py` : format « visuels en haut / personne en bas » — re-détoure la moitié
  basse sur noir pur (contour lissé, restes de mur supprimés) + netteté (unsharp + CAS).
  Les plans plein écran (ex. la fin) sont détectés automatiquement et détourés par IA
  (RobustVideoMatting, `/home/user/models/rvm.onnx`, à télécharger depuis
  github.com/PeterL1n/RobustVideoMatting/releases v1.0.0 `rvm_mobilenetv3_fp32.onnx`),
  en gardant sous-titres et graphismes par-dessus. Sortie ~17 Mbit/s pour rester < 100 Mo.

## Rangement
- Les vidéos terminées vont dans le dossier `vidéos finales/` du dépôt.
- Dossier Drive de destination « VIDÉOS FINALES » (id `1K-LeQe14q5eoioX9NVCneYNbeWSxmW2g`) :
  https://drive.google.com/drive/folders/1K-LeQe14q5eoioX9NVCneYNbeWSxmW2g
  Limites constatées : le connecteur Google Drive refuse les fichiers > 10 Mo, et le
  dossier a renvoyé `canAddChildren: false` pour le compte connecté.

## Préférences
- Livraison : envoyer chaque vidéo finie dans la conversation (SendUserFile) ; l'utilisateur
  la télécharge et la met lui-même dans le Drive « VIDÉOS FINALES ». Ne pas l'envoyer sur Drive.
- Réponses en français.
- Format vertical 9:16 (réels/TikTok).

## Légendes Instagram (règle unique user 21/12, TOUTES les vidéos, TOUS les formats — PRIME sur toute autre règle de légende : NOTES.md, DA, skills)
- EXACTEMENT 3 phrases, jamais de pavé, toujours dans cet ordre :
  1. « Commente « <MOT-CLÉ> » … » (jamais promettre d'envoyer quelque chose).
  2. Résumé de la vidéo en 6 à 8 mots max, mot-clé principal en 1er mot (SEO Insta).
  3. 2e CTA différent (enregistre / partage à un pote / abonne-toi / lien en bio).
- Puis 5 hashtags EXACTEMENT (limite Insta) : mot-clé exact + 2 niche + 2 larges.
- Format « stats de la vraie vie » seulement : + 1 ligne « Sources : Auteur année (revue, PMID) ».
- AUCUN emoji. Une ligne vide entre chaque phrase et avant les hashtags. Donnée dans un bloc de code, sauvegardée dans `caption.txt` du projet.
- LIVRAISON : à CHAQUE rendu (même une correction) = vidéo + miniature + légende dans le même message.
