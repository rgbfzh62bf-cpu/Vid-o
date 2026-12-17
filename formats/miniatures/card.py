import cv2,numpy as np,json,sys
j=json.load(open('s2/card.json'))
CW,X,Y,R=820,86,560,40
for k in (sys.argv[1:] or sorted(j)):
    ct,cb=j[k]; f=cv2.imread(f's2/full{k}.png')[ct:cb]
    x0,x1,_,_=json.load(open('s2/info.json'))[k]['face']; cx=(x0+x1)/2
    if abs(cx-444)>80:
        cw=760; xa=int(min(max(0,cx-cw/2),888-cw)); f=f[:,xa:xa+cw]
    s=CW/f.shape[1]; img=cv2.resize(f,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); h,w=img.shape[:2]
    a=np.zeros((h,w),np.float32)
    m=np.zeros((h,w),np.uint8); cv2.rectangle(m,(R,0),(w-R,h),255,-1); cv2.rectangle(m,(0,R),(w,h),255,-1)
    cv2.circle(m,(R,R),R,255,-1); cv2.circle(m,(w-R,R),R,255,-1)
    a=cv2.GaussianBlur(m,(0,0),0.8).astype(np.float32)/255
    yy=np.arange(h); fy=np.clip((h-yy)/300,0,1)**1.4; a*=fy[:,None]
    can=np.zeros((1832,992,4),np.uint8); hh=min(h,1832-Y)
    can[Y:Y+hh,X:X+w,:3]=img[:hh]; can[Y:Y+hh,X:X+w,3]=(a[:hh]*255).astype(np.uint8)
    cv2.imwrite(f'/home/user/Vid-o/formats/miniatures/photos/videos/detoure-{k}.png',can); print(k,h)
