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
- Chaque chiffre/fait doit être vérifié par des études (sources listées dans le script).
- Format « Stats de la vraie vie (oubliées à cause des réseaux) » : reprendre le sujet teasé à la fin de la vidéo précédente.
- Ton (user 20/12) : professionnel, posé, zéro argot (« mais genre », « foutue »…). Chaque phrase = un fait fort et vérifié qui donne envie de rester. Format stats = ~2 000 vues vs 25-30 k sur d'autres : viser l'accroche choc dès la 1re seconde.
- Chaque vidéo de la série = format « Les stats de la vraie vie » (`formats/stats-vraie-vie/DA.md`), sujet différent chaque jour. Accroche fixe mot pour mot : « Les stats de la vraie vie que t'as complètement oubliées à cause des réseaux sociaux. »
- MONTAGE IDENTIQUE à chaque vidéo de la série (user 15/12) : même DA, même montage, seul le sujet change. Partir TOUJOURS de `formats/stats-vraie-vie/template/` (README = étapes + outils).
- Intro : les 4 images de fond restent jusqu'à la fin de « réseaux sociaux », puis COUPE DIRECTE au plein cadre (comme protéines), calée sur la coupe de prise.
- DA visuelle = reel de référence, valeurs mesurées dans DA.md (encadré 485x862 cadrage large, plein cadre visage ≈495 px, vignettes 392x525, zoom final x1.55 sec, sous-titres 70 px Poppins Bold). Ne pas modifier.
- FORMAT FIGÉ (user 15/12) = la série est « la même vidéo, seul le sujet change » : on ne change QUE le sujet et les 4 images de la mosaïque, tout le reste identique (outils du template, aucun réglage à refaire). Coupes : entre phrases = blancs coupés (~0.25 s) ; dans une phrase = seulement les longs blancs (≥0.6 s → 0.3 s), sinon phrase intacte ; accélération globale x1.08 (atempo) ; coupes brutes.
- MUSIQUE DE FOND (user 16/12) : chaque vidéo du format = petite musique chill très basse sous la voix. Style FIXE lo-fi hip hop chill, morceau DIFFÉRENT à chaque vidéo, très proche de la réf : suivre `formats/stats-vraie-vie/musique/README.md` (réf + liste des morceaux déjà utilisés). Catalogue HeyGen gratuit (`media-use resolve --type bgm`, connecté), morceau ≥ durée vidéo, puis `tools/music.py <track>` (-30 LUFS, fondus) → assets/bgm.wav, <audio id="bgm"> dans build.py.
- Décor face cam habituel = même angle + LAMPE au-dessus : tout détourage retire la lampe avec `template/tools/rvm.py` (zone lampe par défaut). Garder et améliorer ces outils, jamais les perdre.
- RÈGLE ABSOLUE « stats de la vraie vie » (user 15/12) : TOUT ce que le user dit doit être vrai et vérifié. Chaque affirmation de fait (chiffre, conseil, « les études montrent ») = source sûre LUE à la source (méta-analyse, étude PubMed, organisme officiel), notée dans le tableau Sources du script. Jamais extrapoler au-delà de ce que dit l'étude (bornes, population). Pas de source = on ne le dit pas. Seules la phrase « réseaux » et la clôture peuvent être une opinion. Avant de livrer : relire phrase par phrase, signaler les limites (petit échantillon…), et viser le plus pertinent/utile pour le spectateur. Études : API Europe PMC (www.ebi.ac.uk/europepmc/webservices/rest), PubMed/PMC = captcha.
- Légende Insta de chaque vidéo de la série : TOUJOURS une section « 📚 Sources » listant chaque étude citée (auteurs, année, revue, PMID ou lien) → le public voit que ça sort d'une étude, pas de l'avis du user.
- Jamais deux sujets identiques. Ajouter de nouveaux sujets au calendrier quand il reste moins d'une semaine.

## Zooms (user 20/12, TOUS formats, toutes vidéos)
- JAMAIS de zoom avant puis arrière (punch qui relâche, respiration qui redescend). Entre deux changements d'angle (coupe sèche), l'échelle ne fait que monter ou rester. Logique dans `avant-apres/tools/build.py` et `sommeil/tools/build.py` (bloc RÈGLE 20/12).

## Outils : 100 % GRATUIT (règle user 14/12)
- Jamais d'outil ou d'API payant. Chercher et installer librement tout outil/skill/modèle gratuit (find-skills, pip, modèles open source) pour le meilleur résultat.
- Détourage vidéo : `proteines/tools/rvm.py` (RobustVideoMatting ResNet50 onnx, local, ~1 s/image CPU, sans liseré). BiRefNet (`tools/cutout.py`) = secours pour image fixe.

## Formats sauvegardés
- Série face caméra quotidienne : DA « Les stats de la vraie vie », lire `formats/stats-vraie-vie/DA.md`.
- « Ne jamais faire / Plutôt faire » : lire `formats/ne-jamais-faire/DA.md` et partir de `formats/ne-jamais-faire/template/`. DA identique, seuls texte et temps changent.

## Miniature (OBLIGATOIRE)
- Toute vidéo livrée avec un titre (format donné par l'user ou vidéo proposée) = livrer la miniature EN MÊME TEMPS que la vidéo.
- Image tirée du rush : user neutre, léger sourire, bouche fermée, regard caméra, pas trop zoomé (buste visible), index levé si possible, rien de flou.
- RÈGLE : 1 FORMAT = 1 DA DE MINIATURE, toujours la même. Format déjà fait → reprendre EXACTEMENT sa DA (lire `formats/miniatures/DA-formats.md`), seuls la photo (bonne image de la vidéo) et le texte changent. Nouveau format → proposer une planche de DA, l'user choisit, puis l'ajouter à DA-formats.md. Jamais la même DA pour 2 formats différents. Chaque choix validé → enregistré immédiatement dans DA-formats.md.
- Tête / personnage TOUJOURS NET, jamais flou (c'est ce qu'on met en avant). TOUJOURS la vraie tête de la vidéo : JAMAIS de modèle IA qui redessine le visage (facefix/GFPGAN interdit). Source floue → choisir l'image où la tête est la plus grande et nette (vue reel plein écran > vue Publications), upscale Real-ESRGAN + UnsharpMask léger, vérifier en zoom.
- Toujours : fond flouté, détourage très propre sans halo, textes dans la zone visible du profil Insta, 3:4 ET 4:5 (titres ≥ y 340, rien sous y 1590 sur 1920 ; vérifier avec ffmpeg crop=1080:1350:0:285), visage jamais couvert.
- Moment choisi par Claude ; ne changer de moment que si l'user le demande.

## Légendes Instagram
- LIVRAISON FINALE de chaque vidéo « stats de la vraie vie » = 3 éléments dans le même message, toujours : vidéo + photo de couverture + légende. Couverture : DA jaune/noir `face-cam/couvertures/` (ajouter une ligne dans `C` de render.js : f, tag = domaine, kw = mot clé, size, q = question ; `node render.js` ; envoyer le PNG 1080×1920). COUVERTURES IDENTIQUES (user 16/12) : même gabarit, même encadré, même taille/zoom à chaque fois → size:158 TOUJOURS (mot clé sur 1 ligne ; seulement si trop long, 2 lignes à 122 comme séries×reps). Ne changer que tag, kw, q. Vérifier par planche côte à côte avec les précédentes.
- RÈGLE LIVRAISON (user 18/12, TOUTES les vidéos, TOUS les formats) : À CHAQUE rendu envoyé (V1, V2, V3… même une simple correction) = TOUJOURS 3 éléments dans le même message : vidéo + MINIATURE (fichier envoyé à nouveau à chaque rendu) + légende Insta complète. Le user ne doit jamais les redemander.
- RÈGLE LÉGENDE (user 18/12, PRIME sur toute autre règle de légende) — TOUTES les vidéos, TOUS les formats (face cam, Top 10, ne jamais faire, personnages…), toujours ce format, rien de plus :
  1. Résumé de la vidéo en UNE phrase de 6 à 8 mots MAX, mot-clé principal en 1er mot (SEO Insta).
  2. CTA commentaire : « 💬 Commente « <MOT-CLÉ DE LA VIDÉO> » … » ou « 💬 Commente « CHANGEMENT » … ».
  3. Un 2e CTA différent (enregistre / partage à un pote / abonne-toi…).
  4. (Format stats de la vraie vie seulement) 1 ligne « 📚 Sources : Auteur année (revue, PMID) · … ».
  5. Hashtags : 5-8, ceux qui marchent le mieux sur Instagram pour la niche fitness/nutrition FR (#musculation #fitness #nutrition #sport + 2-4 du sujet).
- Jamais de pavé.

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
