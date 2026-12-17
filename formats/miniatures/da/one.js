// node one.js <html> <n index0> <photo> <fg> <theme> "<GROS>" "<sous>" <out.png> [ty]
const {chromium}=require('playwright'),path=require('path');
const [html,n,photo,fg,k,big,sub,out,ty='400']=process.argv.slice(2);const bs=process.env.BS||'0';const {a,c}=require('../palette.json')[k];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+path.resolve(__dirname,html)+'?'+new URLSearchParams({n,a,c,big,sub,ty,bs,img:'file://'+path.resolve(photo),fg:'file://'+path.resolve(fg)}));
await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(300);await pg.screenshot({path:out});await b.close();})();
