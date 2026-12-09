# Format « Top 10 du pire au meilleur » — DA relevée sur la réf
Réf : Drive `ScreenRecording_12-09-2026 14-06-37_1.mp4` (id 13pc-ImDuZ9qOhVloBA94HPVIqhRT6_hC), enreg. écran IG 888×1920 @120, vidéo utile 0,9 → 78,4 s.
Mapping réf → sortie 1080×1920 : la vidéo occupe y 145→1724 de l'enreg. ; x' = x·1,216, y' = (y−145)·1,216. Ne PAS reproduire l'UI Instagram.

## Écran
- Face cam plein cadre, visage centre-droit, jump cuts + punch-ins (zoom ~110-125 %) à chaque phrase.
- Titre fixe toute la vidéo : « Top 10 <Sujet> 💪 », police type Instagram/Proxima (semi-bold), blanc + ombre douce, centré, ~y 216 (centre), ~62 px.
- Pastille « enregistre pour plus tard 📌 » : fond noir arrondi, texte blanc ~30 px, sous le titre (~y 334), visible ~0,9 → 3,5 s seulement.
- Échelle à gauche : 10 lignes, pas 98 px, h ~92, ligne 1 centre ~y 438 → ligne 10 ~y 1320.
  - Case numéro : x 39→260, coins arrondis, chiffre noir gras italique centré. Couleurs 1→10 : #27F125 #56F122 #85F124 #B0F024 #DEF022 #F4DA26 #F3AB23 #F47C24 #F55024 #F52225.
  - Case vignette : x 268→487, gris foncé translucide (~35 %), bord fin clair. Vide au départ.
- Image d'exo (illustration fond blanc, 2 poses) : apparition SÈCHE (pas d'anim) au nom de l'exo, boîte ~x 550→973, y 974→1417 ; reste jusqu'au « Numéro » suivant, puis disparaît et une vignette apparaît sèche dans sa case. Top 3 : image courte (0,7-2,5 s).
- Accroche (0,9 → 4,3 s) : photo gros bras fond blanc à la place de l'image d'exo.
- Sous-titres : 1-3 mots, MAJUSCULES, extra-gras italique, blanc + ombre noire, centrés ~y 1507, ~58 px. Changement sec au mot.
- N°1 révélé en avant-dernier, puis CTA coaching face cam (règle user) ; texte écran « Réserve ton appel » + « lien en bio ».

## Timing réf (pop image on → off)
1,2→4,3 (accroche) · 5,6→9,1 (10) · 9,7→14,6 (9) · 15,2→20,3 (8) · 20,7→25,8 (7) · 26,3→30,2 (6) · 30,8→35,3 (5) · 35,9→44,2 (4) · ~51→52 (3) · ~57→60 (2) · 77,2→fin (1).

## Son
Voix seule (pas de musique audible dans la réf). -14 LUFS.

## Pipeline (à la réception des rushes)
Reprendre `formats/ne-jamais-faire` : transcription mots, coupe de tous les blancs (cut3.py), render_cam.py, overlay HTML (titre, échelle, images, sous-titres), check + rendu + vérif complète avant envoi.
