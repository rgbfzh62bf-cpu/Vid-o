// node apercu-photos.js → apercu-photos/*.png (cadre couleur avec vraies photos)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const P=require('./palette.json');const out=path.join(__dirname,'apercu-photos');fs.mkdirSync(out,{recursive:true});
const C=[['bras-croises','entrainement','TOP 10','exercices pecs'],['salle-casque','recup','5 ERREURS','de récup'],['fnsl','nutrition','1,6 g','de protéines par kilo'],
['bras-croises','idees','5 MYTHES','sur le gras'],['souleve-terre','entrainement','SOULEVÉ DE TERRE','5 erreurs'],['salle-casque','mental','66 JOURS','pour une habitude']];
const DY={'bras-croises':560,'salle-casque':600,'fnsl':230,'souleve-terre':330};
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});let i=0;
for(const [ph,k,big,sub] of C){const {c,a}=P[k];const img='file://'+path.join(__dirname,'photos',`alexis-${ph}.jpg`);
 await pg.goto('file://'+path.resolve(__dirname,'alt.html')+'?'+new URLSearchParams({mode:'cadre',dy:DY[ph],c,a,big,sub,img}));
 await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(250);await pg.screenshot({path:path.join(out,`${String(++i).padStart(2,'0')}.png`)});}
await b.close();})();
