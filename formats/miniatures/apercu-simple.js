// Aperçu version SIMPLE : node apercu-simple.js [image.png]
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const P=require('./palette.json');const out=path.join(__dirname,'apercu-simple');fs.mkdirSync(out,{recursive:true});
const img='file://'+path.resolve(process.argv[2]||path.join(__dirname,'frame-demo.png'));
const C=[['entrainement','TOP 10','exercices pecs'],['nutrition','1,6 g','de protéines|par kilo'],['recup','5 ERREURS','de récup'],
['idees','0 %','de gras perdu|avec les abdos'],['nutrition','TOP 10','aliments protéinés'],['entrainement','5 ERREURS','en muscu'],
['nutrition','5 ERREURS','en déficit'],['mental','66 JOURS','pour une habitude'],['entrainement','TOP 10','exercices dos'],
['corps','600+','muscles'],['idees','5 MYTHES','sur le gras'],['recup','7 H','de sommeil']];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
let i=0;for(const [k,big,sub] of C){const {c,a}=P[k];
 await pg.goto('file://'+path.resolve(__dirname,'simple.html')+'?'+new URLSearchParams({c,a,big,sub,img}));
 await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(200);await pg.screenshot({path:path.join(out,`${String(++i).padStart(2,'0')}.png`)});}
await b.close();})();
