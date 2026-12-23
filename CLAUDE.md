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

## Token rules
- Reuse registry blocks over custom code.
- Read only needed file parts. No full-file dumps in chat.
- Report results in 1-3 lines.

## Légendes Instagram (règle unique user 21/12, TOUTES les vidéos, TOUS les formats — PRIME sur toute autre règle de légende : NOTES.md, DA, skills)
- EXACTEMENT 3 phrases, jamais de pavé, toujours dans cet ordre :
  1. « Commente « <MOT-CLÉ> » … » (jamais promettre d'envoyer quelque chose).
  2. Résumé de la vidéo en 6 à 8 mots max, mot-clé principal en 1er mot (SEO Insta).
  3. 2e CTA différent (enregistre / partage à un pote / abonne-toi / lien en bio).
- Puis 5 hashtags EXACTEMENT (limite Insta) : mot-clé exact + 2 niche + 2 larges.
- Format « stats de la vraie vie » seulement : + 1 ligne « Sources : Auteur année (revue, PMID) ».
- AUCUN emoji. Une ligne vide entre chaque phrase et avant les hashtags. Donnée dans un bloc de code, sauvegardée dans `caption.txt` du projet.
- LIVRAISON : à CHAQUE rendu (même une correction) = vidéo + miniature + légende dans le même message.

## Autonomie (toutes les vidéos)
- Reproduction d'un réel : copier à l'identique (typo, tailles, couleurs, trait, détourage, liseré, transitions, rythme), seul le sujet/la personne change.
- Agir en autonomie sur tout ce qui rend bien et reste qualitatif ; ne pas faire ce qui rendrait faux ou moche (ex. incruster l'utilisateur dans un fond d'une autre vidéo) et garder la version propre.
- Skills gratuits autorisés si besoin ; jamais de skills payants.
- Animations : garder la même mécanique/le même style que la vidéo de référence, mais adapter le contenu au sujet de l'utilisateur
  (ex. référence = bio Instagram qui se remplit → nous = checklist perte de poids qui se remplit). Jamais copier un visuel hors sujet.
- Prises : toujours face caméra. Tête baissée/sur le côté = l'utilisateur lit sa tablette → prise à rejeter, prendre une autre prise.
- Montage : couper les blancs/hésitations > 0,25 s à l'intérieur des phrases (petit jump cut OK), pour que ça enchaîne.
- Son : livrer à −14 LUFS (pic vrai ≤ −1 dB). Musique de fond si la référence en a une (≈ −14 dB sous la voix), CC0 via Freesound.
