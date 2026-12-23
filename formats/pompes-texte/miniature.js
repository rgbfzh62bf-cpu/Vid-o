// node miniature.js  -> miniatures/v1-3.png (1080x1920). Zone grille Insta 3:4 = y 240 à 1680.
// Personnage optionnel : miniatures/perso.png (1080x1920 transparent, user détouré en pompe haute).
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const D=__dirname,u=(p,m)=>`data:${m};base64,`+fs.readFileSync(path.join(D,p)).toString('base64');
const T=[["90 % de ton","assiette","#fff"],["Stressé ?","Cours.","#FB2C4C"],["Donne-toi","6 mois","#fff"]];
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
const perso=fs.existsSync(path.join(D,'miniatures/perso.png'))?`<img src="${u('miniatures/perso.png','image/png')}">`:'';
for(let i=0;i<3;i++){const [a,k,c]=T[i];
await p.setContent(`<style>@font-face{font-family:S;src:url(${u('fonts/eb-garamond-latin-500-normal.woff2','font/woff2')})}*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden}img{position:absolute;inset:0}
.t{position:absolute;left:0;right:0;top:420px;text-align:center;font:500 190px/1 S;letter-spacing:2px}.a{color:${c};white-space:nowrap}.k{display:inline-block;margin-top:34px;padding:4px 52px 34px;background:#fff;color:#000;font-size:220px}</style>
<img src="${u(`fonds/fond${i+1}.png`,'image/png')}">${perso}<div class=t><div class=a>${a}</div><div class=k>${k}</div></div>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.a,.k')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [q.left|0,q.right|0,q.bottom|0]}).join(' / ')));
await p.screenshot({path:path.join(D,`miniatures/v${i+1}.png`)});}
await b.close()})();
