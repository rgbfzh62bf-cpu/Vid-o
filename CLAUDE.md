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

## Contrôle qualité (RÈGLE ABSOLUE, chaque vidéo)
- UNE seule version envoyée, prête à poster. Jamais de versions multiples / brouillons.
- Avant envoi, tout vérifier et re-vérifier : synchro voix/lèvres (segments au frame près, durées vidéo = audio), chaque sous-titre et chaque carte calés sur le mot dit (écart ≤ 0,1 s, mesuré par transcription du rendu final), aucun mot manquant/répété, orthographe, marges, fin, son -14 LUFS.
- Comparer image par image avec l'original : tout doit être identique (mise en page, timing, style).
- Regard : JAMAIS une image où l'user ne regarde pas la caméra (même 1 frame, même aux raccords). Détection regard (mediapipe) sur tout le rendu + coupe/autre prise. Jamais d'image figée pour cacher.
- Illustrations : chaque image doit montrer EXACTEMENT l'exercice nommé (matériel, position, prise). Vérifier chaque image en grand vs le nom avant montage.
- Doute ou point non vérifiable → corriger ou le signaler, ne pas envoyer.

## Légendes Instagram (règle unique user 21/12, TOUTES les vidéos, TOUS les formats — PRIME sur toute autre règle de légende : NOTES.md, DA, skills)
- EXACTEMENT 3 phrases, jamais de pavé, toujours dans cet ordre :
  1. « Commente « <MOT-CLÉ> » … » (jamais promettre d'envoyer quelque chose).
  2. Résumé de la vidéo en 6 à 8 mots max, mot-clé principal en 1er mot (SEO Insta).
  3. 2e CTA différent (enregistre / partage à un pote / abonne-toi / lien en bio).
- Puis 5 hashtags EXACTEMENT (limite Insta) : mot-clé exact + 2 niche + 2 larges.
- Format « stats de la vraie vie » seulement : + 1 ligne « Sources : Auteur année (revue, PMID) ».
- AUCUN emoji. Une ligne vide entre chaque phrase et avant les hashtags. Donnée dans un bloc de code, sauvegardée dans `caption.txt` du projet.
- LIVRAISON : à CHAQUE rendu (même une correction) = vidéo + miniature + légende dans le même message.

## Formats sauvegardés
- « Ne jamais faire / Plutôt faire » : lire `formats/ne-jamais-faire/DA.md` et partir de `formats/ne-jamais-faire/template/`. DA identique, seuls texte et temps changent.
- « Top 10 du pire au meilleur » : lire `formats/top10/DA.md` (DA + structure de script + règle CTA) et partir de `formats/top10/template/`.
- CTA : exos/classements = enregistre + abonne + mention coach + lien bio ; alimentation/transfo/histoire = vente suivi directe.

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
