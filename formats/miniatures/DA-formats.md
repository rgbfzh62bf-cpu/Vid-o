# DA miniature par format (1 format = 1 DA, ne jamais changer)
RÈGLE : chaque format a SA DA, jamais partagée entre 2 formats. Chaque choix user → mettre à jour ce tableau tout de suite.
Rendu : `node formats/miniatures/da/one.js <html> <index> <photo> <fg> <thème> "<GROS>" "<sous>" <out.png> [ty]` (env BS). Photo/fg : pipeline rush → matte.py → fg.py → center.py (têtes petites : da/build.py + da/tf.py). Exemples : miniatures/lot2/styles, miniatures/lot3.

| Format | DA | Appel |
|---|---|---|
| Stat de la vraie vie | gros chiffre DERRIÈRE la tête + étiquette « STAT DE LA VRAIE VIE » n°2 | da2.html 30, BS=13, B="CHIFFRE MOT|SUJET[|taille]", ty≈730, photo descendue ~150 px |
| Top 10 (du pire au meilleur) | échelle colorée 1→10 à gauche + TOP 10 | da2.html 11, "TOP 10" "exercices <muscle>" |
| 5 choses à faire / à ne pas faire (écran rouge \| vert, ex Déficit) | mini-tableau : titre jaune Anton « 5 CHOSES » en haut, « ✗ JAMAIS » + 5 barres rouges à gauche, « PLUTÔT ✓ » + 5 barres vertes à droite, dégradé noir en bas | da8.html 1, fg bas fondu (~1210-1300, fg_t2), "5 CHOSES\|<JAMAIS>\|<PLUTÔT>" "<sous>" (ex : miniatures/lot3/01-deficit-5-choses.png) |
| Ne jamais faire / Plutôt faire | avant/après N&B ↔ couleur, ✗ / ✓ | da2.html 2, "<MOT>" "<accroche>" |
| 3 piliers (ça fait fondre / coupe / tient…) | TITRE blanc en haut + étapes numérotées 1-2-3 (pastilles couleur + mots sur fond noir) à gauche en bas, dégradé noir bas | da4.html 3, "<TITRE>" "mot1|mot2|mot3" (ex : miniatures/lot3/03..05) |
| 10 vérités qu'on te cache | DA « cases » : titre Anton blanc haut, rangée de N cases (1re couleur, autres ?), sous-titre bas — RÉSERVÉE à ce format | da6.html 7, "10 VÉRITÉS" "qu'on te cache" |
| Personnage IA (pompes, biceps…) | avatar N&B sur fond flou, TITRE noir Anton en haut, tampon rouge incliné « accroche » en bas | da5.html 4, "<TITRE>" "<accroche>", fg bas fondu (ex : miniatures/lot3/06-ia-pompes.png) |
| Exo comparé / tension (avatar anatomie de la vidéo, muscle vert = exo avec le + de tension, ex Épaules) | LOUPE : MÊME image que la vidéo (avatar anatomique, muscle vert fibreux), fond = photo floutée standard, titre MUSCLE blanc Anton haut, loupe bord blanc + vert zoomée sur le muscle vert à droite, « 97% » vert dessous, bas : « EXO » blanc + « perdant (rouge) VS gagnant (vert) ». Toujours mettre en avant l'exo vert. Tête = celle de la vidéo, JAMAIS retouchée IA ; si floue, prendre la tête de l'image la plus nette (vue reel) et l'aligner (da/headswap.py, ECC + ESRGAN). | da9.html 5, "<MUSCLE>\|<%>\|<% perdant>" "<exo> : <perdant> vs <gagnant>", X="haut\|bas\|fg0\|x,y,zoom" (ex : miniatures/lot3/10-epaules.png = src/ep_hero3, X 4e 395,971,2.0, tf 0.78 tête→570) |
