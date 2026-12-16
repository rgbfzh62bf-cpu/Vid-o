// node render.js <fond.png|none> <sortie.png> "<SUJET>" "<MOT NON>" "<MOT OUI (| = retour ligne)>" [theme: nutrition|entrainement|recup|idees|mental]
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [bg,out,sujet,non,oui,theme]=process.argv.slice(2);
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
const q=new URLSearchParams({bg:'file://'+path.resolve(bg),sujet,non,oui,face:bg==='none'?'0':'1',theme:theme||''});
await pg.goto('file://'+path.resolve(__dirname,'miniature.html')+'?'+q);
await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(400);
await pg.screenshot({path:out});await b.close();})();
