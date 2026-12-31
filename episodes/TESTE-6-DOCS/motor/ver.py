import sys,cv2,numpy as np
# folha de conferência grande: ver.py saida cols larg ids...
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); import os
T=[]
for i in sys.argv[4:]:
    for p in (f'img/{i}.jpg',f'sr/{i}.png',f'wit/{i}.png'):
        if os.path.exists(p): im=cv2.imread(p); break
    else: print('falta',i); continue
    h=int(w*.75); f=min(w/im.shape[1],h/im.shape[0]); im=cv2.resize(im,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); t=np.zeros((h+22,w,3),np.uint8); t[22:22+im.shape[0],:im.shape[1]]=im; cv2.putText(t,i[:26],(4,16),0,.5,(255,255,255),1); T.append(t)
while len(T)%c: T.append(np.zeros_like(T[0]))
cv2.imwrite(o,np.vstack([np.hstack(T[k:k+c]) for k in range(0,len(T),c)]))
