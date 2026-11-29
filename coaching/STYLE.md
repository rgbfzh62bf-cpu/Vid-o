# Tableur coaching force athlétique — format de référence

Référence validée par Alexis (nov. 2026). Tout nouveau tableur = ce format, à l'identique.
Fichier modèle : « Bloc Valentin · Force athlétique · 4 jours »
https://docs.google.com/spreadsheets/d/1XEWvJWBGyaQOZxcbl2mu1_OSuW-Q0JsEFQlkG078U8g/edit
Script Apps Script : `coaching/coaching.gs` (à coller dans Extensions › Apps Script).

## Onglets
LEXIQUE · MES 1RM · VARIANTES · 1 onglet par semaine (`B11 · SEMAINE 5`, `B4 · DELOAD`, `B10 · REPRISE`) · MODÈLE · BILAN.
- MES 1RM : D7:D9 = 1RM squat/bench/deadlift ; D14/D15/D16 = hausse par semaine (squat +5, bench +2,5, deadlift +7,5).
- BILAN : 1 ligne par semaine, D = `='onglet'!B7` (prévu), E = `='onglet'!D7` (réalisé).

## Onglet semaine
- Haut : logo ALEXIS COACHING (B2:C3) ; D2:I2 fusionné « VALENTIN · FORCE ATHLÉTIQUE » gras 14 centré ; D3:I3 « 4 jours · Block N » 10 centré ; J2:M3 « BLOC N · SEMAINE W » 29.
- Ligne 7 : B7 tonnage prévu (somme des TOTAL G), D7 réalisé (somme TOTAL K), J7 `=IFERROR(B7/'semaine préc'!B7-1;"—")`, K7 « n séances ».
- Par jour : en-tête (B « JOUR n », C « EXERCICE », SÉR, RÉP, %RM, KG, RPE CIBLE, REPOS, CONSIGNE, CHARGE FAITE, RPE FAIT, OBSERVATIONS) puis lignes d'exercice, puis 4 lignes tonnage (SQUAT / BENCH PRESS / DEADLIFT / TOTAL SÉANCE ; D:F fusionné « Tonnage prévu », H:J « Tonnage réalisé »).
- Colonnes : C 150 px, D/E/F 48 px. Pas de colonnes figées (pour fusionner la ligne RENFO).
- Tout centré H+V, retour à la ligne, lignes exercice 46 px.
- F (%RM) = KG / 1RM selon le nom (SQUAT / BENCH|COUCH / DEADLIFT|SOULEV|RDL). O = reps × séries (caché, pour tonnage). Tonnage = SUMPRODUCT(REGEXMATCH(C;lift) × O × G).
- K:M quadrillés (bordure bleue) sur toutes les lignes d'exercice.

## Règles de contenu
- **Une ligne = une série** (SÉR = 1), RPE fait par ligne.
- Copie à l'identique du tableur source, **sans les lignes masquées**.
- Noms d'exercices **en anglais** (BARBELL OVERHEAD PRESS, FRONT RAISES, LAT PULLDOWN, HIGH CABLE FACE PULL, SEATED OR LYING LEG CURL, BARBELL RDL, 45° BACK EXTENSION, BICEPS/TRICEPS EXERCISE OF CHOICE…). Explications VARIANTES en français.
- Back-off = « Back-off » dans CONSIGNE (J). Fourchettes → « Estimé (100 - 107,5) » dans CONSIGNE, KG vide.

## Code couleur (mise en forme conditionnelle, C:J, lignes 10-300)
| Ligne | Fond | Texte |
|---|---|---|
| RENFO (séparateur, C:M) | noir #000000 | blanc gras, centré, fusionné C:M, 26 px |
| SQUAT travail | bleu nuit #1F3361 | blanc gras |
| BENCH travail | bleu roi #336BCC | blanc gras |
| DEADLIFT travail | bleu clair #8FBDF0 | bleu nuit gras |
| SQUAT back-off | #D6DEED | #1F3361 italique |
| BENCH back-off | #DBE8FA | #1F4A99 italique |
| DEADLIFT back-off | #E6F2FF | #295C9E italique |
| Renfo (tout le reste, BELT SQUAT inclus) | gris #EDF0F2 | ardoise #4A5466 italique |
Priorité : RENFO > back-off par lift > travail par lift > renfo. Détection par nom (SQUAT sans BELT / BENCH / DEADLIFT).

## Traits (script `miseEnPage`)
- Trait moyen bleu nuit #1F3361 à chaque changement d'exercice et avant le bloc tonnage.
- Pointillé #3B4A66 entre dernière série de travail et 1er back-off du même exercice.
- Trait fin #D9DEE8 entre séries (C:J).
- Ligne RENFO noire avant le 1er renfo de chaque jour.

## Automatismes (coaching.gs)
- Dupliquer un onglet + renommer `B14 W6` → reprend W5, charges +5/+2,5/+7,5, vide K:M, renomme, ajoute ligne BILAN.
- Renommer `B15 W1` → reprend W1 du bloc précédent sans hausse.
- `onEdit` : nouvel exercice tapé dans C → copie format + formules F/O de la ligne voisine.
- Fonctions one-shot : `uneLigneParSerie`, `miseEnPage` (reprennent où elles s'arrêtent si > 4,5 min).
- Locale FR : formules API avec « ; ». setFormula Apps Script aussi avec « ; ».
- Utilisateur sur tablette Android : Chrome mode ordinateur pour Apps Script ; menu Coaching caché derrière « … ».
