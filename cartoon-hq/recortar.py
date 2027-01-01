"""Recorta as artes geradas em fundo verde liso: tira o verde de fora e dos vãos, limpa a franja e salva em webp com transparência.
Uso: recortar.py pasta_arte pasta_saida [id ...]. Fundos (id começa com f_) só são copiados em alta."""
import sys,glob,os,json,numpy as np,cv2
from PIL import Image
RIG={k.split('_')[0] for k in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/rigs.json'))}   # quem tem marionete
SOMBRA={'emu','marujo','frango','gari','carrinho','garrafas','metra','cerca','canhao','vasa','pao','balanca'}   # objetos sem verde próprio: tira também a sombra verde do chão
src,dst=sys.argv[1:3];ids=sys.argv[3:];os.makedirs(dst,exist_ok=True)
for a in sorted(glob.glob(src+'/*.png')):
    n=os.path.basename(a)[:-4]
    if ids and n not in ids: continue
    if n.endswith('_m'): continue
    if os.path.exists(a[:-4]+'_m.png'): a=a[:-4]+'_m.png'
    im=np.asarray(Image.open(a).convert('RGB')).astype(np.float32)
    if n.startswith('f_'):
        h,w=im.shape[:2];bd=im[:5].mean((0,1));q=int(w*(.046 if bd.min()>150 and bd[0]>bd[2]+12 else .024));im=im[q:h-q,q:w-q]                # tira moldura que o gerador às vezes desenha
        g=cv2.resize(im,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(g,(0,0),1.6);g=(g*1.6-b*.6).clip(0,255);Image.fromarray(g.astype(np.uint8)).save(f'{dst}/{n}.webp',quality=92);print(n,g.shape);continue
    im=cv2.resize(im,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC).clip(0,255);b=cv2.GaussianBlur(im,(0,0),1.4);im=(im*1.5-b*.5).clip(0,255)
    H,W=im.shape[:2];bd=np.concatenate([im[:6].reshape(-1,3),im[:H//3,:6].reshape(-1,3),im[:H//3,-6:].reshape(-1,3)]);bd=bd[(bd[:,1]>120)&(bd[:,1]>bd[:,0]*1.5)];bg=np.median(bd,0)
    r,g,bl=im[...,0],im[...,1],im[...,2]
    d=np.sqrt(((im-bg)**2).sum(-1));verde=(d<75)&(g>r*1.45)&(g>bl*1.45)
    if n.split('_')[0] in SOMBRA and n!='emu': verde|=(g>r*1.5)&(g>bl*1.9)&(g>70)
    k,lab,st,_=cv2.connectedComponentsWithStats(verde.astype(np.uint8),connectivity=4);m=np.zeros((H,W),bool)
    for i in range(1,k):
        x,y,w,h,ar=st[i]
        if (ar>260 and(x==0 or y==0 or x+w==W or y+h==H)) or(ar>25 and np.median(d[lab==i])<(38 if ar>260 else 60)): m|=lab==i
    fora=cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.9);al=1-fora
    perto=cv2.dilate(m.astype(np.uint8),np.ones((9,9),np.uint8))>0;ex=np.maximum(0,g-np.maximum(r,bl)*1.05);im[...,1]=np.where(perto,g-ex,g)
    al=np.clip((al-.15)/.75,0,1);ys,xs=np.where(al>.05);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    if n.split('_')[0] in RIG: y0=x0=0;y1,x1=H,W          # personagem mantém a moldura: as coordenadas do rig não mudam
    if n.split('_')[0] in('vasa','cerca','balanca'): im[...,1]=np.minimum(im[...,1],np.maximum(im[...,0],im[...,2])*1.02)   # vãos finos: nenhum reflexo verde
    if n=='trigo': im[...,1]=np.minimum(im[...,1],im[...,0]*.83);y1-=int((y1-y0)*.05)     # tira o verde do reflexo e o chão reto
    o=np.dstack([im,al*255]).clip(0,255).astype(np.uint8)[y0:y1,x0:x1];Image.fromarray(o).save(f'{dst}/{n}.webp',quality=93);print(n,o.shape,bg.round())
