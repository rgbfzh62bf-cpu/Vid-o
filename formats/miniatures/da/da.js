// node da.js <photo.png> <fg.png|-> <theme> <mode impact|bandeau|derriere|surligne> "<GROS>" "<sous-titre>" <out.png> [dy]
const {chromium}=require('playwright'),path=require('path');
const [photo,fg,k,mode,big,sub,out,dy='0']=process.argv.slice(2);const {a}=require('../palette.json')[k];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+path.resolve(__dirname,'da.html')+'?'+new URLSearchParams({mode,a,big,sub,dy,img:'file://'+path.resolve(photo),fg:fg==='-'?'':'file://'+path.resolve(fg),ty:process.env.TY||'',bs:process.env.BS||'0'}));
await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(400);await pg.screenshot({path:out});await b.close();})();
