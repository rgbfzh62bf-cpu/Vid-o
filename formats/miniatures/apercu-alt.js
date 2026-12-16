// node apercu-alt.js [portrait.png] → apercu-alt/<mode>-<n>.png
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const P=require('./palette.json');const out=path.join(__dirname,'apercu-alt');fs.mkdirSync(out,{recursive:true});
const img='file://'+path.resolve(process.argv[2]||path.join(__dirname,'portrait-demo.png'));
const C=[['entrainement','TOP 10','exercices pecs'],['nutrition','1,6 g','de protéines par kilo'],['recup','5 ERREURS','de récup']];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(const mode of ['cadre','youtube','split'])for(let i=0;i<3;i++){const [k,big,sub]=C[i];const {c,a}=P[k];
 await pg.goto('file://'+path.resolve(__dirname,'alt.html')+'?'+new URLSearchParams({mode,c,a,big,sub,img}));
 await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(200);await pg.screenshot({path:path.join(out,`${mode}-${i+1}.png`)});}
await b.close();})();
