import json,urllib.request,urllib.parse,os
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
import io
R='/home/user/Vid-o/complements/raw/px/';os.makedirs(R,exist_ok=True)
Q={'magnesium':'supplement capsules bottle white background','magnesium2':'magnesium supplement pills','collagene':'collagen powder','whey':'protein powder scoop','whey2':'whey protein shaker','cafeine':'coffee cup white background','creatine':'creatine powder','creatine2':'white powder scoop supplement'}
def g(u,h={}): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Authorization':'proxy',**h}),timeout=25).read()
def f(k):
    r=json.loads(g('https://api.pexels.com/v1/search?per_page=8&query='+urllib.parse.quote(Q[k])))['photos'];o=[]
    for p in r:
        try:o.append((p['id'],p['alt'],Image.open(io.BytesIO(g(p['src']['medium']))).convert('RGB')))
        except Exception as e:pass
    return k,o
S=Image.new('RGB',(240*8,230*len(Q)),'white')
with T(4) as e:
    for y,(k,o) in enumerate(e.map(f,Q)):
        for x,(i,a,im) in enumerate(o):
            im.thumbnail((235,205));S.paste(im,(240*x,230*y+22));ImageDraw.Draw(S).text((240*x,230*y+4),f'{k} {i}',fill='red')
S.save(R+'sheet.jpg')
