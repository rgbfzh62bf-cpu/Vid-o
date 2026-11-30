# NOTES
## Programmes force (Google Sheets)
- Fichiers : Fondations 3j, Fondations 4j, Bloc Valentin 4j.
- Code.gs (Apps Script existant) : onChange+onEdit → `traiter` → `preparer_` copie semaine préc. `traiterRpe();` ajouté À LA FIN de traiter (après finally), sinon écrasé. Testé OK Valentin B11 S7 (30/11).
- `scripts/rpe.gs` = RPE.gs : trigger `traiterRpe`, mouvements principaux (avant RENFO) : RPE n-1 +0,5 ; KG n-1 + pas (5 squat/2,5 bench/7,5 DL), si n-1 modifié main (≠ n-2+pas) → n-2 + 2 pas. Renfo fixe. Testé OK B11 S7 (charges + RPE, 30/11).
- Fondations 3j+4j : semaines pré-créées. Charges B2/B3 passées (30/11) de %+2%/sem à %S1 + pas×O1 (squat 5, bench 2,5, DL 7,5) via findReplace : 264 formules 3j, 308 4j. B1 déjà en pas fixe. 3j testé avant modif (1RM test remis vide).- RPE Fondations 3j+4j (30/11) : mouvements principaux (G formule MES 1RM) = RPE S1 + 0,5×(sem-1), valeurs fixes (CHOOSE remplacés). Renfo ("au ressenti") intacts, vérifié.
- Repos + back-off Fondations 3j+4j (30/11) : repos squat 3-5 min, bench 3-4, deadlift 3-5 (RDL inchangé). RPE vidé seulement sur back-off (% < top set) ; séries au même % gardent RPE.
- Taper S4 Fondations 3j+4j (30/11) : séance avant grosse séance → squat/bench/variantes = G S3×0,9 (formule réf onglet S3), −1 série, RPE 6 ; Deadlift comp = 3×2 @70 % 1RM RPE 6 ; RDL 2 séries ; consigne "Taper". Lignes supprimées (pas vidées).
