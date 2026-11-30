# NOTES
## Programmes force (Google Sheets)
- Fichiers : Fondations 3j, Fondations 4j, Bloc Valentin 4j.
- Code.gs (Apps Script existant) : onChange+onEdit → `traiter` → `preparer_` copie semaine préc. `traiterRpe();` ajouté À LA FIN de traiter (après finally), sinon écrasé. Testé OK Valentin B11 S7 (30/11).
- `scripts/rpe.gs` = RPE.gs : trigger `traiterRpe`, mouvements principaux (avant RENFO) : RPE n-1 +0,5 ; KG n-1 + pas (5 squat/2,5 bench/7,5 DL), si n-1 modifié main (≠ n-2+pas) → n-2 + 2 pas. Renfo fixe. Testé OK B11 S7 (charges + RPE, 30/11).
- Fondations : semaines pré-créées, pas de dupli. Test 3j (1RM 140/100/180, remis à vide) : tout se remplit, 0 erreur. B2/B3 = %+2%/sem arrondi 2,5 → plateaux bench (75→75). 4j pas testé (écriture refusée).