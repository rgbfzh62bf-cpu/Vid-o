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

## Règles permanentes montage (user, NON négociables)
- Face cam : retirer TOUS les moments où l'user regarde hors caméra (en bas, sur le côté, lecture du script). Détection regard image par image (mediapipe) sur chaque plan gardé + contrôle visuel de la 1re seconde de chaque plan AVANT envoi. Jamais d'image figée pour masquer. Regard en début/fin de plan ou dans un blanc : toujours coupé (ou prise alternative). Micro-regard <0,3 s au milieu d'un mot : impossible à couper sans casser la phrase → chercher une autre prise, sinon le signaler à l'user.
- Plusieurs prises d'une même phrase : TOUJOURS la DERNIÈRE prise (la version que l'user préfère). Jamais deux fois la même phrase/le même mot. Contrôle OBLIGATOIRE avant chaque envoi : transcription de CHAQUE plan séparément, comparaison phrase entière avec les 3 plans précédents (outil top10-biceps-2/tools/audit.py, flag REDIT/DOUBLON) → zéro alerte avant envoi. Ne jamais se fier à la transcription d'une prise entière (whisper efface les répétitions).
- Aucun blanc : début/fin de plan et pauses internes > 0,25 s coupés. Détection voix à -58 dB (le bruit de pièce ≈ -75 dB ne compte PAS comme parole). Contrôle des blancs de chaque plan avant envoi.
- Aucun saut/bug : pas de plan minuscule (<0,4 s), pas de coupe en plein mot, pas de micro-coupe qui fait sauter la tête ; contrôle visuel de chaque raccord avant envoi.
- Chaque vidéo livrée = sa miniature livrée avec (format miniatures sauvegardé, cadre couleur, voir formats/miniatures/ sur les branches).

## Légendes Instagram (règle unique, TOUTES les vidéos, TOUS les formats — reprend les règles user 09/12, 18/12, 21/12)
- EXACTEMENT 3 phrases, rien de plus, jamais de pavé, TOUJOURS dans cet ordre :
  1. TOUJOURS EN PREMIER : CTA commentaire avec le mot-clé de la vidéo : « Commente « <MOT-CLÉ> » … » (jamais promettre d'envoyer quelque chose : l'user n'envoie rien).
  2. Résumé de la vidéo en 6 à 8 mots max, mot-clé principal en 1er mot (SEO Insta).
  3. 2e CTA différent (enregistre / partage à un pote / abonne-toi / lien en bio).
- Puis 5 hashtags EXACTEMENT (limite IG), les plus performants pour le sujet : mot-clé exact + 2 niche + 2 larges du domaine.
- Format stats de la vraie vie seulement : + 1 ligne « Sources : Auteur année (revue, PMID) ».
- AUCUN emoji. Une ligne vide entre chaque phrase et avant les hashtags. Donnée dans un bloc de code (copier-coller direct). Sauvegardée dans caption.txt du projet.
- LIVRAISON : à CHAQUE rendu envoyé (V1, V2… même une correction) = vidéo + miniature + légende dans le même message. L'user ne doit jamais les redemander.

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
