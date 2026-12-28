// rend BADGE 12..61 sur une photo (une seule session navigateur)
const {chromium}=require('playwright'),path=require('path');
const [photo,fg,k,big,sub,out,ty]=process.argv.slice(2);const {a,c}=require('../palette.json')[k];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(let bs=12;bs<62;bs++){await pg.goto('file://'+path.resolve(__dirname,'da2.html')+'?'+new URLSearchParams({n:30,a,c,big,sub,ty,bs,img:'file://'+path.resolve(photo),fg:'file://'+path.resolve(fg)}));
await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(200);await pg.screenshot({path:path.join(out,String(bs-11).padStart(2,'0')+'.png'),clip:{x:0,y:0,width:1080,height:900}});}
await b.close();})();
