// Aperçu couvertures AVEC VISAGE : node apercu-visage.js [face.png]
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const P=require('./palette.json');const out=path.join(__dirname,'apercu-visage');fs.mkdirSync(out,{recursive:true});
const face='file://'+path.resolve(process.argv[2]||path.join(__dirname,'face-demo.png'));
const C=[['entrainement','LE CLASSEMENT','TOP 10','EXERCICES','POUR LES PECS'],['nutrition','STATS DE LA VRAIE VIE','1,6 g','de protéines|par kilo','POUR PRENDRE DU MUSCLE'],['recup','NE JAMAIS FAIRE','5 ERREURS','qui gâchent|ta récup','POUR RÉCUPÉRER'],
['idees','STATS DE LA VRAIE VIE','0 %','de gras perdu|avec les abdos','LE MYTHE DU GAINAGE'],['nutrition','LE CLASSEMENT','TOP 10','ALIMENTS','LES PLUS PROTÉINÉS'],['entrainement','NE JAMAIS FAIRE','5 ERREURS','en musculation','À ÉVITER ABSOLUMENT'],
['nutrition','NE JAMAIS FAIRE','5 ERREURS','en déficit|calorique','POUR PERDRE DU GRAS'],['mental','STATS DE LA VRAIE VIE','66 JOURS','pour créer|une habitude','PAS 21 JOURS'],['entrainement','LE CLASSEMENT','TOP 10','EXERCICES','POUR LE DOS'],
['corps','STATS DE LA VRAIE VIE','600+','muscles dans|ton corps','ET TU EN OUBLIES'],['idees','NE JAMAIS FAIRE','5 MYTHES','sur la perte|de gras','QUE TU CROIS ENCORE'],['recup','STATS DE LA VRAIE VIE','7 H','de sommeil|minimum','PAS DE MUSCLE SANS DODO']];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
let i=0;for(const [k,fmt,big,sub,sujet] of C){const {c,a}=P[k];
 await pg.goto('file://'+path.resolve(__dirname,'cover.html')+'?'+new URLSearchParams({c,a,fmt,big,sub,sujet,face}));
 await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(150);await pg.screenshot({path:path.join(out,`${String(++i).padStart(2,'0')}.png`)});}
await b.close();})();
