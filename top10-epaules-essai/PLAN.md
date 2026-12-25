# Top 10 épaules : version réel d'essai
Base : montage du 08/12 (session_01DcWyGTacadbMzNtv8sjskt, 99,1 s, plus de 25 000 vues selon user). Durée : 74,5 s.
Demande user 25/12 : garder SA vidéo et SON montage, changer seulement 2-3 choses au montage. Aucun nouveau rush.

## Les 3 changements (le reste est identique : échelle, sous-titres, cadrage, voix, musique)
1. Accroche : ouvre sur « Si tu fais l'un de ces trois-là, tu passes à côté de la moitié de tes épaules » + 3 exos barrés en rouge + titre « Tu fais encore ces 3 exos épaules ? ».
2. Rythme : pause abonnement, bloc « les trois suivants » et CTA final retirés ; fin sur le n°1, qui reboucle.
3. Images : photos free-exercise-db (domaine public) qui alternent départ et arrivée, à la place des dessins découpés dans la vidéo d'un autre créateur.

## Rendu
`./run.sh <facecam.mp4 propre 99,1 s>` (environ 5 min, à lancer en tâche de fond : le rendu s'annule si le shell qui l'a lancé se termine).
Sorties : renders/top10-epaules-essai.mp4, renders/miniature.jpg, raw/planche.jpg. Légende : caption.txt.
La face cam n'est pas dans git (dépôt public, push bloqué) : rendu fait dans la session du 08/12, qui a encore le fichier.

## Version 2 « accroche » (64,9 s) : renders/top10-epaules-accroche.mp4
Demande user 25/12 : « la version qui accrochera + les viewers ». En plus de la V1 (commit 4e2c9d7) :
- les 3 exos visibles dès la 1re image, croix rouges dès « l'un de ces » ;
- « ? » vert qui pulse dans la case 1 jusqu'à l'annonce, titre « Tu devines le n°1 ? » pendant les n°5 et 4 ;
- phrases retirées : l11b, l20, l22b, l30, l31b.
