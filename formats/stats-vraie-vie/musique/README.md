# Musique de fond — format « stats de la vraie vie » (règle user 16/12)
Style FIXE : lo-fi hip hop chill (beat posé, pas de voix), très proche de `ref-lofi-hiphop.mp3` (validé sur cardio 16/12).
Morceau DIFFÉRENT à chaque vidéo, toujours dans ce style. Aucun morceau dispo dans le style → reprendre la réf.

1. `npx hyperframes media-use resolve --type bgm --intent "lofi hip hop beat, chill, mellow drums, no vocals <variante>" --project .` (catalogue HeyGen gratuit, connecté). Varier la variante (vinyl, soft keys, dusty, warm…) pour éviter un morceau déjà utilisé (voir liste).
2. Écarter : track_id déjà dans la liste, jazz/acoustique/électro/trap, riser, voix.
3. `python3 tools/music.py <track.wav>` → assets/bgm.wav (boucle + fondu enchaîné si court, -30 LUFS).
4. Ajouter le track_id ci-dessous.

## Morceaux utilisés (track_id HeyGen)
- 16/12 cardio : fb9c1430493d411d83f14632b9169113 (bgm_002 « subtle chill lo-fi beats hip hop », 15 s bouclé)
- 18/12 avant-apres : réf musique reprise (HeyGen CLI non installé dans ce conteneur).
- 20/12 sommeil : réf musique reprise (HeyGen CLI non installé).
- 22/12 glucides : réf musique reprise (HeyGen CLI non installé).
- 28/12 physiques : réf musique reprise (HeyGen CLI non installé).
