/**
 * Coaching Valentin · progression automatique.
 * À coller une seule fois dans Extensions › Apps Script, puis menu Coaching › Activer.
 *
 * Fonctionnement :
 *  - Tu dupliques un onglet de semaine et tu le renommes, par ex. « B14 W6 ».
 *  - Semaine 2 et + : la page reprend la semaine précédente du même bloc (B14 W5)
 *    et les charges prévues montent (squat / bench / deadlift, réglables dans MES 1RM).
 *  - Semaine 1 (ex. « B15 W1 ») : la page reprend la semaine 1 du bloc précédent, sans hausse.
 *  - Le nom est remis au format « B14 · SEMAINE 6 », la ligne BILAN est ajoutée,
 *    les colonnes charge faite / RPE fait / observations sont vidées.
 */
const BILAN = 'BILAN';
const KEY = 'semainesTraitees';
// Accepte : B14 W6 · B14 · SEMAINE 6 · BLOC 14 WEEK 6 · B10 PIVOT W2 …
const RE_NOM = /^B(?:LOC)?\s*(\d+)\s*(PIVOT)?\s*(?:·\s*)?(?:W|WEEK|S|SEM|SEMAINE)\s*(\d+)$/i;
const LABELS_TONNAGE = ['SQUAT', 'DÉVELOPPÉ COUCHÉ', 'SOULEVÉ DE TERRE', 'TOTAL SÉANCE'];

/* ---------- Menu & installation ---------- */

function onOpen() {
  SpreadsheetApp.getUi().createMenu('Coaching')
    .addItem('Activer la progression automatique', 'activer')
    .addItem('Traiter les onglets renommés maintenant', 'traiter')
    .addToUi();
  traiter();
}

/** À lancer une fois : marque l'historique comme traité et installe le déclencheur. */
function activer() {
  const ss = SpreadsheetApp.getActive();
  const ids = ss.getSheets().filter(s => RE_NOM.test(s.getName())).map(s => s.getSheetId());
  PropertiesService.getDocumentProperties().setProperty(KEY, JSON.stringify(ids));
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('traiter').forSpreadsheet(ss).onChange().create();
  ss.toast('Progression automatique activée. Duplique une semaine et renomme-la (ex. B14 W6).', 'Coaching', 8);
}

/** Déclencheurs simples : au moindre clic après un renommage. */
function onSelectionChange() { traiter(); }
function onEdit(e) {
  traiter();
  if (!e) return;
  const sh = e.range.getSheet();
  if (!parse_(sh.getName()) || e.range.getColumn() !== 3) return;
  for (let r = e.range.getRow(); r <= e.range.getLastRow(); r++) {
    if (r < 10) continue;
    const ex = String(sh.getRange(r, 3).getValue()).trim().toUpperCase();
    const d = String(sh.getRange(r, 4).getValue()).trim();
    if (!ex || ex === 'EXERCICE' || d === 'Tonnage prévu') continue;
    if (sh.getRange(r, 15).getFormula()) continue;
    const ref = [r - 1, r + 1].find(x => x >= 10 && sh.getRange(x, 15).getFormula());
    if (!ref) continue;
    sh.getRange(ref, 2, 1, 14).copyTo(sh.getRange(r, 2, 1, 14), SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
    sh.getRange(ref, 6).copyTo(sh.getRange(r, 6), SpreadsheetApp.CopyPasteType.PASTE_FORMULA, false);
    sh.getRange(ref, 15).copyTo(sh.getRange(r, 15), SpreadsheetApp.CopyPasteType.PASTE_FORMULA, false);
  }
}

/* ---------- Cœur ---------- */

function parse_(nom) {
  const m = String(nom).trim().match(RE_NOM);
  return m ? { bloc: Number(m[1]), pivot: !!m[2], sem: Number(m[3]) } : null;
}
function nomStd_(p) {
  return 'B' + p.bloc + (p.pivot ? ' PIVOT' : '') + ' · SEMAINE ' + p.sem;
}

function traiter() {
  const props = PropertiesService.getDocumentProperties();
  const raw = props.getProperty(KEY);
  if (raw === null) return;                       // pas encore activé
  const lock = LockService.getDocumentLock();
  if (!lock.tryLock(5000)) return;
  try {
    const done = new Set(JSON.parse(raw));
    const ss = SpreadsheetApp.getActive();
    const sheets = ss.getSheets();
    const nouveaux = sheets.filter(s => !done.has(s.getSheetId()) && parse_(s.getName()));
    nouveaux.forEach(sh => {
      preparer_(ss, sh, sheets);
      done.add(sh.getSheetId());
      props.setProperty(KEY, JSON.stringify([...done]));
    });
  } finally {
    lock.releaseLock();
  }
}

function preparer_(ss, sh, sheets) {
  const p = parse_(sh.getName());
  const autres = sheets.filter(s => s.getSheetId() !== sh.getSheetId())
    .map(s => ({ s, p: parse_(s.getName()) })).filter(x => x.p);

  let base = null, monter = false;
  if (p.sem > 1) {
    const prec = autres.find(x => x.p.bloc === p.bloc && x.p.pivot === p.pivot && x.p.sem === p.sem - 1);
    base = prec ? prec.s : null;
    monter = true;
  } else {
    const w1 = autres.filter(x => x.p.sem === 1 && x.p.bloc < p.bloc).sort((a, b) => b.p.bloc - a.p.bloc);
    base = w1.length ? w1[0].s : null;
  }

  // 1. Repartir de la bonne semaine
  if (base) {
    sh.clear();
    const src = base.getRange(1, 1, base.getMaxRows(), base.getMaxColumns());
    if (sh.getMaxRows() < base.getMaxRows()) sh.insertRowsAfter(sh.getMaxRows(), base.getMaxRows() - sh.getMaxRows());
    src.copyTo(sh.getRange(1, 1));
  }

  // 2. Monter les charges + vider le « fait »
  const r1 = ss.getSheetByName('MES 1RM');
  const inc = {
    squat: Number(r1.getRange('D14').getValue()) || 0,
    bench: Number(r1.getRange('D15').getValue()) || 0,
    dead: Number(r1.getRange('D16').getValue()) || 0,
  };
  const last = sh.getLastRow();
  const data = sh.getRange(1, 1, last, 13).getValues();
  for (let r = 8; r < last; r++) {
    const ex = String(data[r][2]).trim().toUpperCase();
    const lab = String(data[r][3]).trim();
    if (!ex || ex === 'EXERCICE' || lab === 'Tonnage prévu' || LABELS_TONNAGE.includes(ex)) continue;
    const row = r + 1;
    const kg = data[r][6];
    if (monter && typeof kg === 'number' && kg > 0) {
      let add = 0;
      if (/SQUAT/.test(ex) && !/BELT/.test(ex)) add = inc.squat;
      else if (/BENCH|COUCH/.test(ex)) add = inc.bench;
      else if (/DEADLIFT|SOULEV/.test(ex) && !/RDL/.test(ex)) add = inc.dead;
      if (add) sh.getRange(row, 7).setValue(Math.round((kg + add) / 1.25) * 1.25);
    }
    sh.getRange(row, 11, 1, 3).clearContent();   // K:M
  }

  // 3. Nom, en-tête, comparaison, BILAN
  const nom = nomStd_(p);
  if (!ss.getSheetByName(nom)) sh.setName(nom);
  sh.getRange('J2').setValue(sh.getName().replace(/^B/, 'BLOC '));
  sh.getRange('J7').setFormula(base ? '=IFERROR(B7/\'' + base.getName() + '\'!B7-1;"—")' : '="—"');
  ajouterBilan_(ss, sh.getName());
  ss.toast(sh.getName() + (monter ? ' : charges montées.' : ' : semaine 1 reprise, à adapter.'), 'Coaching', 6);
}

function ajouterBilan_(ss, nom) {
  const b = ss.getSheetByName(BILAN);
  if (!b) return;
  const vals = b.getRange('B7:B' + Math.max(7, b.getLastRow())).getValues();
  if (vals.some(v => v[0] === nom.replace(/^B/, 'BLOC '))) return;
  let last = 6;
  vals.forEach((v, i) => { if (String(v[0]).indexOf('BLOC') === 0) last = 7 + i; });
  b.insertRowAfter(last);
  const r = last + 1;
  b.getRange(r, 2).setValue(nom.replace(/^B/, 'BLOC '));
  b.getRange(r, 4).setFormula('=\'' + nom + '\'!B7');
  b.getRange(r, 5).setFormula('=\'' + nom + '\'!D7');
}

/* ---------- Une ligne = une série (à lancer une fois) ---------- */
function uneLigneParSerie() {
  const t0 = Date.now();
  const props = PropertiesService.getDocumentProperties();
  const done = new Set(JSON.parse(props.getProperty('splitFaits') || '[]'));
  const ss = SpreadsheetApp.getActive();
  for (const sh of ss.getSheets()) {
    if (!/^B\d+/.test(sh.getName()) || done.has(sh.getSheetId())) continue;
    if (Date.now() - t0 > 270000) {
      ss.toast('Pas fini : relance uneLigneParSerie pour continuer.', 'Coaching', 10);
      return;
    }
    splitFeuille_(sh);
    done.add(sh.getSheetId());
    props.setProperty('splitFaits', JSON.stringify([...done]));
  }
  ss.toast('Terminé : une ligne = une série sur tous les onglets.', 'Coaching', 10);
}

function splitFeuille_(sh) {
  const last = sh.getLastRow();
  const v = sh.getRange(1, 1, last, 13).getValues();
  const blocs = [];
  for (let i = 0; i < last; i++) {
    if (String(v[i][2]).trim() !== 'EXERCICE') continue;
    let j = i + 1;
    while (j < last && String(v[j][3]).trim() !== 'Tonnage prévu') j++;
    if (j > i + 1) blocs.push({ s: i + 2, e: j });
  }
  for (let b = blocs.length - 1; b >= 0; b--) {
    const { s, e } = blocs[b];
    let ajout = 0;
    for (let r = e; r >= s; r--) {
      const n = v[r - 1][3];
      if (typeof n !== 'number' || n <= 1) continue;
      const k = n - 1;
      let src, dest;
      if (r < e || s === e) { sh.insertRowsAfter(r, k); src = r; dest = r + 1; }
      else { sh.insertRowsBefore(r, k); src = r + k; dest = r; }
      sh.getRange(src, 3, 1, 13).copyTo(sh.getRange(dest, 3, k, 13));
      sh.setRowHeights(dest, k, sh.getRowHeight(src));
      const first = Math.min(src, dest);
      sh.getRange(first, 4, n, 1).setValue(1);
      const parts = String(v[r - 1][11]).split('·').map(x => x.trim()).filter(x => x);
      if (parts.length === n) {
        sh.getRange(first, 12, n, 1).setValues(parts.map(p => {
          const x = Number(p.replace(',', '.'));
          return [isNaN(x) ? p : x];
        }));
      }
      if (String(v[r - 1][12]).trim()) sh.getRange(first + 1, 13, k, 1).clearContent();
      ajout += k;
    }
    if (s === e && ajout) {
      const t = e + ajout + 1;
      for (let rr = t; rr < t + 3; rr++) for (const c of [7, 11]) {
        const cell = sh.getRange(rr, c);
        const f = cell.getFormula();
        if (f) cell.setFormula(f.replace(/([A-Z])(\d+):([A-Z])(\d+)/g, (m, c1, a, c2) => c1 + s + ':' + c2 + (e + ajout)));
      }
    }
  }
}

function miseEnPage() {
  const t0 = Date.now();
  const props = PropertiesService.getDocumentProperties();
  const done = new Set(JSON.parse(props.getProperty('mepFaits') || '[]'));
  const ss = SpreadsheetApp.getActive();
  for (const sh of ss.getSheets()) {
    if (!/^B\d+/.test(sh.getName()) || done.has(sh.getSheetId())) continue;
    if (Date.now() - t0 > 270000) {
      ss.toast('Pas fini : relance miseEnPage pour continuer.', 'Coaching', 10);
      return;
    }
    mepFeuille_(sh);
    done.add(sh.getSheetId());
    props.setProperty('mepFaits', JSON.stringify([...done]));
  }
  props.deleteProperty('mepFaits');
  ss.toast('Terminé : lignes RENFO et traits ajoutés.', 'Coaching', 10);
}

function estPrincipal_(n) {
  n = String(n).toUpperCase();
  return /SQUAT|BENCH|DEADLIFT/.test(n) && !/BELT/.test(n);
}

function mepFeuille_(sh) {
  const FIN = SpreadsheetApp.BorderStyle.SOLID, MOY = SpreadsheetApp.BorderStyle.SOLID_MEDIUM, PT = SpreadsheetApp.BorderStyle.DASHED;
  if (sh.getFrozenColumns() > 0) sh.setFrozenColumns(0);
  let v = sh.getRange(1, 1, sh.getLastRow(), 10).getValues();
  const blocs = [];
  for (let i = 0; i < v.length; i++) {
    if (String(v[i][2]).trim() !== 'EXERCICE') continue;
    let j = i + 1;
    while (j < v.length && String(v[j][3]).trim() !== 'Tonnage prévu') j++;
    if (j > i + 1) blocs.push({ s: i + 2, e: j });
  }
  for (let b = blocs.length - 1; b >= 0; b--) {
    let { s, e } = blocs[b];
    const noms = sh.getRange(s, 3, e - s + 1, 1).getValues().map(x => String(x[0]).trim());
    if (!noms.includes('RENFO')) {
      let vuPrincipal = false;
      for (let k = 0; k < noms.length; k++) {
        if (estPrincipal_(noms[k])) { vuPrincipal = true; continue; }
        if (vuPrincipal && noms[k]) {
          const r = s + k;
          sh.insertRowBefore(r);
          sh.getRange(r, 3).setValue('RENFO');
          const ligne = sh.getRange(r, 3, 1, 11);
          ligne.merge().setHorizontalAlignment('center').setVerticalAlignment('middle')
            .setBackground('#000000').setFontColor('#ffffff').setFontWeight('bold').setFontStyle('normal');
          sh.setRowHeight(r, 26);
          e++;
          break;
        }
      }
    }
    const d = sh.getRange(s, 3, e - s + 1, 8).getValues();
    sh.getRange(s, 3, e - s + 1, 8).setBorder(null, null, null, null, null, true, '#d9dee8', FIN);
    for (let r = s + 1; r <= e; r++) {
      const a = d[r - s - 1], c = d[r - s];
      const na = String(a[0]).trim().toUpperCase(), nc = String(c[0]).trim().toUpperCase();
      if (!na || !nc) continue;
      if (na !== nc) sh.getRange(r, 3, 1, 11).setBorder(true, null, null, null, null, null, '#1f3361', MOY);
      else if (!/Back-off/.test(a[7]) && /Back-off/.test(c[7])) sh.getRange(r, 3, 1, 11).setBorder(true, null, null, null, null, null, '#3b4a66', PT);
    }
    sh.getRange(e + 1, 3, 1, 11).setBorder(true, null, null, null, null, null, '#1f3361', MOY);
  }
}
