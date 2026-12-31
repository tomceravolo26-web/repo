import cv2,numpy as np,os,sys
T=[]
for i in sys.argv[1:]:
    if not os.path.exists(f'cut/{i}.png'): continue
    p=[p for p in (f'img/{i}.jpg',f'sr/{i}.png',f'wit/{i}.png') if os.path.exists(p)][0]; im=cv2.imread(p); m=cv2.resize(cv2.imread(f'cut/{i}.png',0),(im.shape[1],im.shape[0]))/255.; im=(im*m[...,None]+np.array([60,200,60])*(1-m[...,None])).astype(np.uint8); f=min(380/im.shape[1],380/im.shape[0]); im=cv2.resize(im,None,fx=f,fy=f); t=np.zeros((380,380,3),np.uint8); t[:im.shape[0],:im.shape[1]]=im; T.append(t)
while len(T)%5: T.append(T[0]*0)
cv2.imwrite('sheets/cut.jpg',np.vstack([np.hstack(T[k:k+5]) for k in range(0,len(T),5)]))
