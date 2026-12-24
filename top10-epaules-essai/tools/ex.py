# Photos free-exercise-db (domaine public) -> assets/ex/eN_a.jpg (départ) / eN_b.jpg (arrivée), 4:3
import sys
from PIL import Image,ImageFilter,ImageEnhance,ImageDraw
SRC=sys.argv[1]
C={10:('Standing_Dumbbell_Upright_Row',(125,0,533,400),1),9:('Front_Dumbbell_Raise',(180,0,533,400),0),8:('Standing_Military_Press',(150,0,533,400),0),
7:('Arnold_Dumbbell_Press',(130,0,680,510),0),6:('Face_Pull',(60,0,640,480),0),5:('Side_Lateral_Raise',(165,60,500,375),0),4:('Dumbbell_Shoulder_Press',(160,0,613,460),0),
3:('Seated_Bent-Over_Rear_Delt_Raise',(55,40,640,480),0),2:('Machine_Shoulder_Military_Press',(110,0,613,460),0),1:('Standing_Low-Pulley_Deltoid_Raise',(230,50,440,330),1)}
sh=Image.new('RGB',(5*340,4*255))
for n,(name,(x,y,w,h),swap) in C.items():
    for k in (0,1):
        im=Image.open(f'{SRC}/{name}_{k^swap}.jpg').convert('RGB').crop((x,y,x+w,y+h)).resize((960,720),Image.LANCZOS)
        im=ImageEnhance.Brightness(im).enhance(1.12)
        # passants flous en arrière-plan
        for b in {(1,0):[(95,10,240,310)],(1,1):[(125,0,240,122)],(2,0):[(480,30,590,165)],(2,1):[(480,60,565,150)]}.get((n,k),[]):
            m=Image.new('L',im.size,0); ImageDraw.Draw(m).rectangle(b,fill=255); m=m.filter(ImageFilter.GaussianBlur(9))
            im=Image.composite(im.filter(ImageFilter.GaussianBlur(26)),im,m)
        im.save(f'assets/ex/e{n}_{"ab"[k]}.jpg',quality=88)
        sh.paste(im.resize((340,255)),(((10-n)%5)*340,((10-n)//5)*510+k*255))
sh.save('raw/ex.jpg')
