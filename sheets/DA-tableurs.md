# DA tableurs — programmes force athlétique (Google Sheets)

Référence vivante : "Bloc Valentin · Force athlétique · 4 jours" (id 1XEWvJWBGyaQOZxcbl2mu1_OSuW-Q0JsEFQlkG078U8g).
Appliquée aussi à "Fondations · 3 jours" et "Fondations · 4 jours".
Règle : tout nouveau tableur de programme reçoit cette DA, sans qu'on le redemande.
En cas de doute, relire l'onglet semaine Valentin le plus récent et copier.

## Règles de travail
- Ne jamais modifier le texte (consignes, valeurs) sauf demande explicite. Mise en forme seulement.
- Tout le texte doit tenir dans sa cellule (wrap + hauteur de ligne).
- Séries éclatées : 1 ligne par série (5×5 → 5 lignes 1×5), texte recopié sur chaque ligne.
- Tonnages : prévu `=SUMPRODUCT(D:D;E:E;G:G)` sur les lignes de l'exercice ;
  réalisé `=SUMPRODUCT(O:O;K:K)` avec colonne O cachée `=D*VALUE(LEFT(E…))`. Totaux semaine inchangés.
- Locale fr_FR : formules en ET / NON / MAJUSCULE / REGEXMATCH, séparateur `;`.

## Mise en page (onglets semaine)
- Quadrillage masqué. Aucune colonne figée.
- Colonne B (JOUR) : fusionnée verticalement de la ligne JOUR à TOTAL SÉANCE de chaque jour ; Manrope 11 gras blanc, fond #0b1628, centré, bordures fines, texte tourné à 90° (sinon invisible). Largeur B = 28 px.
- Largeurs px : A 2, B 28, C 150, D 48, E 48, F 48, G 54, H 55, I 62, J 237, K 83, L 55, M 209, N 13.
- Hauteurs px : 1:13, 2:56, 3:34, 4:13, 5:20, 6:24, 7:45, 8:13, 9:40, lignes exercice 46.
- Titre D2:I2 et D3:I3 fusionnés ; colonne JOUR (B) non fusionnée. C:M centré, wrap.

## Couleurs et polices
- Police Manrope partout ; chiffres clés en Big Shoulders (gras).
- Fond page #0b1628. Titre L2 « BLOC X · SEMAINE Y » Big Shoulders 29 gras, fond #16305a, blanc.
- Sous-titre ligne 3 : Manrope 10, #a9b6c9.
- Bandeau tonnage (lignes 6-7) : fond #12223a ; libellés Manrope 8 gras #8ec0ff ; valeurs Big Shoulders 16-21 gras blanc.
- En-tête jour (ligne 9) : JOUR Manrope 11 gras ; EXERCICE/SÉR/RÉP/%RM/KG Manrope 7 gras ; RPE/REPOS/CONSIGNE Manrope 8 gras ; blanc.
- Lignes exercice : Manrope 9 ; fond #f4f7fc ; C, %RM, KG en gras fond #e3ecfa ; %RM texte #2f6bc4 ; consigne Manrope 8 #5f6e85.

## Mise en forme conditionnelle (C10:M fin, ordre exact)
1. `=$C10="RENFO"` → fond #000000, blanc, gras (C:M).
2. Back-off squat (J contient « Back-off », C contient SQUAT sans BELT) → #d6dded / #1e3360.
3. Back-off bench → #dbe8f9 / #1e4999.
4. Back-off deadlift → #e5f2ff / #285b9e.
5. Squat (hors BELT) → #1e3360 / blanc gras.
6. Bench → #336bcc / blanc gras.
7. Deadlift → #8ebcef / #1e3360 gras.
8. Autre exercice (C non vide, ≠ EXERCICE) → #edeff2 / #495466.
Règles 2-8 sur C:J, toutes excluent `$D10="Tonnage prévu"`.

## Noms d'exercices (anglais)
Bench, Squat, Deadlift ; « pause » retiré si 2CT/3CT (Bench 3CT, Squat 2CT) ;
Larsen bench, Close grip bench, Deadlift knee pause, Lat pulldown.
Consignes, explications et en-têtes (EXERCICE, TOTAL SÉANCE) restent en français.

## Scripts
`sheets/scripts/` : build.py (mise en forme), explode2.py (éclater séries), pack.py (découper batches < 300 KB), verify.py (contrôle).
Batches Sheets : rester sous ~300 KB ; insérer des lignes de bas en haut.

## Onglet VARIANTES
- Chaque exercice = 1 bloc : titre (B:J fusionné) + 4 lignes « C'est quoi ? / Comment faire / Pourquoi / À éviter »
  (libellé B:C fusionné, texte D:M fusionné). Toutes les lignes du bloc à 34 px.
- Nouveau bloc : copier la mise en forme du 1er bloc (lignes 6-10), ne jamais laisser les libellés vides.

## Logo
- Logo officiel = « Alexis Powerlifting Coach » (APC), image intégrée dans la cellule ATHLETE!B2 du Bloc Valentin.
- Copie : copyPaste PASTE_VALUES de ATHLETE!B2 vers B2 (même fichier). Autre fichier : copier l'onglet ATHLETE
  (copy_sheet_to_another_spreadsheet), coller, puis supprimer la copie.
- Emplacement : onglets semaine B2:C3 fusionné ; LEXIQUE / MES 1RM / VARIANTES / BILAN B2:B3 fusionné ; centré.
- Jamais d'image flottante, jamais de =IMAGE() (bloqué tant que l'accès aux URL externes n'est pas autorisé).
