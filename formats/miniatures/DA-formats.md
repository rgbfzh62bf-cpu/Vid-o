# DA miniature par format (1 format = 1 DA, ne jamais changer)
Rendu : `node formats/miniatures/da/one.js <html> <index> <photo> <fg> <thème> "<GROS>" "<sous>" <out.png> [ty]` (env BS). Photo/fg : pipeline rush → matte.py → fg.py → center.py (têtes petites : da/build.py + da/tf.py). Exemples : miniatures/lot2/styles, miniatures/lot3.

| Format | DA | Appel |
|---|---|---|
| Stat de la vraie vie | gros chiffre DERRIÈRE la tête + étiquette « STAT DE LA VRAIE VIE » n°2 | da2.html 30, BS=13, B="CHIFFRE MOT|SUJET[|taille]", ty≈730, photo descendue ~150 px |
| Top 10 (du pire au meilleur) | échelle colorée 1→10 à gauche + TOP 10 | da2.html 11, "TOP 10" "exercices <muscle>" |
| Ne jamais faire / Plutôt faire | avant/après N&B ↔ couleur, ✗ / ✓ | da2.html 2, "<MOT>" "<accroche>" |
| 3 piliers (ça fait fondre / coupe / tient…) | EN ATTENTE choix user (planche miniatures/lot3/DA-3-piliers.jpg, da4.html) | |
| 10 vérités / liste cachée | EN ATTENTE choix user (miniatures/lot3/DA-10-verites.jpg, da6.html) | |
| Personnage IA (pompes, biceps…) | EN ATTENTE choix user (miniatures/lot3/DA-IA.jpg, da5.html) | |
