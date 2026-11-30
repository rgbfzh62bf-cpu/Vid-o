# NOTES
## Programmes force (Google Sheets)
- Fichiers : Fondations 3j, Fondations 4j, Bloc Valentin 4j.
- Code.gs (Apps Script existant) : onChange+onEdit → `traiter` → `preparer_` copie semaine préc. `traiterRpe();` ajouté À LA FIN de traiter (après finally), sinon écrasé. Testé OK Valentin B11 S7 (30/11).
- `scripts/rpe.gs` = RPE.gs : trigger `traiterRpe`, mouvements principaux (avant RENFO) : RPE n-1 +0,5 ; KG n-1 + pas (5 squat/2,5 bench/7,5 DL), si n-1 modifié main (≠ n-2+pas) → n-2 + 2 pas. Renfo fixe. Testé OK B11 S7 (charges + RPE, 30/11).
- À faire : installer pareil Fondations 3j/4j.