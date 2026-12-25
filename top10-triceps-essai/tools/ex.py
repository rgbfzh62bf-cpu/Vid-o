# Photos free-exercise-db (domaine public) -> assets/ex/eN_a.jpg (départ) / eN_b.jpg (arrivée), 4:3
import sys
from PIL import Image,ImageEnhance
SRC=sys.argv[1]
C={10:('Bench_Dips',(0,15,720,555),0),9:('Tricep_Dumbbell_Kickback',(130,0,690,420),1),8:('Push-Ups_-_Close_Triceps_Position',(100,100,700,550),0),
7:('Close-Grip_Barbell_Bench_Press',(110,0,830,540),0),6:('Triceps_Pushdown_-_Rope_Attachment',(300,60,700,360),0),5:('Triceps_Pushdown',(310,60,710,360),0),
4:('Cable_One_Arm_Tricep_Extension',(230,60,630,360),1),3:('EZ-Bar_Skullcrusher',(83,0,750,500),0),2:('Triceps_Pushdown_-_V-Bar_Attachment',(300,40,700,340),0),
1:('Triceps_Overhead_Extension_with_Rope',(400,0,850,338),0)}
sh=Image.new('RGB',(5*340,4*255))
for n,(name,box,swap) in C.items():
    for k in (0,1):
        im=Image.open(f'{SRC}/{name}_{k^swap}.jpg').convert('RGB').crop(box).resize((960,720),Image.LANCZOS)
        im=ImageEnhance.Brightness(im).enhance(1.25 if n in(6,5,4,2) else 1.12)
        im.save(f'assets/ex/e{n}_{"ab"[k]}.jpg',quality=88)
        sh.paste(im.resize((340,255)),(((10-n)%5)*340,((10-n)//5)*510+k*255))
sh.save('raw/ex.jpg')
