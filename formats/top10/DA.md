# Format « Top 10 du pire au meilleur » — DA + script type
Réf : Drive ScreenRecording_12-10-2026 12-06-34_1.mp4 (créateur ibraheem.fit). Projet 1 : `top10-triceps/`. Gabarit : `template/`.
Déclencheur : user demande un top 10 / classement → copier `template/` dans `<sujet>/`, réécrire le script sur la structure ci-dessous, générer 10 illustrations, ne changer que texte, images et temps.

## Écran (1080×1920, 30 i/s)
- MARGES : tout entre x 120 et 960 (plein écran IG rogne ~100 px/côté). Jamais coller au bord.
- Face cam plein cadre, user décalé à DROITE (gauche = classement).
- Titre « Top 10 exercices <muscle> 📈 » Montserrat 800, 56 px, blanc, top 262.
- Échelle : 10 cases n° (x 120, 196×78, pas 88, top 404) vert #2FF23A (1) → rouge #E8240F (10), chiffre italique 900 noir 50 px ; case vide grise 62 % à côté (x 326).
- Au nom de l'exo : carte illustration blanche 490×276 (x 470, top 1105) pop back.out 0,28 s ; à la fin de l'explication elle vole dans sa case (0,45 s, vignette 130×70).
- Sous-titres : MAJ, Montserrat 900 italique 66 px, contour noir, 2-3 mots, top 1440.
- Illustrations : FLUX 2 Pro (RunComfy, 0,05 $/img), style schéma appli fitness, 2 figures profil début/fin, muscle ciblé en rouge, fond blanc, sans texte. Vérifier l'anatomie, refaire les ratées.
- Fin : carton noir 82 % + @alexisblq_coaching pendant/après le CTA.

## Script (structure fixe, ~1 min 40)
1. Accroche : « Voici mon classement des 10 meilleurs exercices pour <muscle>, du pire au meilleur. »
2. N°10 → 8 : « Numéro X : <exo>. » + 1-2 phrases (avantage, puis le défaut).
3. Transition : « Si l'un de ces trois-là est ton exo principal, c'est peut-être pour ça que <muscle> ne progresse pas. Mais à partir de maintenant, ça ne fait que monter. »
4. N°7, 6 (même schéma ; le 6 = exo populaire mais mal fait).
5. CTA milieu : « si cette vidéo t'aide, abonne-toi et enregistre-la. Chaque semaine, je classe un nouveau muscle. »
6. N°5, 4.
7. « Le top 3, c'est là que <muscle> prend vraiment du volume. »
8. N°3 (+ petite astuce), N°2.
9. N°1 en suspense : « c'est celui que la plupart des mecs zappent » + 2-3 raisons, puis « Le numéro 1, c'est <exo>. »
10. CTA final.
- Jamais reprendre les phrases d'une autre vidéo. Exos et justifications crédibles (vrais principes : étirement, tension, charge, progression).

## CTA (règle)
- Ce format (exos, classements, astuces) : enregistre + abonne + mention coach douce + lien bio. Ex. : « Enregistre cette vidéo pour ta prochaine séance <muscle>, et abonne-toi : je suis coach, et chaque semaine je t'aide à construire ton physique. Et si tu veux que je m'occupe de ton programme, le lien est dans ma bio. »
- Formats alimentation, transformation, erreurs clients, histoire : CTA vente directe (« prends ton suivi, lien en bio »).
- Pas de « commente X et je t'envoie ».

## Montage
- Pipeline vérifiée (top10-triceps/tools) : cut4.py (durées en images entières) → render_cam.py (-frames:v exact) → align.py (mots par prise) → timing.py (sous-titres calés sur attaques) → hyperframes render → finish.sh (×1,1, -14 LUFS) → verify.py + planche d'images. Rien n'est envoyé avant que tout soit OK.
- Accélérer le rendu final ×1,1 (setpts=PTS/1.1 + atempo=1.1), validé user.
Mêmes règles que `formats/ne-jamais-faire/DA.md` § Montage (blancs coupés, pas de répétition, jamais d'image figée). overlay.html : tableau E [rang, t pop, t rangement] et C [texte, début] calés sur la transcription.
