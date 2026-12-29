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

## Sujets à débat (règle user 24/12, redite 28/12, TOUTES les prochaines vidéos, tous formats)
- But : maximum de vues et de commentaires « d'accord / pas d'accord ». Chaque sujet oppose deux camps, toujours lié à l'activité du user (coach sportif : muscu, sport, nutrition). Jamais deux fois le même sujet.
- Chercher aussi l'ACTUALITÉ (WebSearch) : au moins 1 sujet d'actu par semaine, info datée et vérifiée le jour du script.
- Structure : position tranchée, camp d'en face, preuve sourcée, conseil, question à deux camps, teaser. Format stats : la phrase signature passe avant tout. Format classement (user 29/12) : FIN SÈCHE sur le n°1, sans question ni teaser, et le n°1 est NOMMÉ dans les 3 dernières secondes, explications avant (les stats du 29/12 montrent que les gens partent dès la révélation) ; la question va dans la légende et le commentaire épinglé.
- TEST avant de donner un script (user 28/12, demandé plusieurs fois). Un « non » = réécrire, ne pas livrer :
  1. Quelqu'un peut-il répondre « pas d'accord » à la phrase forte ? Si tout le monde est d'accord, changer l'angle.
  2. Le spectateur se reconnaît-il (sa vie, son corps, sa salle, son assiette) ? Une stat sur les GENS plutôt qu'une étude de labo.
  3. Chaque phrase donne-t-elle envie d'entendre la suivante ? Phrases courtes, images concrètes, zéro ton de cours, une seule étude ou presque.
  4. La question finale se répond-elle en un mot, avec deux camps qui existent vraiment ?
- Compléments (règle user 29/12) : seulement ceux qu'on trouve à la base dans l'alimentation. Jamais de produit associé au dopage (boosters de testostérone, SARMs, stéroïdes…), même pour le critiquer.
- Position vraie et sourcée. On attaque une idée, jamais une personne ni un corps.
- Légende : la phrase 1 fait choisir un camp. Reste de la règle légende inchangé.
- Lire `SUJETS.md` avant de proposer, le compléter après chaque script.
- AVANT de donner un script : vérifier sur TOUTES les branches (git grep scripts, légendes, SUJETS.md) que ni le sujet NI LE MESSAGE n'ont déjà été tournés, et le dire au user (règle user 28/12).

## Scripts naturels (règle user 29/12, TOUS les scripts)
- On doit croire que le user a cherché ses phrases lui-même, jamais que c'est une IA. Écrire comme il parle au quotidien (ses messages) et dans ses vidéos : phrases complètes et simples, reliées par « en fait », « du coup », « par contre », « donc », « notamment » ; « Voici mon… », « place au top 3 » ; négation sans « ne ». Pas de phrase tronquée (« La whey troisième, t'es d'accord ? », « Voilà. ») : dire « est-ce que t'es d'accord avec moi ? ».
- Jamais « moi, je » / « moi, j'en » (user 29/12) : dire « je », « personnellement » ou « d'ailleurs ».
- Jamais « je suis coach » ni phrase qui le met en valeur (user 29/12), à l'oral, en légende ou en commentaire épinglé. Commentaire épinglé : simple, UNE question, réponse en un mot, sans dévoiler le n°1.
- Varier les mots quand une idée revient (user 29/12) : « je consomme », « je prends », « j'utilise », « ça fait partie de ma routine ».
- Appels à l'action À L'ORAL (user 29/12, PRIME sur le reste, tous formats) : ne rien imposer. Pas de « abonne-toi », « enregistre », « dis-moi en commentaire » : ça fait youtubeur. 1 maximum par vidéo, 2 au grand maximum, glissé dans une phrase utile (« garde ça en tête avant ton prochain achat », « je sais qu'il y en a qui vont pas être d'accord »). Les vrais appels vont dans la légende et le commentaire épinglé.
- Interdit : phrases toutes de la même longueur, slogans à la chaîne, « Et pourtant, … » répété, oppositions « ce n'est pas X, c'est Y », listes par trois, mots de cours (« études réunies », « produits analysés »).
- Naturel mais PROPRE (user 29/12) : jamais de mot vulgaire ou trop familier (« bouffe », « truc », « se faire insulter », « bah », « chelou »). Dire « les aliments », « les repas », « ce qu'on mange ». Ton d'un coach qui parle à un client.
- Mettre une image du quotidien (placard, plafond, midi) et un avis. Jamais d'anecdote inventée sur lui ou ses clients : lui en demander une vraie. Dire ce qu'il consomme ou fait vraiment, et ce qu'il ne fait pas (user 29/12).
- Vérifier CHAQUE affirmation à la source avant de donner le script, y compris les comparaisons : ne jamais comparer deux choses qui n'ont pas le même rôle (user 29/12, collagène et whey). Regarder aussi l'avis de Rudy Coia (rudycoia.com) sur muscu, compléments, nutrition ; un avis d'expert ne remplace pas une étude.
- Test : lire à voix haute. Une phrase qu'on ne dirait pas à un pote à la salle = réécrire. Les chiffres restent exacts.
- Au tournage, il peut reformuler : seuls chiffres, ordre et question finale sont fixes. Les sous-titres suivent ce qu'il a dit.

## Stats à 24 h (règle user 29/12, TOUTES les vidéos postées)
- Rappeler au user d'envoyer les stats de chaque vidéo 24 h après sa publication. Dès qu'il dit « posté » : noter vidéo + heure dans NOTES.md et programmer le rappel avec `send_later` (24 h après, `initiation: human_request`).
- 1re réponse de chaque session : regarder dans NOTES.md si une vidéo postée depuis plus de 24 h n'a pas ses stats, et les demander.
- Demander : capture d'écran vidéo de la page Statistiques (vues, durée moyenne, abandon, courbe de rétention, partages, enregistrements, abonnés gagnés).
- À réception : noter dans NOTES.md, comparer au top 10 épaules (25 916 vues, 34 s, 51 % d'abandon) et dire quoi changer.

## Trouver les formats qui marchent (but du user, 29/12)
- Un format qui marche : le refaire. Moyen : l'améliorer, une seule chose à la fois. Qui ne marche pas : le remplacer, et proposer d'autres formats à la place.
- Lire `FORMATS.md` avant de proposer une vidéo (seuils, statuts, idées). Le mettre à jour à chaque relevé de stats et dire au user le verdict : garder, améliorer ou remplacer.
- Ne pas proposer un format EN PAUSE sans raison nouvelle. Dire honnêtement quand la conclusion repose sur peu de vidéos.

## Formats sauvegardés
- « Les stats de la vraie vie » (RÈGLE user 28/12, PRIME sur toute règle contraire, dont « phrase signature = titre écran seulement » d'autres branches) : la vidéo commence TOUJOURS par cette phrase, DITE à l'oral, mot pour mot, en tout premier : « Les stats de la vraie vie que t'as complètement oubliées à cause des réseaux sociaux. » La stat choc vient juste après. Script sans cette phrase = pas livrable. Au montage : vérifier dans la transcription que la vidéo finale commence par elle ; si elle manque dans le rush, prévenir le user avant de monter.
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
