# Couverture Top 10 (même gabarit pour toutes les vidéos, sans visage) : seul le muscle change.
# usage: python3 tools/cover_top10.py "QUADRICEPS" [size=140]  -> cover.jpg 1080x1920 (+ raw/cover_grille.jpg = aperçu 3:4)
import sys, os, subprocess, urllib.parse
T = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(T) + '/'
kw = sys.argv[1]; size = sys.argv[2] if len(sys.argv) > 2 else '140'
u = 'file://' + T + '/cover.html?' + urllib.parse.urlencode({'kw': kw, 'size': size})
os.makedirs(B + 'raw', exist_ok=True)
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto(%r);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:%r,type:'jpeg',quality:92});
await p.screenshot({path:%r,type:'jpeg',quality:85,clip:{x:0,y:240,width:1080,height:1440}});await b.close();})();""" % (u, B + 'cover.jpg', B + 'raw/cover_grille.jpg')
subprocess.run(['node', '-e', js], check=True); print('ok', B + 'cover.jpg')
