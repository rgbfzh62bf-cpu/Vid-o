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
- « Top 10 du pire au meilleur » : `formats/top-10/DA.md`.
- Vidéo de réf déposée dans le Drive (« reprends les critères de viralité ») : suivre `formats/copier-reference/REGLE.md` (analyse → DA → script réadapté + guide tournage → montage → côte à côte réf | user).

## Règles montage (TOUJOURS, toute vidéo face cam)
- Zéro blanc : couper toute pause > 0,12 s (entre ET dans les phrases). Seuil silence = bruit de fond + 8 dB (garde les « s », « f »).
- Jamais de fin de phrase/mot coupée : prolonger chaque fin jusqu'à la vraie fin du son (+0,1 s), garder 0,09 s après chaque mot avant une coupe interne, jamais jeter un bout < 0,15 s (le coller au précédent). `top10-gras/tools/cut.py`.
- Zéro doublon : vérifier chaque plan (transcription par plan) pour repérer les phrases dites 2 fois.
- Zéro regard hors caméra : mesurer le regard image par image (mediapipe face landmarker, `top10-gras/tools/gaze_rush.py` : hors caméra = tête tournée > 17° ou iris décalé, ratio < 0,45 ; tête un peu tournée mais yeux caméra = OK). Vérifier à l'œil quelques images.
- Regard ailleurs en bord de plan : retirer l'IMAGE seulement (L/J-cut, `tools/vplan.py`), le son garde tous les mots ; combler avec l'image du plan voisin ou d'un silence face caméra proche. Jamais de mot coupé, jamais d'image figée.
- Prendre une autre prise si le regard part au milieu d'une phrase.

## Légendes Instagram (règle unique user 21/12, TOUTES les vidéos, TOUS les formats — PRIME sur toute autre règle de légende : NOTES.md, DA, skills)
- EXACTEMENT 3 phrases, jamais de pavé, toujours dans cet ordre :
  1. « Commente « <MOT-CLÉ> » … » (jamais promettre d'envoyer quelque chose).
  2. Résumé de la vidéo en 6 à 8 mots max, mot-clé principal en 1er mot (SEO Insta).
  3. 2e CTA différent (enregistre / partage à un pote / abonne-toi / lien en bio).
- Puis 5 hashtags EXACTEMENT (limite Insta) : mot-clé exact + 2 niche + 2 larges.
- Format « stats de la vraie vie » seulement : + 1 ligne « Sources : Auteur année (revue, PMID) ».
- AUCUN emoji. Une ligne vide entre chaque phrase et avant les hashtags. Donnée dans un bloc de code, sauvegardée dans `caption.txt` du projet.
- LIVRAISON : à CHAQUE rendu (même une correction) = vidéo + miniature + légende dans le même message.

## Contrôle qualité (TOUJOURS, toute demande, pour toujours)
- Avant d'envoyer quoi que ce soit : tout revérifier soi-même contre TOUTES les demandes de l'user (passées + actuelles). Un seul défaut = corriger, re-rendre, re-vérifier, en boucle jusqu'à nickel. Jamais envoyer « presque bon ».
- Vidéo : vitesse de parole constante du début à la fin (débit mesuré par phrase, vitesse ajustée par phrase) ; regard caméra vérifié aussi en haut/bas (blendshapes mediapipe eyeLookDown/Up/In/Out) + contrôle à l'œil de chaque alerte ; mots non coupés ; sous-titres calés ; aucun freeze ; comparaison réf.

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
