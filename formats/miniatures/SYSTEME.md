# Système miniatures — STYLE CHOISI user 16/12 : « Cadre couleur » (alt.html mode=cadre)
- Couleur = THÈME (6 max, palette.json), pas format. Style VALIDÉ user = « A » : fond sombre teinté de la couleur du titre + halo clair en haut + dégradé vers le noir (vignette) + rayures légères. (A2 clair rejeté.)
- Format = mise en page + étiquette (ex. pastille « STATS DE LA VRAIE VIE »).
- Gabarits : ne-jamais-faire/miniature/miniature.html (params c,t1,t2b,ban,h,flat,face=0) ; miniatures/stats.html (c,a,tag,num,txt,sujet).
- Top 10 : miniatures/top10.html (c,a,quoi,sujet,l = #2..#4 séparés par |). Top 10 exercices = toujours entraînement (bleu), top 10 aliments = nutrition (ambre).
- Aperçus : `node formats/miniatures/apercu.js` → apercu/ ; planche-systeme.png ; apercu-grille-insta.png (crop 3:4 profil).
- Stats des aperçus = exemples, à vérifier avant publication.
- RECOMMANDATION Claude (16/12) : couverture universelle AVEC VISAGE = miniatures/cover.html (c,a,fmt,big,sub,sujet,face). Pastille format + accroche 1-2 mots couleur + ligne blanche + bande visage fondue + bandeau sujet. Aperçu : apercu-grille-visage.png (`node apercu-visage.js <face.png>`). Face démo = crop rendu muscle (basse qualité) ; en vrai : 1 image par vidéo, expression différente, sans texte.
- Version SIMPLE (reco finale) : miniatures/simple.html (img = image vidéo sans texte, fx/fy centre visage, z zoom) + titre court couleur thème. Aperçu apercu-grille-simple.png (démo : visage recadré du rendu muscle, bandes = limite de la source).
- Alternatives (alt.html mode=cadre|youtube|split, apercu-alternatives.png) : A cadre couleur + étiquettes, B titre en bas contour noir, C split diagonal. portrait-demo.png = visage démo recomposé.
