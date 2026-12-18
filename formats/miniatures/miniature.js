// Miniature style choisi (cadre couleur, titre en haut, photo fondue).
// node miniature.js <photo> <theme> "<GROS TITRE>" "<sous-titre>" <sortie.png> [dy=520]
// theme = clé de palette.json (nutrition, entrainement, recup, idees, mental, corps)
const {chromium}=require('playwright');const path=require('path');
const [photo,k,big,sub,out,dy='520']=process.argv.slice(2);const {c,a}=require('./palette.json')[k];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+path.resolve(__dirname,'alt.html')+'?'+new URLSearchParams({mode:'cadre',dy,c,a,big,sub,img:'file://'+path.resolve(photo)}));
await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(300);await pg.screenshot({path:out});await b.close();})();
