#!/bin/bash
# Miniatures des 8 vidéos (17/12) — photos détourées depuis enregistrements d'écran IG
cd "$(dirname "$0")"; O=../../miniatures; D=photos/videos
node miniature.js $D/detoure-1.png entrainement "TOP 10" "exercices dos" $O/01-top10-dos.png 820
node miniature.js $D/detoure-2.png nutrition "PROTÉINES" "combien par jour ?" $O/02-proteines.png 820
node miniature.js $D/detoure-3.png entrainement "SÉRIES × RÉPS" "force ou muscle ?" $O/03-series-reps.png 820
node miniature.js $D/detoure-4.png entrainement "TOP 10" "exercices épaules" $O/04-top10-epaules.png 820
node miniature.js $D/detoure-5.png idees "CARDIO" "il te fait perdre du muscle ?" $O/05-cardio.png 820
node miniature.js $D/detoure-6.png entrainement "TOP 10" "exercices triceps" $O/06-top10-triceps.png 820
node miniature.js $D/detoure-7.png entrainement "TOP 10" "exercices quadriceps" $O/07-top10-quadriceps.png 820
node miniature.js $D/detoure-8.png mental "SPORT ?" "t'en fais déjà plus que tu crois" $O/08-sport.png 820
