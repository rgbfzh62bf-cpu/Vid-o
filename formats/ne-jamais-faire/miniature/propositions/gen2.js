// Génère 3 palettes × 5 thèmes. node gen2.js
const {chromium}=require('playwright');const path=require('path');
const T=[["EN DÉFICIT CALORIQUE","SAUTER|DES REPAS","MANGER|PROTÉINÉ"],["EN MUSCULATION","IMPROVISER","PLANIFIER"],["POUR RÉCUPÉRER","DORMIR|5 H","DORMIR|8 H"],["POUR PERDRE DU GRAS","FAIRE|DES ABDOS","MANGER|MOINS"],["POUR TENIR LE RYTHME","ATTENDRE LA|MOTIVATION","CRÉER UNE|ROUTINE"]];
const P={
 A:[["#17352A","#FFB200"],["#0E1B33","#4DA8FF"],["#231A3B","#B99AFF"],["#3A1717","#FF7A66"],["#2E2418","#F5C98A"]].map(([c,a])=>({c,t1:a,t2b:a,ban:a,h:'#fff'})),
 B:[["#F4E6D3","#E8590C"],["#E2EBF5","#1D4ED8"],["#ECE5F6","#6D28D9"],["#F6EDC6","#B45309"],["#F6E1DF","#DB2777"]].map(([c,a])=>({c,t1:'#111',t2:'#111',t2b:a,banbg:a,ban:'#fff',h:'#111',flat:1})),
 A2:[["#B87500","#FFD66B"],["#1F63B5","#A8D8FF"],["#5E43B3","#DCCBFF"],["#B23A2E","#FFC2B5"],["#94603A","#FFE3B8"]].map(([c,a])=>({c,t1:a,t2b:a,ban:a,h:'#fff',flat:1})),
 C:[["#C2573D","#FFE2B8"],["#5F826A","#F2E8C9"],["#3D5A73","#FFD27A"],["#C9971C","#FFF3C4"],["#6B3A58","#FFC7D9"]].map(([c,a])=>({c,t1:a,t2b:a,ban:a,h:'#fff',flat:1}))};
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(const k of (process.argv[2]||'A,B,C,A2').split(','))for(let i=0;i<5;i++){const [sujet,non,oui]=T[i];
 const q=new URLSearchParams({face:'0',sujet,non,oui,...P[k][i]});
 await pg.goto('file://'+path.resolve(__dirname,'../miniature.html')+'?'+q);await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(150);
 await pg.screenshot({path:path.join(__dirname,`${k}${i+1}.png`)});}
await b.close();})();
