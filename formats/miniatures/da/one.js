// node one.js <html> <n index0> <photo> <fg> <theme> "<GROS>" "<sous>" <out.png> [ty]
const {chromium}=require('playwright'),path=require('path');
const [html,n,photo,fg,k,big,sub,out,ty='400']=process.argv.slice(2);const bs=process.env.BS||'0';const {a,c}=require('../palette.json')[k];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+path.resolve(__dirname,html)+'?'+new URLSearchParams({n,a,c,big,sub,ty,bs,x:process.env.X||'',nb:process.env.NB||'',img:'file://'+path.resolve(photo),fg:'file://'+path.resolve(fg)}));
await pg.evaluate(()=>document.fonts.ready);await pg.evaluate(()=>{for(const e of document.querySelectorAll('#t .c,#deco .c')){const R=()=>{const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().width};let f=parseFloat(getComputedStyle(e).fontSize);while(R()>1000&&f>30){f-=4;e.style.fontSize=f+'px';}}});await pg.waitForTimeout(300);await pg.screenshot({path:out});await b.close();})();
