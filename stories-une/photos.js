// Exporte les stories photo (PNG 1080x1920) depuis les compositions, dans leur état final (sans GSAP)
const {chromium}=require('playwright');
const FIN={
 'alexis-story':['resultats/story-alexis-avant-apres.png','#h1,#h2,#q,.dim{display:none!important}#lb{opacity:1!important}'],
 'romain-story':['avis/story-avis-romain.png','.s{opacity:1!important}']};
(async()=>{const b=await chromium.launch();
await Promise.all(Object.entries(FIN).map(async([dir,[out,css]])=>{
  const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.route('https://**',r=>r.abort());
  await p.goto('file://'+__dirname+'/'+dir+'/index.html');
  await p.addStyleTag({content:css});
  if(dir==='alexis-story')await p.evaluate(()=>{document.querySelector('#la .tag').textContent='Avant · 2018';document.querySelector('#lb .tag').textContent='Après · 2026'});
  await p.evaluate(()=>document.fonts.ready);
  await p.screenshot({path:__dirname+'/'+out})}));
await b.close()})().catch(e=>{console.error(e);process.exit(1)})
