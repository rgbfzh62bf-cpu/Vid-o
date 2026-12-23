// node overlay.js <v1|v2|v3> <en|fr> <sortie.png>   -> calque transparent 1080x1920
// Coordonnées = pixels de l'enregistrement d'écran 888x1920 (réel plein cadre sur 1731 px de haut).
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [v,l,out]=process.argv.slice(2),T=JSON.parse(fs.readFileSync(path.join(__dirname,'textes.json')))[v][l];
const K=1920/1731,DX=(1080/K-888)/2;
const f64=n=>fs.readFileSync(path.join(__dirname,'fonts',n)).toString('base64');
const esc=s=>s.replace(/&/g,'&amp;');
const t=(x,y,s,a,c,size,ls,fam='S')=>`<text x="${x}" y="${y}" text-anchor="${a}" fill="${c}" font-family="${fam}" font-size="${size}" letter-spacing="${ls}" xml:space="preserve">${s}</text>`;
let g='';
if(v==='v1'){const S=[56.6,0.4,'T'];
 g+=t(444,344,esc(T.titre),'middle','#fff',...S);
 T.liste.forEach((s,i)=>g+=t(444,480+67.85*i,'• '+esc(s),'middle','#fff',...S));
 T.fin.forEach((s,i)=>g+=t(444,1295+67.85*i,esc(s),'middle','#fff',...S));}
if(v==='v2'){const S=[69,1.4,'S'];
 T.paires.forEach(([a,b],i)=>g+=t(431,339+78*i,esc(a),'end','#FB2C4C',...S)+t(451,339+78*i,esc(b),'start','#4DBF37',...S));
 T.fin.forEach((s,i)=>g+=t(76,779+71.5*i,esc(s),'start','#fff',63,1.4));}
if(v==='v3'){
 g+=`<rect x="94" y="245.5" width="701" height="82.5" fill="#fff"/>`+t(444.5,303,esc(T.titre),'middle','#000',66,1.6);
 T.corps.forEach((s,i)=>{let r=false;const h=esc(s).split('*').map(p=>{const o=`<tspan fill="${r?'#E61550':'#fff'}">${p}</tspan>`;r=!r;return p?o:''}).join('');g+=t(166,391+52.03*i,h,'start','#fff',46.5,0.8)});}
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.setContent(`<style>@font-face{font-family:T;src:url(data:font/woff2;base64,${f64('tiktok-sans-latin-400-normal.woff2')})}@font-face{font-family:S;src:url(data:font/woff2;base64,${f64('eb-garamond-latin-500-normal.woff2')})}*{margin:0}</style><svg width="1080" height="1920"><g transform="scale(${K}) translate(${DX},0)">${g}</g></svg>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
const w=await p.evaluate(()=>[...document.querySelectorAll('text')].map(e=>{const b=e.getBBox();return [e.textContent.slice(0,32),Math.round(b.x),Math.round(b.x+b.width)]}));
console.log(w.map(x=>x.join(' | ')).join('\n'));
if(w.some(x=>x[1]<0||x[2]>870))console.log('ATTENTION: texte hors cadre');
await p.screenshot({path:out,omitBackground:true});await b.close()})();
