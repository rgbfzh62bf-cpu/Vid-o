/**
 * Programme · Semaine suivante
 * Menu "Programme" > "Dupliquer en semaine suivante".
 * Copie l'onglet actif juste après lui, puis :
 *  - nom + titre : SEMAINE n -> SEMAINE n+1
 *  - RPE cible : +0,5 (max 10). "6-7" -> "6,5-7,5". Formules RPE gardées.
 *  - O1 (index semaine) : +1 -> charges/RPE en formule montent seuls
 *  - Charges Fondations bloc 1 (+X kg dans la formule) : +5 squat, +2,5 bench, +7,5 deadlift
 *  - "VS SEMAINE PRÉCÉDENTE" pointe sur l'onglet copié
 */
var RPE_PAS = 0.5;
var RPE_MAX = 10;
var PAS_KG = { '$D$7': 5, '$D$8': 2.5, '$D$9': 7.5 }; // squat, bench, deadlift

function onOpen() {
  SpreadsheetApp.getUi().createMenu('Programme')
    .addItem('Dupliquer en semaine suivante', 'dupliquerSemaineSuivante')
    .addToUi();
}

function dupliquerSemaineSuivante() {
  var ss = SpreadsheetApp.getActive();
  var src = ss.getActiveSheet();
  var nom = src.getName();
  var m = nom.match(/SEMAINE\s*(\d+)/i);
  var nouveau = m ? nom.replace(m[0], 'SEMAINE ' + (Number(m[1]) + 1)) : nom + ' +1';
  while (ss.getSheetByName(nouveau)) nouveau += ' bis';

  var sh = src.copyTo(ss).setName(nouveau);
  ss.setActiveSheet(sh);
  ss.moveActiveSheet(src.getIndex() + 1);

  // Index semaine
  var o1 = sh.getRange('O1');
  if (typeof o1.getValue() === 'number' && o1.getFormula() === '') o1.setValue(o1.getValue() + 1);

  // Titre J2
  var j2 = sh.getRange('J2');
  var t = String(j2.getValue());
  var mt = t.match(/SEMAINE\s*(\d+)/i);
  if (mt && j2.getFormula() === '') j2.setValue(t.replace(mt[0], 'SEMAINE ' + (Number(mt[1]) + 1)));

  // Comparaison semaine précédente
  var j7 = sh.getRange('J7');
  var fj7 = j7.getFormula();
  if (fj7) j7.setFormula(fj7.replace(/'[^']+'!B7/, "'" + nom.replace(/'/g, "''") + "'!B7"));

  var range = sh.getDataRange();
  var vals = range.getValues();
  var forms = range.getFormulas();
  var srcDisp = src.getRange(1, 1, vals.length, vals[0].length).getDisplayValues();
  var colKg = -1, colRpe = -1;
  var rpeFormules = [];

  for (var r = 0; r < vals.length; r++) {
    var row = vals[r];
    var h = row.map(function (v) { return String(v).replace(/\s+/g, ' ').trim().toUpperCase(); });
    if (h.indexOf('RPE CIBLE') !== -1) {
      colRpe = h.indexOf('RPE CIBLE');
      colKg = h.indexOf('KG');
      continue;
    }
    if (colRpe < 0) continue;

    // RPE
    var fr = forms[r][colRpe];
    if (fr) {
      rpeFormules.push([r, colRpe]);
    } else {
      var nv = monterRpe(row[colRpe]);
      if (nv !== null) sh.getRange(r + 1, colRpe + 1).setValue(nv);
    }

    // Charges en formule "+X+(MAX(1;" (Fondations bloc 1)
    if (colKg >= 0) {
      var fk = forms[r][colKg];
      var mk = fk && fk.match(/'MES 1RM'!(\$D\$[789])\*[\d,]+\/2,5;0\)\*2,5\+([\d,]+)\+\(MAX/);
      if (mk) {
        var x = Number(mk[2].replace(',', '.')) + PAS_KG[mk[1]];
        var fk2 = fk.replace('*2,5+' + mk[2] + '+(MAX', '*2,5+' + String(x).replace('.', ',') + '+(MAX');
        sh.getRange(r + 1, colKg + 1).setFormula(fk2);
      }
    }
  }

  // RPE en formule (CHOOSE sur O1) : si la liste est dépassée -> valeur précédente +0,5
  SpreadsheetApp.flush();
  rpeFormules.forEach(function (p) {
    var c = sh.getRange(p[0] + 1, p[1] + 1);
    if (/^#/.test(c.getDisplayValue())) {
      var nv = monterRpe(srcDisp[p[0]][p[1]]);
      if (nv !== null) c.setValue(nv);
    }
  });

  ss.toast('Onglet "' + nouveau + '" créé · RPE +' + String(RPE_PAS).replace('.', ','), 'Programme', 5);
}

function monterRpe(v) {
  if (typeof v === 'number') return v > 0 ? Math.min(RPE_MAX, v + RPE_PAS) : null;
  var s = String(v).trim();
  if (!/^\d+([.,]\d+)?(\s*-\s*\d+([.,]\d+)?)?$/.test(s)) return null;
  var out = s.replace(/\d+([.,]\d+)?/g, function (n) {
    var x = Math.min(RPE_MAX, Number(n.replace(',', '.')) + RPE_PAS);
    return String(x).replace('.', ',');
  });
  return /-/.test(out) ? out : Number(out.replace(',', '.'));
}
