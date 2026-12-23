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
- RÈGLES SCRIPT « Les stats de la vraie vie » (user 20/12 et 22/12, à appliquer d'office, sans qu'il le redemande) :
  1. Sujet = celui teasé à la fin de la dernière vidéo du format. Le chercher sur TOUTES les branches via `gh api` (pas de `git fetch` complet : dépôt trop lourd). Jour sauté = le teaser reste dû.
  2. Tout fait dit à l'oral est vérifié À LA SOURCE avant livraison : Cochrane, méta-analyses, grandes revues (JAMA, Lancet), organismes officiels. API Europe PMC. Jamais de mémoire. Pas de source = on ne le dit pas. Chercher aussi les études qui contredisent.
  3. Le user doit passer pour un professionnel, jamais être pris en défaut : pas d'extrapolation (durée, population, poids ≠ gras, association ≠ cause). Tableau Sources + Limites en bas du script.
  4. Accroche choc parlée dès la 1re seconde, puis chaque phrase donne envie d'écouter la suivante. Phrase signature = titre écran seulement. Ton posé, tutoiement, zéro argot.
  5. Fin = question en commentaire + teaser du lendemain, noté dans le calendrier.
  6. Légende : 3 phrases (Commente « MOT-CLÉ », résumé 6-8 mots avec mot-clé en 1er, 2e CTA), ligne Sources, 5 hashtags, aucun emoji.
  - DA et gabarit : `formats/stats-vraie-vie/` (dernier montage de référence = `glucides/`, copier `glucides/tools`).
  7. Rush déposé = montage direct, puis livrer dans le même message : vidéo + miniature + légende.
- Jamais deux sujets identiques. Ajouter de nouveaux sujets au calendrier quand il reste moins d'une semaine.

## Sujets jamais répétés (user 22/12, TOUS formats, toutes vidéos)
- But du compte : vues et abonnés. Un thème peut revenir (nutrition, sport, méthode), un SUJET jamais.
- AVANT de proposer un sujet ou un script : lire `SUJETS.md`, puis vérifier via `gh api` les branches plus récentes que sa date. Au plus 1 conseil déjà donné ailleurs.
- APRÈS chaque script : ajouter le sujet dans `SUJETS.md`.
- Phrases impactantes (user 22/12) : scènes vécues où on se reconnaît, contraste violent. Jamais de petit conseil mou (« pose ta fourchette », « mange sans écran »). Le user mange du riz, pas des pâtes.

## Montage face caméra : règles obligatoires (user 22/12, TOUS formats)
- Phrase dite plusieurs fois, même ratée ou coupée au milieu : garder SEULEMENT la dernière prise complète. Un début de phrase suivi d'un blanc = prise ratée, jamais une « pause » à recoller.
- Avant livraison : retranscrire CHAQUE plan monté séparément (`kill-make-nutrition/tools/check_takes.py`). La transcription de la vidéo entière efface les doublons.
- Son : même qualité que les vidéos précédentes. Rush propre = ne pas toucher à la voix, seulement stéréo + volume -14 LUFS (chaîne de `kill-make-nutrition/tools/render_cam.py`), jamais de compresseur qui durcit. Bruit de fond audible (hotte, frigo) = `kill-make-nutrition/tools/denoise.sh` d'abord, puis comparer le timbre à une vidéo validée.
- Avant livraison, mesurer le fond entre les phrases dans la vidéo FINALE : la montée du volume (~+15 dB) rend audible un souffle invisible dans le rush. Fond au-dessus de -70 dB = `kill-make-nutrition/tools/hiss_gate.py` (empreinte du souffle) puis `clean_same_tone.py` (voix inchangée, à 0,5 dB près).
- Repérer les prises : `kill-make-nutrition/tools/rush_islands.py` (chaque morceau de voix transcrit seul).

## Formats sauvegardés
- « Ne jamais faire / Plutôt faire » : lire `formats/ne-jamais-faire/DA.md` et partir de `formats/ne-jamais-faire/template/`. DA identique, seuls texte et temps changent.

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
