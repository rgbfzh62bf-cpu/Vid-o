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

## Crédits RunComfy (payants, budget limité)
- Avant toute génération : lister les images/clips strictement nécessaires + coût estimé, en se basant sur l'analyse détaillée de la vidéo réf.
- Une génération = un besoin précis et vérifié (pose, mouvement, cadrage identiques à la réf). Jamais de lots « pour choisir ».
- Vérifier chaque résultat avant de lancer le suivant. Préférer le gratuit (montage, boucle, inversion, recadrage, peinture/overlay) à une nouvelle génération.
- Mouvements : toujours revoir la vidéo réf avant de choisir un mouvement ; ne lancer que quand on est sûr que c'est le bon (identique à la réf). Jamais 10 essais pour en garder 1.
- Viser l'identique au moindre détail dès le 1er essai : ça évite les erreurs et les régénérations.
- User a rechargé 10 € le 11/12 « pour la dernière fois » : budget à tenir.

## Formats sauvegardés
- « Ne jamais faire / Plutôt faire » : lire `formats/ne-jamais-faire/DA.md` et partir de `formats/ne-jamais-faire/template/`. DA identique, seuls texte et temps changent.

## Légendes Instagram
- Toujours écrire une légende Insta pour chaque vidéo livrée. Mot clé principal en 1er mot de la légende (SEO Insta), puis accroche, corps court, CTA, hashtags.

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
