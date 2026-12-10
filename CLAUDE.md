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

## Règle permanente : vidéo envoyée = copie à l'identique
- User envoie une vidéo (Drive) = refaire CE format à l'identique, sans qu'il le redemande : même mise en page, mêmes animations, mêmes timings, même rythme, mêmes couleurs/polices.
- Seuls changent : le personnage (= l'user : face cam, ou perso dessiné `formats/bonhomme-dessine/template/perso/perso_ref.png` si la réf est en dessin), le texte réécrit, la fin (CTA = site internet + abonnement, jamais « programme »).
- Monter tout de suite, sans attendre le rush : voix temporaire calée sur le script, puis remplacer par la voix user dès qu'elle arrive.
- Boucle obligatoire : comparer image par image réf vs montage (planches côte à côte aux mêmes instants), corriger, recomparer, jusqu'à identique ou quasi. Ne jamais livrer avant.

## Règle permanente : zéro dépense
- Jamais rien de payant (RunComfy, crédits HF, API payantes…). Ne jamais demander de recharge : l'user refusera toujours. Se débrouiller avec le gratuit (dessins existants, génération locale CPU, montage/retouche, SVG/emojis).
- SEULE EXCEPTION (user 07/12) : RunComfy nano-banana edit pour les dessins du perso exact (`perso/rc.py` + perso_ref.png). Le gratuit local (SD + IP-Adapter) a été jugé moche : ne plus le proposer. Si solde insuffisant : dire que la vidéo attend le crédit, sans insister.

## Règle permanente : légende de publication
- À chaque vidéo livrée, envoyer aussi : un call to action, le résumé de la vidéo en une phrase très courte (quelques mots), et les hashtags les plus pertinents + qui marchent le mieux sur Instagram (vérifier par recherche web : tendances, comptes et réels qui performent).
- Légende COURTE (user 09/12) : 3 lignes max, phrases brèves.
- Instagram limite à 5 hashtags par réel (depuis 12/2025) : donner les 5 meilleurs (mix 1-2 larges + spécifiques au sujet + 1 FR).

## Formats sauvegardés
- « Ne jamais faire / Plutôt faire » : lire `formats/ne-jamais-faire/DA.md` et partir de `formats/ne-jamais-faire/template/`. DA identique, seuls texte et temps changent.
- « Bonhomme dessiné » (perso dessiné = user) : lire `formats/bonhomme-dessine/DA.md` et partir de `formats/bonhomme-dessine/template/`. Si la réf diffère (ex. variantes de pompes), copier la réf à l'identique et garder seulement le perso.
- RÈGLE : toute vidéo format dessin = TOUJOURS le perso exact de `perso_ref.png` (vidéo abdos/obliques du 06/12) : mêmes boucles/mulet, moustache, bouc, gris dessiné, short noir. Jamais un autre bonhomme.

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

## Règle permanente : muscles = anatomie exacte
- Toute étiquette « X % MUSCLE » : la flèche/pointillé finit PILE sur ce muscle du perso affiché à cet instant (biceps = face avant du bras, avant-bras = entre coude et poignet, trapèzes = haut du dos/base du cou, dorsaux = côtés du dos sous l'aisselle, brachiaux = côté externe du bras au-dessus du coude). Zooms et cercles = même muscle.
- Si la réf se trompe, on corrige (anatomie juste > copie). Vérifier chaque étiquette sur snapshot avant livraison.
- Tout ce qui est juste/logique dans la réf (dessins, poses, animations, couleurs, tailles de zones, moments) = copié AU DÉTAIL PRÈS (user 10/12). Seuls écarts permis : perso = celui de l'user, erreur de la réf (on montre toujours le muscle dont la voix parle), CTA.

## Règle permanente : copie IDENTIQUE au détail près (user 10/12, toutes les vidéos)
- Une vidéo virale l'est grâce aux détails : tout détail visible de la réf est refait pareil. Ex. : étoile qui scintille, silhouette vue de dos si la réf est de dos, loupe = gros plan anatomique du muscle avec ses fibres si la réf le fait, inclinaison exacte de la barre, taille exacte du perso, couleurs, tailles de zones, timings.
- Seuls écarts : perso = celui de l'user ; CTA = site + abonnement ; erreur logique de la réf corrigée (ex. on montre le muscle dont on parle). Dans le doute : demander oui/non à l'user.
- Avant livraison : lister soi-même chaque écart restant vs réf et le corriger ; ne jamais livrer avec un écart connu non validé par l'user.
