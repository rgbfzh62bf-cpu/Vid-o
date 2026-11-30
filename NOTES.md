# NOTES
## Programmes force (Google Sheets)
- Fichiers : Fondations 3j, Fondations 4j, Bloc Valentin 4j.
- Code.gs (Apps Script existant, onChange `traiter`) monte charges +2,5 bench/+5 squat/+7,5 DL sur dupli+renommage.
- `scripts/rpe.gs` = fichier RPE.gs à ajouter à côté : trigger `traiterRpe`, RPE semaine n = n-1 +0,5, seulement squat/bench/deadlift avant la ligne RENFO (renfo fixe). Lancer `activerRpe` une fois. Si "Activer la progression" relancé → relancer activerRpe (Code.gs efface tous les triggers).
