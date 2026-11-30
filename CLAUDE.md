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