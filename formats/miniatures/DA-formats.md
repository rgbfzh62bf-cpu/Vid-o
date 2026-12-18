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
| Exo comparé / tension (avatar anatomie, muscle vert = exo avec le + de tension, ex Épaules) | LOUPE : avatar de l'exo qui a LE PLUS de tension (muscle vert) sur fond sombre flou, titre MUSCLE blanc Anton en haut, rond loupe bord blanc + vert zoomé sur le muscle vert à droite, « 97% » vert sous la loupe, en bas « EXO » blanc + « perdant (rouge) VS gagnant (vert) ». Toujours mettre en avant l'exo vert. | da9.html 5, "<MUSCLE>\|<%>\|<% perdant>" "<exo> : <perdant> vs <gagnant>", X="haut\|bas\|fg0\|<x,y du muscle vert sur 1080x1920>" (ex : miniatures/lot3/10-epaules.png, X 4e = "x,y,zoom" ex 375,990,1.5 ; perso = VRAIE tête (src/ep_real : rec 67.8 s +23/15 s, toi en t-shirt noir épaule verte 97 %), tête prise sur frame 16 (+ nette) collée sur 23 = ep2/23h.png, upscale ESRGAN 55 % + lanczos 45 %, échelle 1.0 (pas trop agrandir), fg_s = net + bas fondu) |
