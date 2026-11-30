# NOTES
## Programmes force (Google Sheets)
- Fichiers : Fondations 3j, Fondations 4j, Bloc Valentin 4j.
- Code.gs (Apps Script existant) : onChange+onEdit → `traiter` → `preparer_` copie semaine préc. `traiterRpe();` ajouté À LA FIN de traiter (après finally), sinon écrasé. Testé OK Valentin B11 S7 (30/11).
- `scripts/rpe.gs` = fichier RPE.gs à ajouter à côté : trigger `traiterRpe`, RPE semaine n = n-1 +0,5, seulement squat/bench/deadlift avant ligne RENFO (renfo fixe).
- À faire : installer pareil Fondations 3j/4j ; charges Valentin pas montées (voir logique `monter` de preparer_).