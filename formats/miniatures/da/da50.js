// node da50.js <photo_c.png> <fg_c.png> <theme> "<GROS>" "<sous>" <outdir> [ty]
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const [photo,fg,k,big,sub,out,ty='400']=process.argv.slice(2);const {a,c}=require('../palette.json')[k];fs.mkdirSync(out,{recursive:true});
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});const names=[];
for(let n=0;;n++){await pg.goto('file://'+path.resolve(__dirname,process.env.HTML||'da50.html')+'?'+new URLSearchParams({n,a,c,big,sub,ty,img:'file://'+path.resolve(photo),fg:'file://'+path.resolve(fg)}));
 await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(250);const N=await pg.evaluate(()=>window.N);
 await pg.screenshot({path:path.join(out,String(n+1+(+process.env.OFF||0)).padStart(2,'0')+'.png')});names.push((n+1+(+process.env.OFF||0))+'. '+await pg.title());if(n+1>=N)break;}
fs.writeFileSync(path.join(out,'noms.txt'),names.join('\n'));await b.close();})();
