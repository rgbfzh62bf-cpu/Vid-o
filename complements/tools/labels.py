# Étiquettes justes par-dessus les images générées
from PIL import Image,ImageDraw,ImageFont
f=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf',s)
def lab(k,box,lines):
    im=Image.open(f'assets/ex/{k}.webp').convert('RGB');W,H=im.size;x0,y0,x1,y1=[int(v) for v in (box[0]*W,box[1]*H,box[2]*W,box[3]*H)]
    px=im.load();o=im.copy();q=o.load()
    for y in range(y0,y1):
        for x in range(x0,x1):
            u=(y-y0)/(y1-y0);a=px[x,y0-2];b=px[x,y1+2];q[x,y]=tuple(int(a[c]*(1-u)+b[c]*u) for c in range(3))
    d=ImageDraw.Draw(o);cy=(y0+y1)/2-sum(s for _,s in lines)*.6
    for t,s in lines:
        while d.textlength(t,font=f(s))>(x1-x0)*.96:s-=1
        d.text(((x0+x1)/2,cy),t,font=f(s),fill='#1a1a1a',anchor='mt');cy+=s*1.2
    o.save(f'assets/ex/{k}.png')
lab('e1',(.24,.505,.475,.71),[('CRÉATINE',70),('MONOHYDRATE',38)]);lab('e5',(.40,.46,.63,.56),[('MAGNÉSIUM',56),('+ ZINC',38)])
im=Image.open('assets/ex/e4.webp').convert('RGB');W,H=im.size;ImageDraw.Draw(im).text((W*.55,H*.12),'COLLAGÈNE',font=f(100),fill='#1a1a1a',anchor='mm');im.save('assets/ex/e4.png')
# vignettes carrées serrées sur le produit
from PIL import Image as I
for k,(cx,cy,s) in dict(e1=(.51,.53,.86),e2=(.44,.5,.98),e3=(.40,.47,.94),e4=(.44,.47,.88),e5=(.49,.52,.94)).items():
    im=I.open(f'assets/ex/{k}.png');W,H=im.size;h=s*H/2;x=min(max(cx*W,h),W-h);y=min(max(cy*H,h),H-h);im.crop((int(x-h),int(y-h),int(x+h),int(y+h))).resize((400,400)).save(f'assets/ex/t{k[1]}.png')
im=I.open('assets/ex/e4.webp').convert('RGB');W,H=im.size;h=.44*H;t=im.crop((int(.45*W-h),int(.55*H-h),int(.45*W+h),int(.55*H+h))).resize((400,400));ImageDraw.Draw(t).text((200,42),'COLLAGÈNE',font=f(70),fill='#1a1a1a',anchor='mm');t.save('assets/ex/t4.png')
