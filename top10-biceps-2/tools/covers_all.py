# Toutes les couvertures Top 10 -> formats/top10/couvertures/<slug>.jpg (même gabarit, seul le muscle change)
import os, subprocess, urllib.parse, json
T = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(T, '../../couvertures')
C = [('biceps', 'BICEPS', 140), ('triceps', 'TRICEPS', 140), ('dos', 'DOS', 140),
     ('perte-de-gras', 'PERTE<br>DE GRAS', 122), ('quadriceps', 'QUADRICEPS', 140), ('epaules', 'ÉPAULES', 140)]
L = [['file://' + T + '/cover.html?' + urllib.parse.urlencode({'kw': k, 'size': s}), os.path.abspath(O + '/' + f + '.jpg')] for f, k, s in C]
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [u,o] of %s){await p.goto(u);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:o,type:'jpeg',quality:92});}await b.close();})();""" % json.dumps(L)
subprocess.run(['node', '-e', js], check=True); print('ok', len(L))
