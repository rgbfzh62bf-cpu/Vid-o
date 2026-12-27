# Alexis Coaching — règles du site

S'applique à TOUTE demande sur le site, la page de liens, les textes, les visuels.

## Ton et posture (toujours)
- Professionnel, rassurant, humain. Le visiteur doit penser : « je suis au bon endroit, c'est le coach qu'il me faut ».
- Tutoiement, phrases simples, chaleureuses, jamais agressives ni « vendeuses ».
- Toujours lever les peurs : débutant, manque de temps, pathologie, motivation, budget.
- Mettre en avant : sur-mesure, accompagnement, disponibilité 6/7, expérience terrain, diplôme vérifiable.

## Garde-fous
- Ne jamais inventer de chiffres, avis clients, résultats ou garanties.
- Santé : « adapter », « avec l'avis de ton médecin / kiné ». Jamais « soigner » ou « guérir » (CQP Instructeur Fitness).
- Pas de numéro de téléphone sur le site (seulement mentions légales).

## Faits validés
- Bilan chaque semaine : confirmé par Alexis.
- Alexis Bloqué, coach sportif, auto-entrepreneur. SIRET 990 253 981 00015.
- CQP Instructeur Fitness. Carte pro 07825ED0287 (préf. Yvelines, exp. 18/09/2030).
- Parcours sportif : golf 7 ans, foot 5-6 ans, volley 1 an, tennis 1 an, aïkido 1 an, puis musculation 8 ans (depuis 2018), force athlétique 3 ans. Disponible 6/7. Recontact sous 24 h.
- Photo d’accueil : coach.jpg (en salle, casque, t-shirt SPC ; crédit photographe en filigrane coupé).
- Avant / après RÉACTIVÉ (26/11) : parcours.jpg = 2018, 52 kg ; maintenant.jpg = 2026, 73 kg (miroir, recadrée 600×800 depuis la photo d’Alexis, métadonnées retirées) ; pastille +21 kg.
- Formule 1 Programmation sur mesure : 160 €/mois. Formule 2 Programmation + Nutrition : 200 €/mois.
- Suivi sur l'appli Athlyse (App Store : https://apps.apple.com/fr/app/athlyse/id6759957694 ; Google Play : https://play.google.com/store/apps/details?id=com.athlyseapp).
- Appel découverte gratuit, 30 min, visio Google Meet via Calendly : https://calendly.com/alexisbloquecoaching/30min
- Instagram : @alexisblq_coaching.
- Médiateur de la consommation : CM2C (www.cm2c.net), adhésion payée.
- Paiement : virement bancaire uniquement, mensuel à l’avance. Sans engagement, chaque mois commencé dû, pas de remboursement. Rétractation 14 j (prorata si démarrage anticipé). CGV : cgv.html.
- Domaine : alexis-coaching.fr (Hostinger, payé 3 ans, jusqu’en 2029).
- E-mail pro : alexis.bloquecoaching@gmail.com .

## Design
- DA D’ALEXIS (26/11, il se dit « très maniaque ») : TOUT doit être carré, rangé, aligné au pixel. Blocs côte à côte = même hauteur, bords haut et bas alignés (ex. onglets/légende du téléphone alignés sur le haut de la 1re carte et le bas de la dernière). Changer d’onglet ou de version ne doit jamais faire bouger la page (hauteurs fixes). Vérifier par mesure (getBoundingClientRect) sur 320/375/390/430/600/768/1024/1440 avant de montrer. Agrandir un bloc est autorisé pour aligner.
- RÈGLE D’ALEXIS (26/11) : le site doit être fait pour ordinateur, tablette ET téléphone, avec RIEN qui change d’une version à l’autre : même contenu, mêmes textes, mêmes boutons, mêmes infos partout (jamais de contenu caché ou raccourci sur une taille d’écran). Seule la disposition s’adapte à la largeur. Toujours vérifier les 3 (téléphone 320-430 px, tablette 768 et 1024 px, ordinateur 1440 px).
- RAPPELÉ PAR ALEXIS (26/11, 2e fois, à appliquer SANS qu’il le redise) : CHAQUE changement (texte, photo, rubrique, bouton) doit être adapté ET vérifié sur téléphone, tablette et ordinateur avant de le montrer : mesure sur 320, 375, 390, 430, 600, 768, 1024, 1440 px (débordement, alignement, boutons, recadrage). Jamais de modif faite pour une seule taille d’écran.
- Gras : uniquement pour les titres (ex. intitulés de la liste « L’appli », noms de sports). Jamais une ligne isolée en gras au milieu d’une liste ou d’un texte.
- PHOTOS : à CHAQUE photo reçue (site, vidéo, autre), la recadrer soi-même et vérifier le rendu sur téléphone ET ordinateur avant de proposer.
- TOUJOURS vérifier le rendu téléphone (320, 375, 390, 430 px) en plus de l’ordinateur : aucun débordement horizontal, boutons faciles à toucher.
- Logo : logo.png (transparent, NON utilisé dans l’en-tête : Alexis préfère le nom en texte) / logo.jpg (haltère bleue + ALEXIS COACHING). Favicon « AC » au centre de l’haltère (disques bleus de chaque côté) favicon*.png / apple-touch-icon.png, partage réseaux partage.jpg.
- Bleu nuit #0B1628, blanc, accent bleu #5B9BEF. Polices : Big Shoulders Display / Manrope / JetBrains Mono.
- Ordre de page : Qui suis-je → Approche → Appli → Tarifs → FAQ → Appel (= « Commencer », fin de page). Formulaire de contact SUPPRIMÉ (26/11, choix d’Alexis : doublon avec le bloc appel) ; boutons « Choisir cette formule » → #appel. FAQ réduite à 6 questions.

## Avant mise en ligne
Voir `MISE-EN-LIGNE.md` (médiateur de la consommation obligatoire, hébergeur, formulaire Netlify, Calendly, adresse mail coaching).

## Aperçu claude.ai
Images en fichiers séparés = cassées dans l’appli d’Alexis. Publier un aperçu avec images inlinées (data URI) depuis le scratchpad vers les URL existantes : site https://claude.ai/artifact/RrFDYNC85ithxauYMMkANm , liens https://claude.ai/artifact/1XBNvJcfkLxQxs3YXXKiZj . Le repo garde les chemins relatifs.

## Mise en ligne
RÈGLE D’ALEXIS : ne rien envoyer (push = mise en ligne Netlify) tant qu’il n’a pas dit que la série de modifications est terminée. Montrer en aperçu, committer en local, puis UN push à son feu vert.
IMPORTANT : crédits Netlify limités. 25/11/2026 : quota gratuit épuisé, Alexis est passé sur l’offre Personal (9 $/mois, 1 000 crédits) pour débloquer ; résilié, repasse en gratuit le 24/12/2026. REGROUPER les modifs, demander validation, puis UN SEUL push par série de changements.
Hébergeur définitif : Netlify (choix d’Alexis : sécurité avant tout, badge « Powered by Netlify » accepté). En-têtes de sécurité via _headers (build.py).
Netlify déploie le dossier `site-en-ligne/` depuis la branche `claude/exciting-newton-swewu8`. Après CHAQUE modif du site : `python3 site/build.py`, commit, push.

## État en cours (pour une nouvelle discussion)
- 26/11 (soir, EN LIGNE au « go ») : relecture juridique faite par Claude à la demande d’Alexis (« je te fais confiance ») : mentions légales (EI, adresse Netlify d’après ses contrats : 101 2nd Street Suite 575 SF CA 94105 ; Netlify ne publie pas de téléphone ; RGPD complet prospects/clients, données santé = consentement explicite, prestataires + transferts US, droits) ; CGV (nutrition ≠ médecin/diététicien, majeurs, facture, Athlyse tiers, photos/vidéos confidentielles). Polices auto-hébergées (site/fonts, copiées par build.py) : plus aucun appel à Google. RC Pro : oui (confirmé par Alexis), mentionnée dans les CGV art. 7 sans nom d’assureur.
- 26/11/2026 : TOUT EN LIGNE (commit 035f23a), vérifié par Alexis sur son téléphone. Reste côté Alexis : relecture mentions légales (paragraphe données réécrit : Calendly + mails), lien bio Instagram, 2FA.
- Modifs NON en ligne sauvegardées sur la branche `claude/sauvegarde-alexis` (Netlify ne la déploie pas). Nouvelle discussion : `git fetch origin claude/sauvegarde-alexis && git merge FETCH_HEAD` sur `claude/exciting-newton-swewu8`, puis push UNIQUEMENT au feu vert d'Alexis.
- Contenu : maquettes téléphone Athlyse dans les formules, boutons App Store + Google Play, gras harmonisé, sports en étiquettes, règles /compact. Page liens : vrais logos (Apple, Google Play, Athlyse, Instagram, Mail, appel), formules sans prix (« 2 formules · sans engagement »), photo avatar.jpg = tête entière découpée dans coach.jpg.
- Lien Google Play d'Athlyse ajouté (https://play.google.com/store/apps/details?id=com.athlyseapp). Attendre les autres retours du créateur d'Athlyse (call avec son pote), puis tout envoyer en UN push au « go ».
- Netlify : environ 925 crédits au dernier relevé ; passage à l'offre gratuite le 24/12/2026.

### Projet « Fondations · force athlétique » (brouillon, pas sur le site)
- RÈGLE : on travaille dessus, RIEN sur le site. Quand Alexis dit que tout est bon, LUI DEMANDER s’il veut le mettre en ligne ou non.
- Nom validé : « Fondations » (jamais le mot « débutant »). Aperçu : brouillons/apercu-programme.html → https://claude.ai/artifact/XedtcFqK8iEr3tjkrsaN8t
- 2 versions 3 jours / 4 jours, 29 € chacune (prix changé par Alexis le 26/11, avant 39 €), pas de pack. Alexis veut une rubrique de vente sur le site. Afficher « Paiement unique · accès illimité », ne jamais parler d'abonnement ni de « à vie ».
- Public : débuter sans s'engager dans un coaching (ne jamais parler d'argent), puis coaching quand on stagne.
- Livraison : CHANGÉ le 26/11 → via l’appli Athlyse (choix d’Alexis). Ancien : fichier Google Sheets / .xlsx (sert de base). Build : brouillons/build_v2.py + build_prog.py → Fondations-force-athletique-{3,4}-jours.xlsx. 1RM saisi une fois, 4 semaines, puis retour S1 avec +2,5 kg par bloc.
- Ne jamais dire publiquement que le programme s'inspire d'autres coachs. Ne jamais modifier les fichiers Drive partagés par d'autres.
- Google Sheets natifs (Drive d’Alexis, privés) : 3 j https://docs.google.com/spreadsheets/d/1E0UkcjXFiR4KBE55Hm_lQpc2iQAFIuLuRmTiAITR1_M/edit · 4 j https://docs.google.com/spreadsheets/d/1asLSPusmlUe-kSLbifOTyEoNqGRvt38thjciWOrOkKE/edit (créés depuis les xlsx ; lien client = remplacer /edit par /copy).
- RÈGLE Drive : à chaque nouvelle version d’un Sheets Fondations, mettre soi-même l’ancienne à la corbeille (accord d’Alexis). Ne jamais toucher aux fichiers partagés par d’autres.
- Tonnage : récap par mouvement (S/B/D, variantes comprises) en fin de séance ; renfo hors tonnage. Pas de compteur de répétitions (seul le tonnage compte). Séries identiques S1→S4 (pas de série en plus, choix d’Alexis) : seule la charge monte, en kg par semaine (règle d’Alexis) : squat +5, développé couché +2,5, soulevé de terre +7,5 (variantes comprises) ; bloc +2,5 kg. Colonne JOUR = « JOUR n » seul (vertical, pas de thème). Partie fixe = JOUR + EXERCICE (colonnes A:C), aucune case fusionnée à cheval sur la limite. RPE = RESSENTI sur 10 (règle d’Alexis), jamais « répétitions en réserve » ni RIR ; renfo = RPE 8. ORDRE dans chaque séance : squat → développé couché → soulevé de terre, puis renfo. 3 jours : J1 squat + DC, J2 SBD léger (volume), J3 SBD lourd (RPE plus haut). Volume calé sur la semaine d’Alexis chez Ciel : ~5 séries par mouvement principal (3 et 4 jours).
- Tableur : MES 1RM resserré (A:G) en 2 cartes : TES 1RM + total S·B·D, BLOC EN COURS (bloc = D14). BILAN resserré pareil (B:F, titre au bout du tableau). RÈGLE : tout aligné (titre, trait bleu, tableaux finissent au même bord), hauteurs de lignes régulières, vérifier téléphone + ordi. Thème C (fond bleu nuit autour, tableaux clairs, en-tête et résumé bleu nuit, accent bleu). THEME=B = fond blanc, en-tête bleu nuit.
- TEST rubrique « Programmes » (26/11) : section #programmes après les tarifs coaching (2 cartes 3 j / 4 j à 29 €) + bouton « Programmes Fondations » sur la page liens, publiés SEULEMENT sur les aperçus. Livraison prévue via Athlyse (choix d’Alexis 26/11) ; visuel brouillons/fondations-athlyse.jpg (montage sur ath-seance.jpg, source fondations-athlyse-montage.html). Générateur : brouillons/test-rubrique-fondations.py <dossier site> <sortie>. Le vrai site n’est pas modifié. Boutons « Acheter » = lien provisoire (plateforme à choisir).
- CGV programme : brouillon brouillons/cgv-programme.html (à intégrer au lancement, [PLATEFORME] à remplacer).
- À faire : choix Payhip ou Gumroad, vérifier URSSAF (activité vente de contenu numérique) et CM2C.

- 26/11 (suite) : hero = photo réduite (400 px ordi) et, sur tél/tablette, à côté du titre (alignés haut/bas). Rubrique Avis (test, avant Tarifs) : attendre accord écrit du client + prénom + date. Fondations (test) : visuel Athlyse retiré (capture = programme gratuit), 2 cartes côte à côte, textes allégés ; lien programmes sur page liens = logo Athlyse.
- 27/11 : TEST page à part programmes.html (générée par test-rubrique-fondations.py) + bandeau « Tu préfères t'entraîner seul ? » sur l'accueil avant la FAQ + « Programmes » dans le menu. Au lancement : créer site/programmes.html et l'ajouter à build.py (wrap).
- 27/11 : page Programmes (test) : 3 étapes + quiz + calculateur 1RM (Epley). Règle du quiz VALIDÉE par Alexis (4 séances si 4 jours dispo ET 1 an ou plus de muscu, sinon 3). Aperçu Fondations seul : https://claude.ai/artifact/WJqvmAuecZi3gNYpYbh2Xv
- 28/11 : FAQ OUI/NON (gras 900, majuscules, bleu) dans site/index.html. AVIS : format VALIDÉ par Alexis (1 avis à la fois sur tél., 2 côte à côte tablette/PC, points + glisser, auto 7 s, avis en gras, prénom + « type · depuis mois année »). Manque : prénom + accord écrit du client. ATTENTION aperçu site = version DÉMO (4 copies de l'avis, AVIS_DEMO=1) : republier sans AVIS_DEMO avant tout go. Avis pas encore dans site/index.html (seulement brouillons).
- 05/12 : GO d'Alexis (sauf page Programmes Fondations). Mis en ligne : hero, contact, FAQ OUI/NON, rubrique Avis (avis de Romain, accord confirmé par Alexis). PAS en ligne : programmes.html, bandeau Programmes, lien Programmes (menu + page liens).
- 05/12 (suite) : rubrique Avis = titre « Résultats » (avant/après soulevé de terre 160→200 kg en 7 mois, 2 vidéos synchronisées en boucle, bouton Voir la comparaison/Pause, VALIDÉ sur iPhone par Alexis) + titre « Avis » (Romain). Fichiers site/res-avant|res-apres .mp4/.webm/.jpg. Projet vidéo : videos/avant-apres-deadlift (rushs non versionnés). Manque : accord de l'athlète pour publier sa vidéo, puis go (sans page Programmes).

## RÈGLE D'ALEXIS (05/12) : TESTER AVANT DE MONTRER — à appliquer à CHAQUE fois, pour TOUT
- Ne jamais envoyer un aperçu « final » sans l'avoir testé à fond soi-même : 8 tailles, comportements dans la durée (boucles, plusieurs tours, pause/reprise, défilement), cas iPhone/Safari.
- Si un test n'est pas possible ici (ex. moteur Safari absent), choisir la solution la plus robuste plutôt qu'une solution fragile, et le dire.
- Garder la même DA partout : toute nouvelle rubrique reprend les styles existants (mêmes titres, même gras, mêmes signatures que les avis, mêmes cartes).
- Alexis ne doit pas avoir à dire « recorrige » pour une erreur qui vient de moi : ça lui coûte des tokens.
- 05/12 : GO n°2 d'Alexis : mise en ligne de la rubrique Résultats (Valentin, images animées) + Avis. Toujours PAS la page Programmes Fondations.
- 27/12 : AVIS de Sacha ajouté (force athlétique · depuis janvier 2025), GO d'Alexis. DA avis (site ET stories « AVIS ! ») : texte mot pour mot, 3-4 mots forts en bleu (<em>), MÊME taille de police partout.
