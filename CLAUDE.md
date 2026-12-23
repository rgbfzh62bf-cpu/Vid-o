# Vid-o — projets vidéo

Goal: pro video editing, min tokens.

## Always
- Caveman mode ON from first reply, every session. Follow `caveman` skill. Off only if user says "stop caveman" / "normal mode".
- Answer user in French.
- TESTER tout ce qui est mis en place (formules, protections, scripts, rendus) AVANT de dire "fini". Vérifier sur données réelles, effacer données test après. Rapporter ce qui est testé + ce qui ne l'est pas. Très important (réputation client).
- Libellés/textes dans les sheets : CLAIRS pour un client non-initié (mots simples, pas de jargon ni d'abréviations).

## Video work
Any video task (make, edit, cut, animate, caption, render, convert): load skills before acting.
1. `hyperframes` first — render contract + work loop.
2. `hyperframes-cli` for scaffold, preview, timeline edits, render.
3. `hyperframes-registry` before hand-building any effect, transition, title, caption, chart. Reuse blocks; don't rewrite.
4. `media-use` for music, SFX, voiceover, images, transcripts, colour grade.
5. `reverse-any-video` when user gives video to copy/recreate.
New skill needed? Use `find-skills`.

## Légendes Instagram (règle unique user 21/12, TOUTES les vidéos, TOUS les formats — PRIME sur toute autre règle de légende : NOTES.md, DA, skills)
- EXACTEMENT 3 phrases, jamais de pavé, toujours dans cet ordre :
  1. « Commente « <MOT-CLÉ> » … » (jamais promettre d'envoyer quelque chose).
  2. Résumé de la vidéo en 6 à 8 mots max, mot-clé principal en 1er mot (SEO Insta).
  3. 2e CTA différent (enregistre / partage à un pote / abonne-toi / lien en bio).
- Puis 5 hashtags EXACTEMENT (limite Insta) : mot-clé exact + 2 niche + 2 larges.
- Format « stats de la vraie vie » seulement : + 1 ligne « Sources : Auteur année (revue, PMID) ».
- AUCUN emoji. Une ligne vide entre chaque phrase et avant les hashtags. Donnée dans un bloc de code, sauvegardée dans `caption.txt` du projet.
- LIVRAISON : à CHAQUE rendu (même une correction) = vidéo + miniature + légende dans le même message.

## Token rules
- Reuse registry blocks over custom code.
- Read only needed file parts. No full-file dumps in chat.
- Report results in 1-3 lines.
- First reply every session (new or resumed): end with one line suggesting user type `/compact` (resumed chat) or `/clear` before new topic.
- Chat long or topic changes: suggest `/compact` again, one line.
- Resumed chat: trust summary. Don't re-read seen files unless changed.
- Load only skills current task needs.
- Search with grep, read excerpts; never whole files unless required.
- Keep project state in `NOTES.md` (short). Read it on resume instead of rebuilding context; update after each finished task.