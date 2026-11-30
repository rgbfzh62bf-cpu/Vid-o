/**
 * RPE auto · fichier à part, ne touche pas Code.gs.
 * Semaine dupliquée + renommée (B14 W6, B11 · SEMAINE 6...) :
 * RPE cible = RPE de la semaine d'avant + 0,5 (max 10). "6-7" -> "6,5-7,5".
 * Une seule fois : choisir activerRpe dans la liste, puis Exécuter.
 */
const RPE_KEY = 'rpeTraitees';
const RPE_RE = /^B(?:LOC)?\s*(\d+)\s*(PIVOT)?\s*(?:·\s*)?(?:W|WEEK|S|SEM|SEMAINE)\s*(\d+)$/i;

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
    if (brut === null) { // 1er passage : onglets existants = déjà faits
      props.setProperty(RPE_KEY, JSON.stringify(sheets.filter(s => RPE_RE.test(s.getName().trim())).map(s => s.getSheetId())));
      return;
    }
    const faits = JSON.parse(brut);
    sheets.forEach(sh => {
      const m = sh.getName().trim().match(RPE_RE);
      if (!m || faits.indexOf(sh.getSheetId()) !== -1) return;
      const semaine = Number(m[3]);
      const prev = sheets.find(s => {
        const p = s.getName().trim().match(RPE_RE);
        return p && p[1] === m[1] && !!p[2] === !!m[2] && Number(p[3]) === semaine - 1;
      });
      if (prev) monterRpeOnglet(prev, sh);
      faits.push(sh.getSheetId());
    });
    props.setProperty(RPE_KEY, JSON.stringify(faits));
  } finally {
    lock.releaseLock();
  }
}

function monterRpeOnglet(prev, sh) {
  const n = Math.min(prev.getLastRow(), sh.getLastRow());
  const c = Math.min(prev.getLastColumn(), sh.getLastColumn());
  if (n < 1 || c < 1) return;
  const pv = prev.getRange(1, 1, n, c).getValues();
  const nv = sh.getRange(1, 1, n, c).getValues();
  const nf = sh.getRange(1, 1, n, c).getFormulas();
  let col = -1;
  for (let r = 0; r < n; r++) {
    const h = nv[r].map(v => String(v).replace(/\s+/g, ' ').trim().toUpperCase());
    if (h.indexOf('RPE CIBLE') !== -1) { col = h.indexOf('RPE CIBLE'); continue; }
    if (h.indexOf('RENFO') !== -1) { col = -1; continue; } // renfo : RPE fixe
    if (col < 0 || nf[r][col] || !/SQUAT|BENCH|DEADLIFT|COUCH|SOULEV/.test(h[2])) continue;
    if (String(nv[r][col]) !== String(pv[r][col])) continue; // déjà modifié à la main
    const v = plusRpe(pv[r][col]);
    if (v !== null) sh.getRange(r + 1, col + 1).setValue(v);
  }
}

function plusRpe(v) {
  if (typeof v === 'number') return v > 0 ? Math.min(10, v + 0.5) : null;
  const s = String(v).trim();
  if (!/^\d+([.,]\d+)?(\s*-\s*\d+([.,]\d+)?)?$/.test(s)) return null;
  const out = s.replace(/\d+([.,]\d+)?/g, x => String(Math.min(10, Number(x.replace(',', '.')) + 0.5)).replace('.', ','));
  return out.indexOf('-') !== -1 ? out : Number(out.replace(',', '.'));
}
