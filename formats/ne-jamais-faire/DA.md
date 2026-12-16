# Format « Ne jamais faire / Plutôt faire » — DA figée
Réf validée : `ne-pas-faire-muscle/renders/ne-pas-faire-muscle.mp4` (V4, 30/11/2026). Gabarit : `template/`.
Déclencheur : user demande une vidéo « ne jamais faire / plutôt faire » → copier `template/` dans `<sujet>/`, ne changer QUE le texte et les temps.

## Écran (1080×1920, 30 i/s)
- Face cam plein cadre, bouche à ~50 % de la hauteur. Si besoin, bande haute du rush (mur) étirée verticalement pour descendre le visage (render_cam.py : 288→440 px).
- Dégradé noir haut (0→760 px, 55 %→0) + bas (900→1920 px, 0→45 %) pour lisibilité.
- Titre ligne 1 : « 5 CHOSES » Montserrat 900, 186 px, jaune #FFB200, top 168 px (on garde « 5 » même avec 6 paires, comme l'original).
- Titre lignes 2-3 : « À NE PAS FAIRE / EN <SUJET> » Montserrat 900, 78 px, blanc, top 398 px.
- « @ALEXISBLQ_COACHING » Montserrat 700, 30 px, blanc 80 %, aligné droite (18 px), top 596 px.
- En-têtes top 980 px, Montserrat 800, 60 px : « **Ne jamais** faire » (rouge #FF2B1C + blanc) à x 42 ; « **Plutôt** faire » (vert #22D11E + blanc) à x 600.
- 6 lignes, top 1102 px, pas 115 px, cellules 486×96 px, colonnes x 34 / 560. Barres pleines rouge #FF1E00 / vert #00C800.
- Mots : Montserrat 900 blanc, ombre portée ; 1 ligne = taille auto (max 76 px), 2 lignes (`<br>`) = 54 px.
- Révélation : au début du mot dit (−0,06 s), la barre s'efface de gauche à droite (masque à bord flou 18 %) et le mot apparaît pareil, 0,34 s, linéaire.
- Fin : après le CTA, voile noir 82 % en 0,45 s + « @alexisblq_coaching » (800, 54 px, top 690) et « Abonne-toi pour plus de conseils » (500, 32 px, gris #d6d6d6, top 768), tenus ≥ 2,2 s.
- Son : voix -14 LUFS, musique beat CC0 (freesound 467510) vol 0,10, fondu de sortie sur le carton.

## Script (règles)
- 6 paires. Nb de mots imposé : 1/1 · 2/3 · 1/1 · 1/1 · 1+6/1 · 1+6/1 (paires 5 et 6 : mot + phrase de 6 mots dite, non affichée).
- Lignes 1-2 « Ne jamais faire », 3-6 « Ne pas faire » à l'oral (à l'écran l'en-tête reste « Ne jamais faire »).
- Mots pertinents, crédibles, accrocheurs (vrais principes, pas de mots flous). Jamais reprendre une phrase d'une autre vidéo.
- CTA final face cam ~5 s : « Si tu veux <résultat> sans <douleur>, abonne-toi et enregistre cette vidéo pour <usage>. » Pas de « je t'envoie ».
- Légende : 1 ligne accroche + CTA court + 3 # liés au sujet.

## Montage (règles)
- Rush 4K vertical, une prise ; user laisse ≥ 2 s entre phrases.
- Couper TOUS les blancs (entre et dans les phrases > 0,22 s), marges 0,04/0,07 s : tout s'enchaîne.
- Retirer répétitions / phrases ratées. Retirer les moments hors caméra quand c'est dans un silence.
- JAMAIS d'image figée pour masquer un regard (ça fait bug). Regards légers en milieu de phrase acceptés.
- Vérifier par transcription que tous les mots sont là, puis caler les temps des mots dans overlay.html.

## Pipeline
1. Rush Drive → `raw/` (curl drive.usercontent…). Transcrire (faster-whisper medium, mots) + îlots de parole.
2. `tools/cut3.py` : liste S des îlots gardés → plan.json. `tools/render_cam.py` → assets/facecam.mp4 (+2,2 s figé final sous le carton noir seulement).
3. overlay.html : tableau R (mots + temps), END = fin du CTA ; index.html : durée = END + 2,2.
4. `hyperframes check`, render `--quality delivery --video-frame-format png`, loudnorm -14.

## Miniature
`miniature/` : 1080×1920, « 5 CHOSES » jaune + « À NE JAMAIS FAIRE » + bandeau jaune sujet + visage + cartes rouge ✕ / vert ✓ (1 paire phare) + @handle. Rendu : `node miniature/render.js <fond.png> <out.png> "EN <SUJET>" "NON" "OUI"` (| = retour ligne). Sans visage (préféré user pour déficit) : fond = `none`. Fond idéal si visage : image face cam SANS texte, visage y≈580-1000.
Thèmes couleur (PROPOSITION, à valider user) : 5e arg render.js = nutrition (orange) | entrainement (bleu) | recup (violet) | idees (jaune) | mental (rose). Planche : miniature/propositions/planche.png.
Palettes alternatives (gen2.js, params URL c/t1/t2/t2b/banbg/ban/h/flat) : A sombre teinté, B clair crème, C terreux. Planches propositions/planche-A/B/C.png.
