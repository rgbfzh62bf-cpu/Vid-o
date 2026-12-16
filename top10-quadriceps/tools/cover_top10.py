# Couverture Top 10 (même modèle pour toutes les vidéos) : image de la face cam + échelle 1-10 + « TOP 10 / <MUSCLE> / du pire au meilleur 📈 ».
# usage: cover_top10.py <temps_s_facecam> "<MUSCLE>"  -> cover.jpg (1080x1920 ; texte dans la zone 3:4 de la grille)
import sys, os, subprocess
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
t, muscle = sys.argv[1], sys.argv[2]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', t, '-i', B + 'assets/facecam.mp4', '-frames:v', '1', '-q:v', '2', B + 'raw/cover_bg.jpg'], check=True)
html = open(B + 'tools/cover.html').read().replace('__MUSCLE__', muscle)
open(B + 'tools/_cover.html', 'w').write(html)
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://%s');await p.waitForTimeout(800);await p.screenshot({path:'%s',type:'jpeg',quality:92});await b.close();})();""" % (B + 'tools/_cover.html', B + 'cover.jpg')
subprocess.run(['node', '-e', js], check=True); os.remove(B + 'tools/_cover.html'); print('ok', B + 'cover.jpg')
