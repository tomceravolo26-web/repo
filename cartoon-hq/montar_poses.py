"""Garante o MESMO rosto em todas as poses: cola a cabeça da ilustração-base do personagem sobre o corpo de cada pose gerada.
Também completa peças que o gerador não faz bem (base do carimbo). Uso: montar_poses.py pasta_arte"""
import sys,os,numpy as np,cv2
from PIL import Image,ImageDraw
A=sys.argv[1]
def recorte(n):
    im=np.asarray(Image.open(f'{A}/{n}.png').convert('RGB')).astype(np.float32);bg=np.median(im[:5].reshape(-1,3),0);return im,bg
def cabeca(pose,base,poly,olhos_b,olhos_p,esc,apaga,dy=0):
    b,bgb=recorte(base);p,bgp=recorte(pose);H,W=p.shape[:2];m=np.zeros(b.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(poly,np.int32)],255)
    verde=(np.abs(b-bgb).sum(-1)<130)|((b[...,1]>b[...,0]*1.6)&(b[...,1]>b[...,2]*1.6)&(b[...,1]>120));m[verde]=0;m=cv2.erode(m,np.ones((3,3),np.uint8))
    c0=np.mean(olhos_b,0);c1=np.mean(olhos_p,0);M=np.float32([[esc,0,c1[0]-esc*c0[0]],[0,esc,c1[1]-esc*c0[1]+dy]])
    q=p.copy();e=np.zeros((H,W),np.uint8);cv2.fillPoly(e,[np.array(apaga,np.int32)],255);q[e>0]=bgp
    B=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_AREA);a=cv2.warpAffine(m.astype(np.float32)/255,M,(W,H),flags=cv2.INTER_AREA)[...,None];q=q*(1-a)+B*a;Image.fromarray(q.clip(0,255).astype(np.uint8)).save(f'{A}/{pose}_m.png');print(pose,'ok')
REIS=[(250,30),(590,30),(590,345),(520,352),(490,404),(464,447),(425,451),(384,447),(345,407),(316,352),(250,345)];OB=[(359,279),(468,278)]
if os.path.exists(f'{A}/reis_grades.png'): cabeca('reis_grades','reis',REIS,OB,[(290.8,234.8),(376.4,231)],.80,[(200,0),(480,0),(480,330),(410,338),(300,338),(200,330)])
if os.path.exists(f'{A}/reis_algema.png'): cabeca('reis_algema','reis',REIS,OB,[(297,236),(381,236)],.82,[(180,0),(490,0),(490,325),(415,345),(300,345),(180,325)])
if os.path.exists(f'{A}/reis_choque.png'):           # bigode fino igual ao da base
    p,_=recorte('reis_choque');b,_=recorte('reis');m=np.zeros(p.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([(297,322),(300,292),(322,275),(334,277),(343,285),(352,284),(362,276),(372,276),(392,290),(400,316),(394,318),(386,304),(372,295),(345,296),(318,297),(307,310),(303,322)],np.int32)],255)
    f=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1.2)[...,None];p=p*(1-f)+np.array([250,190,139])*f;w=b[352:380,378:462].copy();pr=(w.sum(-1)<190).astype(np.float32);pr[:, :3]=0;pr=cv2.GaussianBlur(pr,(0,0),.6)[...,None];h_,w_=w.shape[:2];x,y=346-w_//2,283;p[y:y+h_,x:x+w_]=p[y:y+h_,x:x+w_]*(1-pr)+np.array([20,14,22])*pr
    Image.fromarray(p.clip(0,255).astype(np.uint8)).save(f'{A}/reis_choque_m.png')
for n in('graf','graf_choque'):                       # mancha de tinta tem de parecer tinta (azul-escura), não ferida
    if os.path.exists(f'{A}/{n}.png'):
        p=np.asarray(Image.open(f'{A}/{n}.png').convert('RGB')).astype(int);r,g,b=p[...,0],p[...,1],p[...,2];pele=((r>215)&(g>120)&(b>90)&(g<215)).astype(np.uint8);k,lab,st,_=cv2.connectedComponentsWithStats(pele,connectivity=4);z=np.zeros_like(pele)
        for i in range(1,k):
            if st[i,4]>2500:
                q,_=cv2.findContours((lab==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);f=np.zeros_like(pele);cv2.drawContours(f,q,-1,1,-1);z|=f
        v=(z>0)&(r>g*1.7)&(r>45)&(r<205)&(np.arange(p.shape[0])[:,None]>p.shape[0]*.45);p[v]=(p[v]*.15+np.array([34,38,84])*.85).astype(int);Image.fromarray(p.astype(np.uint8)).save(f'{A}/{n}_m.png')
if os.path.exists(f'{A}/mao_carimbo.png'):           # base de borracha do carimbo
    im=Image.open(f'{A}/mao_carimbo.png').convert('RGB');W,H=im.size;d=ImageDraw.Draw(im);x,y=int(W*.508),int(H*.875)
    d.rounded_rectangle((x-150,y-36,x+150,y+26),16,fill=(23,16,26));d.rounded_rectangle((x-142,y-28,x+142,y+18),12,fill=(150,78,38));d.rectangle((x-130,y-22,x+120,y-12),fill=(205,125,62));d.rounded_rectangle((x-158,y+16,x+158,y+58),10,fill=(23,16,26));d.rectangle((x-150,y+24,x+150,y+50),fill=(60,79,154))
    im.save(f'{A}/mao_carimbo_m.png')

if os.path.exists(f'{A}/alm_choque.png'):           # o casaco veio mais claro: volta para o azul-marinho da base
    p,_=recorte('alm_choque');r,g,b=p[...,0],p[...,1],p[...,2];m=((b>r*1.8)&(b>g*1.25)).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),.8)[...,None];Image.fromarray((p*(1-m)+p*np.array([1.3,.60,.50])*m).clip(0,255).astype(np.uint8)).save(f'{A}/alm_choque_m.png')
