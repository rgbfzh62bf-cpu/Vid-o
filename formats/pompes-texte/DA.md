# Format « Pompes + texte fixe »
Réfs (Drive, dossier VIDÉOS, enregistrements d'écran avec UI Instagram, compte idealperformance.de) :
- R1 `08-16-10` id 1MRzvQOD1P8YW--3LxrWmfC2fTZhzlEwC : liste d'aliments
- R2 `08-26-36` id 1dCChpnBUGoxNwZEWUoADhUeHz8JTXIEO : émotion / action
- R3 `08-28-38` id 1GwXQtmlRkB_08txML9JyKGAJ1rBhSjW3 : « 6 mois », texte long

## Image commune
- Plan fixe unique, caméra au ras du sol, pompes de profil, tête à gauche, corps sur toute la largeur.
- Fond uni sombre brun-gris, sol clair, haut gris clair, bas noir. Environ 1 pompe par seconde, boucle courte.
- Texte présent dès la 1re image, fixe, sans animation. Musique seule, pas de voix.

## Texte
- R1 : sans-serif blanc centré. Titre, 11 puces, conclusion sous le corps.
- R2 : serif type Garamond. Mot rouge aligné à droite, réponse verte alignée à gauche, 5 lignes. Conclusion blanche. Tout au-dessus du corps.
- R3 : même serif. Titre noir sur bandeau blanc, pavé blanc aligné à gauche, mots clés rouges.

## Décision user (23/12)
Copie à l'identique demandée : mêmes phrases, même typo, même mise en page. Seul le rush change. Ses textes = `textes.json` (en = original mot pour mot, fr = traduction). Les anciens textes originaux proposés sont abandonnés.

## Outils
- `node overlay.js v1|v2|v3 en|fr sortie.png` : calque transparent 1080x1920, calé sur les réfs (polices proches : TikTok Sans pour R1, EB Garamond 500 pour R2 et R3).
- `fonds/fond1-3.png` : décor vide 1080x1920 reconstruit depuis chaque réf (`fond.py N`, à lancer dans le dossier des v1-3.mp4, scipy requis).
- Intégration du user (`tools/`, chemin de travail D à adapter), ordre : `denoise.py` (image nette, 5 images 60 i/s recalées) ; `sam.py small 0 180 L.npy 3` (suivi vidéo SAM 2.1 via transformers, licence Apache, ~4 s/image ; invite = masque BiRefNet de la 1re image, voir `prep/mat/run/pre.py`) ; `stab.py` (contour stable) ; `jambe.py` (bord de la jambe du fond par la couleur) ; `fixe.py` (main au sol verrouillée, dessous de cuisse stable) ; `flick.py` mesure le clignotement ; `look.py` planche de contrôle OBLIGATOIRE ; `rend.py N` (en+fr) ; `mini.py` + `node miniature.js`.
- JAMAIS de détourage image par image seul ni d'éclairage calculé sur le contour : ça clignote (retour user du 23/12).
- `jambe.py` est réglé pour IMG_1920 (canapé vert, tenue noire) : à revoir pour un autre rush.
- Rythme : 6 pompes en 6 s (rush accéléré x1,37).
- Aucune photo d'aliment dans ces 3 réfs. Les photos vues au début sont d'autres vidéos de sa grille.

## Miniatures (DA du format)
- `node miniature.js` : `miniatures/v1-3.png`, 1080x1920, lisible en grille 3:4.
- Décor de la vidéo + titre seul, 2 lignes : ligne 1 en EB Garamond blanc (rouge pour V2), ligne 2 = mot clé noir sur bandeau blanc.
- User dans le décor : `tools/mini.py` crée `miniatures/sceneN.png`, puis `node miniature.js`.
- Titres (23/12, proposés) : 2 à 4 mots, un ordre ou une question + mot clé en bandeau, sans donner la réponse. V1 « Mange ça / à 90 % », V2 « Ça va pas ? / Bouge. », V3 « Disparais / 6 mois ».
