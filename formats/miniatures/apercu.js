// Aperçu du système : node apercu.js → apercu/*.png (2 formats × 6 thèmes)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const P=require('./palette.json');const out=path.join(__dirname,'apercu');fs.mkdirSync(out,{recursive:true});
const NJ={nutrition:["EN DÉFICIT CALORIQUE","SAUTER|DES REPAS","MANGER|PROTÉINÉ"],entrainement:["EN MUSCULATION","IMPROVISER","PLANIFIER"],recup:["POUR RÉCUPÉRER","DORMIR|5 H","DORMIR|8 H"],idees:["POUR PERDRE DU GRAS","FAIRE|DES ABDOS","MANGER|MOINS"],mental:["POUR TENIR LE RYTHME","ATTENDRE LA|MOTIVATION","CRÉER UNE|ROUTINE"],corps:["POUR TES ARTICULATIONS","BLOQUER|LE DOS","GAINER"]};
const ST={nutrition:["1,6 g","de protéines par kilo|suffisent","POUR PRENDRE DU MUSCLE"],entrainement:["6 À 30","répétitions marchent|pour le muscle","SI TU VAS PRÈS DE L'ÉCHEC"],recup:["7 H","de sommeil minimum|pour récupérer","PAS DE MUSCLE SANS DODO"],idees:["0 %","de gras en moins sur|le ventre avec les abdos seuls","LE MYTHE DU GAINAGE"],mental:["66 JOURS","en moyenne pour|créer une habitude","PAS 21 JOURS"],corps:["600+","muscles dans|ton corps","ET TU EN OUBLIES"]};
const TOP=[['entrainement','EXERCICES','POUR LES PECS','DIPS|DÉVELOPPÉ INCLINÉ|ÉCARTÉ POULIE'],['entrainement','EXERCICES','POUR LE DOS','TRACTIONS|ROWING BARRE|TIRAGE POITRINE'],['nutrition','ALIMENTS','LES PLUS PROTÉINÉS','BLANC DE POULET|SKYR|THON'],['entrainement','EXERCICES','POUR TES ÉPAULES','ÉLÉVATIONS LATÉRALES|DÉVELOPPÉ MILITAIRE|FACE PULL']];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
const shot=async(file,q,f)=>{await pg.goto('file://'+file+'?'+new URLSearchParams(q));await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(120);await pg.screenshot({path:path.join(out,f)});};
for(const k in P){const {c,a}=P[k];
 const [sujet,non,oui]=NJ[k];await shot(path.resolve(__dirname,'../ne-jamais-faire/miniature/miniature.html'),{face:'0',sujet,non,oui,c,t1:a,t2b:a,ban:a,h:'#fff',flat:1},`nj-${k}.png`);
 const [num,txt,s]=ST[k];await shot(path.resolve(__dirname,'stats.html'),{c,a,num,txt,sujet:s},`st-${k}.png`);}
for(const [k,quoi,sujet,l] of TOP){const {c,a}=P[k];await shot(path.resolve(__dirname,'top10.html'),{c,a,quoi,sujet,l},`top-${sujet.split(' ').pop().toLowerCase()}.png`);}
await b.close();})();
