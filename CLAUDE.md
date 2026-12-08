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

## Formats sauvegardés
- « Ne jamais faire / Plutôt faire » : lire `formats/ne-jamais-faire/DA.md` et partir de `formats/ne-jamais-faire/template/`. DA identique, seuls texte et temps changent.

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

## CTA (toutes vidéos)
- User = coach (@alexisblq_coaching), Instagram + site internet, vend programmes + accompagnement transformation physique.
- CTA final doit pousser à l'action business, pas juste « enregistre » : promesse concrète liée au sujet + offre (programme perso / suivi transfo) + action claire (lien en bio vers le site, ou mot-clé en DM). Abonnement/enregistrement = bonus seulement.
- Court (~6 s face cam), désirable, crédible. Mot-clé DM = lié au sujet.

## Copie à l'identique (règle)
- Format « à l'identique » demandé → avant d'envoyer, comparer le rendu à l'original image par image (planche côte à côte : cadrage/zoom/hauteur buste-tête, typo, couleurs, positions, timing des animations). Corriger les écarts. Rendu = copie conforme.
- Rush filmé debout/autrement → recadrer pour même zoom et même hauteur tête/buste que l'original.

## Montage face cam (règle)
- ZÉRO blanc : tout s'enchaîne. Couper chaque pause > 0,12 s (seuil parole = p95 du plan − 30 dB), marges 0,03/0,05 s. Vérifier après coupe : aucun silence ≥ 0,15 s + transcription = tous les mots présents. Outil : top10-epaules/tools/tighten.py.
