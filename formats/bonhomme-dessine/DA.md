# Format « Bonhomme dessiné » — DA figée
Réf validée : `obliques-bonhomme/renders/obliques_reel_instagram.mp4` (06/12/2026). Réf créateur d'origine : Drive ScreenRecording_12-06-2026 11-57-12_1.mp4 (calisthenicsbonhomme).
Déclencheur : user demande une vidéo « bonhomme dessiné » / « format dessin » → copier `template/` dans `<sujet>/`, garder la DA, changer script, dessins d'exos et scènes.

## Perso (identité = user)
- Dessin réaliste crayon/gris, fond blanc, ombres douces. Cheveux bruns bouclés, côtés dégradés, petit mulet bouclé, fine moustache, petit bouc. Physique sec, abdos visibles, short noir.
- Réf validée : `template/perso/perso_ref.png`. Prompts : `perso/shots*.json`, génération `perso/rc.py` (RunComfy nano-banana edit, PAYANT → demander avant ; user a refusé de recharger le 06/12).
- Sans génération : réutiliser `hf/assets/cut/` (01 barre dos, 02 patate, 03 face mains tête, 04/05 obliques/dentelés rouges, 06 torse profil, 08/09 planche, 10 regret, 11/12 pompes, bonus_sil) + émojis Noto (npm @svgmoji/noto) + SVG maison. Détourage `tools/cutout.py`.
- Seule touche de couleur dans les dessins : muscles ciblés en rouge, objets comiques (patate, feu, disco).

## Écran (1080×1920, 30 i/s, format Reel IG)
- Fond blanc (scène « contre-exemple » possible sur fond noir). 1 scène = 1 idée, change sur le mot clé de la voix.
- Titres : Montserrat 900, noir #0a0a0a, interlettrage −2 px, apparition « type » (révélation gauche→droite) ou « pop ».
- Cartons exercice : « #N » 230 px + nom 80-85 px en 1-2 lignes, fond blanc, ~1,6 s.
- Loupes : cercles bord 9 px #111 + ombre, zoom sur la zone ; étiquettes `.lab` (bord 6 px, ombre pleine 9 px, 52 px).
- Pastilles numéros `.num` 110 px. Flèches/triangles noirs, chevrons verts (bon) / rouges (mauvais), croix rouges, pointillés vers loupes, halo rouge sur muscle.
- Chrono DSEG7 (police `assets/fonts`) pour les exos tenus.
- Fin CTA : bouton rouge S'ABONNER (#e01b24, ombre #8f0f15) qui s'enfonce + téléphone avec profil @alexis_blqcoaching et grille de vignettes ; « PLUS DE CONSEILS ». Bonus = silhouette « ? », séance = 3 vignettes numérotées.
- Animations : pop (back.out), fade, slide, zoomout, balancement ±9° pour mouvements. SFX : pop, whoosh-short, sparkle, click-soft (bundled).

## Son
- Voix user, coupée serrée : `tools/tighten.py` (retire reprises, silences > 0,25 s → ~0,16 s), loudnorm −16. Mix final ≈ −13 LUFS.
- Musique `beat_loop.mp3` (partie forte de beat.mp3 en boucle) vol 0,12, fondu 1 s. Écart musique/voix ≈ réf (16-17 dB).

## Script (règles)
- Même sujet/structure que la réf choisie, phrases RÉÉCRITES (jamais reprises), même nb de mots par phrase.
- Structure : accroche % + erreur → contre-exemple comique → promesse + zones → « 3 exercices » → #1/#2/#3 (consigne précise + ressenti) → « rien ne bat » → CTA abonnement (bonus + séance complète + « je continue à partager… sur mon compte »). Pas de YouTube.
- 1 phrase par ligne dans `ana/script.txt` (sert à l'alignement).

## Pipeline
1. Voix Drive → `ffmpeg` wav → `python3 -I tools/tighten.py voix_raw.wav hf/assets/voix.wav "debut:fin,…"` (zones de reprise repérées par transcription).
2. `python3 -I tools/align.py hf/assets/voix.wav ana/script.txt ana/words.json` (alignement caractère, sans initial_prompt).
3. Adapter les scènes dans `tools/build.py` (ancres = mots du script) → `python3 -I tools/build.py ana/words.json voix.wav`.
4. `check --json` (0 erreur, craft sans « line_unread »), snapshots sur chaque scène, `tools/compare.py` vs réf.
5. QA obligatoire : rien ne cache un visage, texte jamais sur fond même couleur, pas de chevauchement perso/titre, pas de point parasite, fin tenue ≥ 2 s.
6. Rendu IG (règle CLAUDE.md) puis légende courte 3 lignes.

## Mouvements (retour user 24/12)
- Un exercice = un vrai mouvement articulé, jamais 2 images alternées. Partir de `tools/rig_exemple.py` (40 poses) : membres rigides, pivots aux articulations, mains/pieds/ombre fixes, muscle teinté dans la peau.
- Rythme : effort vif puis posé, descente lente, respiration en pause. Côté gauche et droit calculés, jamais le perso retourné.
- Vérifier les poses en gros plan (surtout les 8 premières) avant le rendu.
