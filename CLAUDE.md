# Vid-o — projets vidéo

Goal: professional video editing, minimum tokens.

## Always
- Caveman mode ON from first reply, every session. Follow the `caveman` skill. Off only if user says "stop caveman" / "normal mode".
- Answer user in French.
- SOURCES OBLIGATOIRES (toutes les vidéos, tous les sujets, même créatifs) : chaque chiffre/fait vérifié par WebSearch AVANT d'écrire, sur sources très connues et fiables uniquement (ANSES, OMS, INSERM, HAS, Santé publique France, PubMed / méta-analyses, ISSN, ACSM, NSCA, revues type BJSM). Jamais blogs, marques, sites peu connus. Sources (URL) en bas du script + données en chat.
- Chaque vidéo = sujet différent, jamais répété (vérifier calendrier + scripts existants).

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
- Teaser de fin = sujet du lendemain (règle) : le « Demain, on parle X » annoncé en fin de vidéo DEVIENT la vidéo du jour suivant. À l'ouverture : « Aujourd'hui on est <jour> : vidéo du jour = X (annoncée hier) ». Mettre à jour CALENDRIER.md dès qu'un teaser est fixé.
- Jamais deux sujets identiques. Ajouter de nouveaux sujets au calendrier quand il reste moins d'une semaine.

## Formats sauvegardés
- « Ne jamais faire / Plutôt faire » : lire `formats/ne-jamais-faire/DA.md` et partir de `formats/ne-jamais-faire/template/`. DA identique, seuls texte et temps changent.

- Série face caméra : DA FIGÉE (validée 14/12, protéines V8). Lire `formats/face-cam/DA.md`, partir de `formats/face-cam/template/` (WORKFLOW.md). Seuls texte, temps et couleur d accent changent (accent = couleur du haut, tools/accent.py).

## Format Instagram (toutes les vidéos)
- 1080×1920 (9:16). Tout texte/élément important doit rentrer à la fois : (1) dans l'aperçu du fil 4:5 recadré au centre (y 285→1635) et la grille profil 3:4 (y 240→1680) ; (2) en plein écran, hors interface IG (zone sûre Reels : y 288→1248, x 120→888, `check --safe-zone reels` à 0 avertissement). Rien ne déborde, rien coupé par l'interface.

## Hook (toutes les vidéos)
- Dès la 1re image : mot-clé fort en grand (sujet, couleur d'accent) + promesse concrète/curiosité (« le chiffre exact », « l'erreur que tout le monde fait »…), lisible sans le son. Le titre écran complète la phrase dite, ne la répète pas. Proposer 2-3 hooks, appliquer le meilleur. Mots-clés parlants mis en accent dans les sous-titres pour garder l'attention.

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
- First reply of every session (new or resumed): end with one line suggesting the user type `/compact` (resumed chat) or `/clear` before a new topic.
- When the chat grows long or changes topic: suggest `/compact` again, in one line.
- Resumed chat: trust the summary. Do not re-read files already seen unless they changed.
- Load only the skills the current task needs.
- Search with grep, read file excerpts, never whole files unless required.
- Keep project state in `NOTES.md` (short). Read it on resume instead of rebuilding context; update it after each finished task.
