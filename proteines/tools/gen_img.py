# Images FLUX schnell (HF Space connecté) -> assets/img/<id>.webp
import sys, shutil
from gradio_client import Client
D='/home/user/Vid-o/proteines/assets/img/'
STY=', realistic photo, shot on iPhone, natural light, moody, high detail, no text, no logo'
I={
 'i1':('grilled chicken breast sliced on a wooden board, dark kitchen',768,1152),
 'i2':('protein shaker bottle on a bench in a dark gym at night',768,1152),
 'i3':('a dozen eggs in an open carton on a kitchen counter',768,1152),
 'i4':('athletic man doing heavy barbell squat in a gritty gym, back view',768,1152),
 'plat':('home cooked plate with steak, pasta and green beans, plain yogurt next to it, family kitchen table',768,1152),
 'whey':('huge tub of whey protein powder, shaker and egg cartons stacked, influencer style kitchen',768,1152),
 'etudes':('stack of printed scientific research papers with charts on a desk, reading glasses',768,1152),
 'muscu':('man training biceps with dumbbells in a gym, side view, focus on arm muscle',768,1152),
 'balance':('bare feet on a digital bathroom scale, wooden floor',768,1152),
 'poulet':('grilled chicken breast fillet in a pan, close up',768,1152),
 'cabillaud':('baked white cod fillet with lemon on a plate, close up',768,1152),
 'fromage':('bowl of plain fromage blanc, fresh white cheese, with a spoon, close up',768,1152),
 'repas':('simple homemade dinner on a table, rice, vegetables, bread, glass of water, top view',768,1152),
}
c=Client('https://black-forest-labs-flux-1-schnell.hf.space')
for k,(p,w,h) in I.items():
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    r,seed=c.predict(p+STY,7,False,w,h,4,api_name='/infer')
    shutil.copy(r if isinstance(r,str) else r['path'],D+k+'.webp'); print(k,'ok')
