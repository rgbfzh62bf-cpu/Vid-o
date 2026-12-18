# DA miniature par format (1 format = 1 DA, ne jamais changer)
Rendu : `node formats/miniatures/da/one.js <html> <index> <photo> <fg> <thème> "<GROS>" "<sous>" <out.png> [ty]` (env BS). Photo/fg : pipeline rush → matte.py → fg.py → center.py (têtes petites : da/build.py + da/tf.py). Exemples : miniatures/lot2/styles, miniatures/lot3.

| Format | DA | Appel |
|---|---|---|
| Stat de la vraie vie | gros chiffre DERRIÈRE la tête + étiquette « STAT DE LA VRAIE VIE » n°2 | da2.html 30, BS=13, B="CHIFFRE MOT|SUJET[|taille]", ty≈730, photo descendue ~150 px |
| Top 10 (du pire au meilleur) | échelle colorée 1→10 à gauche + TOP 10 | da2.html 11, "TOP 10" "exercices <muscle>" |
| N choses à ne jamais faire (ex Déficit) | DA 8 « cases » : titre Anton blanc haut, rangée de N cases (1re couleur, autres ?), sous-titre bas | da6.html 7, "DÉFICIT" "5 choses à ne jamais faire" (N lu dans le texte) |
| Ne jamais faire / Plutôt faire | avant/après N&B ↔ couleur, ✗ / ✓ | da2.html 2, "<MOT>" "<accroche>" |
| 3 piliers (ça fait fondre / coupe / tient…) | TITRE blanc en haut + étapes numérotées 1-2-3 (pastilles couleur + mots sur fond noir) à gauche en bas, dégradé noir bas | da4.html 3, "<TITRE>" "mot1|mot2|mot3" (ex : miniatures/lot3/03..05) |
| 10 vérités / liste cachée | même DA 8 « cases » (choix user) | da6.html 7, "10 VÉRITÉS" "qu'on te cache" |
| Personnage IA (pompes, biceps…) | avatar N&B sur fond flou, TITRE noir Anton en haut, tampon rouge incliné « accroche » en bas | da5.html 4, "<TITRE>" "<accroche>", fg bas fondu (ex : miniatures/lot3/06-ia-pompes.png) |
