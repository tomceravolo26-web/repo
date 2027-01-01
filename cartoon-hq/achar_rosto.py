"""Acha os olhos numa arte de personagem e salva o rosto com grade de coordenadas, para anotar boca e pescoço no rigs.json. Uso: achar_rosto.py arte.png saida.png"""
import sys,numpy as np,cv2
from PIL import Image,ImageDraw
im=Image.open(sys.argv[1]).convert('RGB');a=np.asarray(im);H,W=a.shape[:2];m=((a.min(-1)>222)).astype(np.uint8);m[int(H*.40):]=0;k,lab,st,ce=cv2.connectedComponentsWithStats(m);B=[]
for i in range(1,k):
    x,y,w,h,ar=st[i]
    if 250<ar<6000 and .5<w/h<2.4: q,_=cv2.findContours((lab==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);hu=cv2.convexHull(max(q,key=cv2.contourArea));X,Y,w,h=cv2.boundingRect(hu);B.append((ar,X+w/2,Y+h/2,w/2,h/2))
best=None
for i in B:
    for j in B:
        if j[1]>i[1]+35 and abs(j[2]-i[2])<22 and .45<i[0]/j[0]<2.2 and j[1]-i[1]<230:
            s=i[0]+j[0]-abs((i[1]+j[1])/2-W/2)*12
            if best is None or s>best[0]: best=(s,i,j)
if best:
    for o in best[1:]: print('{"c":[%.0f,%.0f],"r":[%.0f,%.0f],"p":8}'%o[1:])
    cx=int((best[1][1]+best[2][1])/2);cy=int((best[1][2]+best[2][2])/2)
else: print('olhos não achados');cx,cy=W//2,H//3
x0,y0,x1,y1=max(0,cx-130),max(0,cy-60),min(W,cx+130),min(H,cy+220);z=3;c=im.crop((x0,y0,x1,y1)).resize(((x1-x0)*z,(y1-y0)*z),3);d=ImageDraw.Draw(c)
for x in range((x0//20+1)*20,x1,20): d.line([((x-x0)*z,0),((x-x0)*z,c.height)],fill=(255,0,255) if x%100==0 else (90,90,255),width=1);d.text(((x-x0)*z+2,2),str(x),fill=(255,0,0))
for y in range((y0//20+1)*20,y1,20): d.line([(0,(y-y0)*z),(c.width,(y-y0)*z)],fill=(255,0,255) if y%100==0 else (90,90,255),width=1);d.text((2,(y-y0)*z+1),str(y),fill=(255,0,0))
c.save(sys.argv[2]);px=a[cy+int(best[1][4]) + 18 if best else cy, cx-60 if best else cx];print('pele','#%02x%02x%02x'%tuple(px))
