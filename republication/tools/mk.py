import re,shutil,glob,os
S='/tmp/claude-0/s/183252458597/scratchpad/';W=S+'w/'
G=S+'npm/package/dist/gsap.min.js'
def fin(d):
    os.makedirs(d+'/assets',exist_ok=True); shutil.copy(G,d+'/assets/gsap.min.js')
    for f in glob.glob(d+'/index.html')+glob.glob(d+'/compositions/**/*.html',recursive=True):
        t=open(f).read(); t2=re.sub(r'https://cdn\.jsdelivr\.net/npm/gsap@[\d.]+/dist/gsap\.min\.js','assets/gsap.min.js',t)
        if t2!=t: open(f,'w').write(t2)
def cp(a,n):
    shutil.rmtree(W+n,ignore_errors=True); shutil.copytree(S+'p/'+a,W+n,ignore=shutil.ignore_patterns('renders','.hyperframes','raw')); return W+n
def sub(d,pairs):
    for f in glob.glob(d+'/index.html')+glob.glob(d+'/compositions/**/*.html',recursive=True):
        t=open(f).read()
        for a,b in pairs: t=re.sub(a,b,t,flags=re.I)
        open(f,'w').write(t)
def rgb(h): return ', '.join(str(int(h[i:i+2],16)) for i in (1,3,5))
size=[(r'(\.big \{ font-size: )72px',r'\g<1>78px'),(r'(\.num \{ display: block; font-size: )44px',r'\g<1>52px')]
for a,n,c,dk in [('abdos/abdos-tofu','abdos','#FF9F1C','#D97F00'),('tractions/tractions-tofu','tractions','#2EE6FF','#12B5CC'),('pompes/pompes-tofu','pompes','#FFD60A','#D9B400'),('squat/squat-tofu','squat','#FF6FA8','#D94F86')]:
    d=cp(a,n); sub(d,[('#c8ff2e',c),('#a6e01a',dk),(r'200, ?255, ?46',rgb(c))]+(size[1:] if n=='abdos' else size)); fin(d)
d=cp('mofu/mofu-erreurs','mofu'); sub(d,[('#e0a458','#7FD6A4'),('#b8742e','#1F8A5B'),(r'224, ?164, ?88',rgb('#7FD6A4')),(r'(font-weight:700; font-size:)54px',r'\g<1>60px'),(r'(font-size:)64px(; color:#7FD6A4)',r'\g<1>70px\2')]); fin(d)
# videos dont la face cam n'est plus dispo : rendu d'origine + calque recolorise au meme endroit
def bake(n,src,dur,ov,id):
    d=W+n; shutil.rmtree(d,ignore_errors=True); os.makedirs(d+'/assets'); os.makedirs(d+'/compositions')
    shutil.copy(S+'src/'+src,d+'/assets/base.mp4'); open(d+f'/compositions/{id}.html','w').write(ov)
    open(d+'/hyperframes.json','w').write(open(S+'p/glucides/glucides/hyperframes.json').read())
    open(d+'/index.html','w').write(f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><script src="assets/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}#root{{position:relative;width:100%;height:100%;overflow:hidden}}#base{{position:absolute;inset:0;width:1080px;height:1920px}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920">
<video id="base" class="clip" src="assets/base.mp4" data-start="0" data-duration="{dur}" data-track-index="0" muted></video>
<div id="ov" data-composition-id="{id}" data-composition-src="compositions/{id}.html" data-start="0" data-duration="{dur}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>
</div><script>window.__timelines=window.__timelines||{{}};window.__timelines["main"]=gsap.timeline({{paused:true}});</script></body></html>''')
    fin(d)
for n,p,src,dur,c in [('glucides','glucides/glucides','glucides.mp4',48.32,'#FFC21A'),('physiques','physiques/physiques','physiques.mp4',28.03,'#5FE3FF')]:
    t=open(S+'p/'+p+'/compositions/captions.html').read()
    assert 'color:#fff' in t
    t=t.replace('color:#fff',f'color:{c}; -webkit-text-stroke:3px {c}; paint-order:stroke fill',1); bake(n,src,dur,t,'captions')
t=open('/home/user/Vid-o/ne-pas-faire-muscle/compositions/overlay.html').read()
t=t.replace('--yellow:#FFB200','--yellow:#35D0FF').replace('--red:#FF2B1C','--red:#FF4D6D').replace('--green:#22D11E','--green:#1FE0B0').replace('--barRed:#FF1E00','--barRed:#E0113F').replace('--barGreen:#00C800','--barGreen:#00A884')
t=t.replace('    <div id="shadeTop" class="abs"></div>\n    <div id="shadeBot" class="abs"></div>\n','').replace('#t1 {','.word { opacity:0; }\n    #t1, .hd span { -webkit-text-stroke:3px currentColor; paint-order:stroke fill; }\n    #end1, #end2, #dark, #t2, #handle { display:none; }\n    #t1 {')
t=t.replace('      window.__timelines["overlay"]','      tl.to(["#t1","#hdL","#hdR","#rows"], { opacity: 0, duration: 0.45, ease: "power1.out" }, END);\n      window.__timelines["overlay"]')
bake('npf','npf.mp4',30.2,t,'overlay')
