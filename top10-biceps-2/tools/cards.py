# Cartes 16:9 début|fin à partir des photos free-exercise-db (raw/ex_src/<rang>_0|1.jpg) -> assets/ex/<rang>.jpg
from PIL import Image, ImageOps
B='/home/user/Vid-o/top10-biceps-2/'
CW={'05':0.42,'10':0.5,'04':0.5,'06':0.5,'03':0.5}  # part de largeur gardée (centre)
for k in ['10','09','08','07','06','05','04','03','02','01']:
    c=Image.new('RGB',(960,540),'white')
    for j in (0,1):
        im=Image.open(B+f'raw/ex_src/{k}_{j}.jpg').convert('RGB'); w,h=im.size; f=CW.get(k,0.62)
        im=im.crop((int(w*(1-f)/2),0,int(w*(1+f)/2),h))
        im=ImageOps.fit(im,(476,536),Image.LANCZOS,centering=(0.5,0.45))
        c.paste(im,(2+j*482,2))
    c.save(B+f'assets/ex/{k}.jpg',quality=92)
s=Image.new('RGB',(960*2,540*5),'white')
for i,k in enumerate(['10','09','08','07','06','05','04','03','02','01']): s.paste(Image.open(B+f'assets/ex/{k}.jpg'),((i%2)*960,(i//2)*540))
s.resize((960,1350)).save(B+'raw/ex_src/cards.jpg'); print('ok')
