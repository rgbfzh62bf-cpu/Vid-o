# NOTES
## Programmes force (Google Sheets)
- Fichiers : Fondations 3j, Fondations 4j, Bloc Valentin 4j.
- Code.gs (Apps Script existant) : onChange+onEdit → `traiter` → `preparer_` copie semaine préc. `traiterRpe();` ajouté À LA FIN de traiter (après finally), sinon écrasé. Testé OK sur Valentin B11 S7 (30/11).
- `scripts/rpe.gs` = fichier RPE.gs à ajouter à côté : trigger `traiterRpe`, RPE semaine n = n-1 +0,5, seulement squat/bench/deadlift avant la ligne RENFO (renfo fixe)..
- À faire : Fondations 3j/4j (même install), charges Valentin pas montées (logique `monter` de preparer_ à voir).
