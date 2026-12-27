// Story avis (PNG 1080x1920) : node stories-une/avis.js <prenom>  (source avis-gabarit/<prenom>.html)
const {chromium}=require('playwright');const n=process.argv[2];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/avis-gabarit/'+n+'.html');await p.evaluate(()=>document.fonts.ready);
console.log('marge texte/signature px',await p.evaluate(()=>document.querySelector('#sign').getBoundingClientRect().top-[...document.querySelectorAll('.s')].pop().getBoundingClientRect().bottom));
await p.screenshot({path:__dirname+'/avis/story-avis-'+n+'.png'});await b.close()})()
