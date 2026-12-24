# Top 10 épaules : version réel d'essai
Base : top10-epaules v2 (branche claude/loving-brahmagupta-y3jgl0, 99,1 s, plus de 25 000 vues selon user). Durée visée : ~75 s.
ÉTAT 24/12 : habillage prêt et testé sur image fixe. Il manque seulement facecam_clean.mp4 (80 Mo, prêt dans la session session_01DcWyGTacadbMzNtv8sjskt, push en attente de l'accord user là-bas).
Reprise : python3 tools/recut.py <facecam_clean.mp4> (lit raw/plan_tight.json et raw/old_overlay.html, copiés de la branche loving-brahmagupta) puis tools/build.py, check, rendu, -14 LUFS, miniature.

## Changements
1. Accroche : ouverture directe sur « Si tu fais l'un de ces trois-là, tu passes à côté de la moitié de tes épaules » + 3 photos (tirage menton, élévations frontales, développé militaire) barrées en rouge. « Voici mon classement… » supprimé.
2. Titre : « Tu fais encore ces 3 exos épaules ? » pendant l'accroche, puis « Top 10 exercices épaules ».
3. Retirés : pause abonnement avant le top 5, bloc « les trois suivants… », CTA final. Fin sèche sur le n°1, qui boucle sur l'accroche.
4. Illustrations : photos free-exercise-db (domaine public) à la place des images découpées dans la vidéo de référence d'un autre créateur.
5. Image : cadrage plus serré, léger zoom avant, étalonnage différent ; musique différente.

Ordre et timecodes du rush : plan_essai.json (même rush, mêmes cadrages de départ que plan_tight.json).
