// node render.js -> PNG 1080x1920 par couverture (liste ci-dessous)
const {chromium}=require('playwright');const path=require('path');
const C=[
 {f:'2026-12-14-proteines',tag:'NUTRITION',kw:'PROTÉINES',size:158,q:'Combien<br>par jour ?'},
 {f:'2026-12-15-series-repetitions',tag:'ENTRAÎNEMENT',kw:'SÉRIES ×<br>RÉPÉTITIONS',size:122,q:'Force<br>ou muscle ?'},
 {f:'2026-12-16-cardio-muscle',tag:'ENTRAÎNEMENT',kw:'CARDIO',size:158,q:'Il te fait perdre<br>du muscle ?'},
 {f:'2026-12-13-stats-sport',tag:'MOTIVATION',kw:'SPORT ?',size:158,q:'T\'en fais déjà<br>plus que tu crois'},
 {f:'2026-12-20-sommeil',tag:'RÉCUPÉRATION',kw:'SOMMEIL',size:158,q:'5 h 30 = deux fois<br>moins de gras ?'},
];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(const c of C){const u='file://'+path.join(__dirname,'cover.html')+'?'+new URLSearchParams(c);
await pg.goto(u);await pg.evaluate(()=>document.fonts.ready);
await pg.screenshot({path:path.join(__dirname,c.f+'.png')});
await pg.screenshot({path:path.join(__dirname,'apercu-grille',c.f+'.png'),clip:{x:0,y:240,width:1080,height:1440}});}
await b.close();})();
