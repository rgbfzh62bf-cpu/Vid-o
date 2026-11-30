/**
 * RPE + charges auto · fichier RPE.gs, appelé par traiterRpe(); à la fin de traiter() dans Code.gs.
 * Nouvelle semaine n (B11 · SEMAINE 7, B14 W6...), mouvements principaux seulement (avant RENFO) :
 *  - RPE cible = semaine n-1 + 0,5 (max 10). Renfo fixe.
 *  - KG = semaine n-1 + pas (squat 5, bench 2,5, deadlift 7,5).
 *    Si la semaine n-1 a été baissée/modifiée à la main (≠ semaine n-2 + pas) : on l'ignore,
 *    KG = semaine n-2 + 2 × pas (progression normale).
 */
const RPE_KEY = 'rpeTraitees';
const RPE_RE = /^B(?:LOC)?\s*(\d+)\s*(PIVOT)?\s*(?:·\s*)?(?:W|WEEK|S|SEM|SEMAINE)\s*(\d+)$/i;
const RPE_LIFT = /SQUAT|BENCH|DEADLIFT|COUCH|SOULEV|RDL/;

function activerRpe() {
  const ss = SpreadsheetApp.getActive();
  const ids = ss.getSheets().filter(s => RPE_RE.test(s.getName())).map(s => s.getSheetId());
  PropertiesService.getDocumentProperties().setProperty(RPE_KEY, JSON.stringify(ids));
  ScriptApp.getProjectTriggers()
    .filter(t => t.getHandlerFunction() === 'traiterRpe')
    .forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('traiterRpe').forSpreadsheet(ss).onChange().create();
  ss.toast('RPE auto activé : +0,5 à chaque nouvelle semaine.', 'Coaching', 8);
}

function traiterRpe() {
  const lock = LockService.getDocumentLock();
  if (!lock.tryLock(20000)) return;
  try {
    const ss = SpreadsheetApp.getActive();
    const props = PropertiesService.getDocumentProperties();
    const sheets = ss.getSheets();
    const brut = props.getProperty(RPE_KEY);
    if (brut === null) {
      props.setProperty(RPE_KEY, JSON.stringify(sheets.filter(s => RPE_RE.test(s.getName().trim())).map(s => s.getSheetId())));
      return;
    }
    const faits = JSON.parse(brut);
    const trouver = (m, sem) => sheets.find(s => {
      const p = s.getName().trim().match(RPE_RE);
      return p && p[1] === m[1] && !!p[2] === !!m[2] && Number(p[3]) === sem;
    });
    sheets.forEach(sh => {
      const m = sh.getName().trim().match(RPE_RE);
      if (!m || faits.indexOf(sh.getSheetId()) !== -1) return;
      const sem = Number(m[3]);
      const prev = trouver(m, sem - 1);
      if (prev) monterRpeOnglet(prev, sh, trouver(m, sem - 2));
      faits.push(sh.getSheetId());
    });
    props.setProperty(RPE_KEY, JSON.stringify(faits));
  } finally {
    lock.releaseLock();
  }
}

function monterRpeOnglet(prev, sh, prev2) {
  const n = Math.min(prev.getLastRow(), sh.getLastRow());
  const c = Math.min(prev.getLastColumn(), sh.getLastColumn());
  if (n < 1 || c < 1) return;
  const pv = prev.getRange(1, 1, n, c).getValues();
  const nv = sh.getRange(1, 1, n, c).getValues();
  const nf = sh.getRange(1, 1, n, c).getFormulas();
  const p2 = prev2 ? prev2.getRange(1, 1, Math.min(n, prev2.getLastRow()), c).getValues() : [];
  const maj = (s) => String(s).replace(/\s+/g, ' ').trim().toUpperCase();
  let col = -1, kg = -1;
  for (let r = 0; r < n; r++) {
    const h = nv[r].map(maj);
    if (h.indexOf('RPE CIBLE') !== -1) { col = h.indexOf('RPE CIBLE'); kg = h.indexOf('KG'); continue; }
    if (h.indexOf('RENFO') !== -1) { col = -1; continue; }
    const nom = h[2];
    if (col < 0 || !RPE_LIFT.test(nom)) continue;

    // RPE
    if (!nf[r][col] && String(nv[r][col]) === String(pv[r][col])) {
      const v = plusRpe(pv[r][col]);
      if (v !== null) sh.getRange(r + 1, col + 1).setValue(v);
    }

    // Charges
    if (kg >= 0 && !nf[r][kg]) {
      const a = pv[r][kg];
      if (typeof a !== 'number' || a <= 0) continue;
      const pas = pasKg(nom);
      let cible = a + pas;
      const b = p2[r] && maj(p2[r][2]) === nom ? p2[r][kg] : null;
      if (typeof b === 'number' && b > 0 && Math.abs(a - (b + pas)) > 0.01) cible = b + 2 * pas;
      const cur = nv[r][kg];
      if (typeof cur === 'number' && (Math.abs(cur - a) < 0.01 || Math.abs(cur - (a + pas)) < 0.01)) {
        sh.getRange(r + 1, kg + 1).setValue(cible);
      }
    }
  }
}

function pasKg(nom) {
  if (/DEADLIFT|SOULEV|RDL/.test(nom)) return 7.5;
  if (/SQUAT/.test(nom)) return 5;
  return 2.5;
}

function plusRpe(v) {
  if (typeof v === 'number') return v > 0 ? Math.min(10, v + 0.5) : null;
  const s = String(v).trim();
  if (!/^\d+([.,]\d+)?(\s*-\s*\d+([.,]\d+)?)?$/.test(s)) return null;
  const out = s.replace(/\d+([.,]\d+)?/g, x => String(Math.min(10, Number(x.replace(',', '.')) + 0.5)).replace('.', ','));
  return out.indexOf('-') !== -1 ? out : Number(out.replace(',', '.'));
}
