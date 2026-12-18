# Vid-o — projets vidéo

Goal: professional video editing, minimum tokens.

## Always
- Caveman mode ON from first reply, every session. Follow the `caveman` skill. Off only if user says "stop caveman" / "normal mode".
- Answer user in French.

## Video work
Any video task (make, edit, cut, animate, caption, render, convert): load skills before acting.
1. `hyperframes` first — render contract + work loop.
2. `hyperframes-cli` for scaffold, preview, timeline edits, render.
3. `hyperframes-registry` before hand-building any effect, transition, title, caption, chart. Reuse blocks; don't rewrite.
4. `media-use` for music, SFX, voiceover, images, transcripts, colour grade.
5. `reverse-any-video` when user gives a video to copy or recreate.
New skill needed? Use `find-skills`.

## Série face caméra quotidienne (PRIORITÉ à chaque ouverture)
- 1re réponse de chaque session : vérifier la date du jour (`date`), lire `face-cam/CALENDRIER.md`, et annoncer « Aujourd'hui on est <jour> : vidéo du jour = <sujet> ».
- Si le script du jour n'existe pas dans `face-cam/scripts/` : l'écrire (30-60 s, structure du calendrier + légende Insta), le donner en chat, le sauvegarder, cocher ✅ dans le calendrier.
- Jamais deux sujets identiques. Ajouter de nouveaux sujets au calendrier quand il reste moins d'une semaine.

## Formats sauvegardés
- « Ne jamais faire / Plutôt faire » : lire `formats/ne-jamais-faire/DA.md` et partir de `formats/ne-jamais-faire/template/`. DA identique, seuls texte et temps changent.

## Miniature (OBLIGATOIRE)
- Toute vidéo livrée avec un titre (format donné par l'user ou vidéo proposée) = livrer la miniature EN MÊME TEMPS que la vidéo.
- Image tirée du rush : user neutre, léger sourire, bouche fermée, regard caméra, pas trop zoomé (buste visible), index levé si possible, rien de flou.
- RÈGLE : 1 FORMAT = 1 DA DE MINIATURE, toujours la même. Format déjà fait → reprendre EXACTEMENT sa DA (lire `formats/miniatures/DA-formats.md`), seuls la photo (bonne image de la vidéo) et le texte changent. Nouveau format → proposer une planche de DA, l'user choisit, puis l'ajouter à DA-formats.md. Jamais la même DA pour 2 formats différents. Chaque choix validé → enregistré immédiatement dans DA-formats.md.
- Tête / personnage TOUJOURS NET, jamais flou (c'est ce qu'on met en avant). TOUJOURS la vraie tête de la vidéo : JAMAIS de modèle IA qui redessine le visage (facefix/GFPGAN interdit). Source floue → choisir l'image où la tête est la plus grande et nette (vue reel plein écran > vue Publications), upscale Real-ESRGAN + UnsharpMask léger, vérifier en zoom.
- Toujours : fond flouté, détourage très propre sans halo, textes dans la zone visible du profil Insta, 3:4 ET 4:5 (titres ≥ y 340, rien sous y 1590 sur 1920 ; vérifier avec ffmpeg crop=1080:1350:0:285), visage jamais couvert.
- Moment choisi par Claude ; ne changer de moment que si l'user le demande.

## Légendes Instagram
- Toute vidéo livrée = vidéo + miniature + légende, ensemble, toujours.
- Légende COURTE, 4 lignes max :
  1. une phrase avec le mot-clé principal (1er mot, SEO Insta) ;
  2. une phrase résumé ;
  3. un call to action (ex : Commente « MOT » / Écris « MOT » en DM / Enregistre) ;
  4. hashtags pertinents qui marchent (5-8 max).
- Jamais de pavé de 10 phrases.

## Token rules
- Reuse registry blocks over custom code.
- Read only needed file parts. No full-file dumps in chat.
- Report results in 1-3 lines.
- First reply of every session (new or resumed): end with one line suggesting the user type `/compact` (resumed chat) or `/clear` before a new topic.
- When the chat grows long or changes topic: suggest `/compact` again, in one line.
- Resumed chat: trust the summary. Do not re-read files already seen unless they changed.
- Load only the skills the current task needs.
- Search with grep, read file excerpts, never whole files unless required.
- Keep project state in `NOTES.md` (short). Read it on resume instead of rebuilding context; update it after each finished task.
