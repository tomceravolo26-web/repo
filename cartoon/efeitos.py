"""Efeitos de HQ: fumaça, estouro, papéis voando, linhas de velocidade, poeira, cone de luz. Tudo determinístico (mesmo quadro, mesmo desenho)."""
from motor import *
FUM='#f4e6c4'
def nuvem(c,x,y,r,h=FUM,a=1.,esp=None):
    """Um gomo de fumaça com contorno e uma dobra desenhada."""
    if r<2: return
    c.drawCircle(x,y,r,P(h,a));c.drawCircle(x,y,r,P(TINTA,a,esp or max(3,r*.085)));c.drawArc(skia.Rect.MakeXYWH(x-r*.62,y-r*.62,r*1.24,r*1.24),200,80,False,P(TINTA,a*.55,max(2,r*.05)))
def _tufo(c,b,h,esp=6):
    for x,y,r in b: c.drawCircle(x,y,r+esp,P(TINTA))
    for x,y,r in b: c.drawCircle(x,y,r,P(h))
    for x,y,r in b:
        if r>16: c.drawArc(skia.Rect.MakeXYWH(x-r*.66,y-r*.66,r*1.32,r*1.32),205,75,False,P(TINTA,.6,max(2,r*.055)))
def baque(c,t,t0,x,y,w=260,n=9,s=1,h=FUM,d=.55):
    """Poeira que sai dos lados quando algo pesado cai."""
    u=pr(t,t0,d)
    if u<=0 or u>=1: return
    r=sorte(s,7);b=[];q=sai(u)
    for k in range(n):
        v=k/(n-1)*2-1;cx=x+v*w*(.5+.6*q);cy=y-(6+40*r.random())*q;z=(40+34*r.random())*min(1,u*7)*(1-entra(u))*(w/300)**.3
        if z>5: b+=[(cx,cy,z),(cx-z*.8,cy+z*.25,z*.62),(cx+z*.8,cy+z*.2,z*.66),(cx+z*.1,cy-z*.6,z*.6)]
    _tufo(c,b,h,5)
def fumaca_sobe(c,t,x,y,s=1,taxa=.45,vida=2.4,esc=1.,vx=30,h='#cfc4cf'):
    k0=int((t-vida)/taxa)
    for k in range(k0,int(t/taxa)+1):
        u=(t-k*taxa)/vida
        if 0<u<1: r=sorte(k,s);b=[(x+vx*u*2+math.sin(u*5+k)*18*esc+(q-1)*22*esc,y-u*300*esc-r.random()*16,(14+34*u)*esc*(1-u)**.35) for q in range(3)];_tufo(c,b,h,4)
def estouro(c,t,t0,x,y,r=330,d=.42,pontas=15,hs=(VERM,'#f0c24d',FUM),s=2):
    u=pr(t,t0,d)
    if u<=0 or u>=1: return
    k=sai(cl(u*3.2))*(1-entra(cl((u-.55)/.45)));z=sorte(s)
    al=z.random(pontas*2)
    for e,h in zip((1,.74,.46),hs):
        p=[((math.cos(i*math.pi/pontas+.2)*r*e*k*(1.05+.3*al[i] if i%2==0 else .55)),(math.sin(i*math.pi/pontas+.2)*r*e*k*(1.05+.3*al[i] if i%2==0 else .55))) for i in range(pontas*2)];c.save();c.translate(x,y);q=poli(p);c.drawPath(q,P(h));c.drawPath(q,P(TINTA,1,8*e+2));c.restore()
def confete(c,t,t0,x,y,n=46,forca=1150,cores=(VERM,'#f0c24d',PAPEL,'#5fc58d',AZUL),tam=(14,46),s=5,g=1500,d=2.6,ang=(-165,-15)):
    """Pedaços de papel com contorno, girando em 3D e caindo."""
    u=t-t0
    if u<=0 or u>d: return
    r=sorte(s,n)
    for k in range(n):
        a=math.radians(mix(*ang,r.random()));v=forca*(.35+.9*r.random());dr=1.5+r.random();px=x+math.cos(a)*v*(1-math.exp(-dr*u))/dr*1.5;py=y+math.sin(a)*v*(1-math.exp(-dr*u))/dr*1.5+g*.30*u*u;w=mix(*tam,r.random()**2);h=w*(.6+.6*r.random());giro=r.random()*360+u*(r.random()-.5)*900;vi=math.cos(u*(5+7*r.random())+k);q=poli([(-w/2,-h/2*(.8+.4*r.random())),(w/2*(.8+.3*r.random()),-h/2),(w/2,h/2*(.8+.4*r.random())),(-w/2*(.7+.4*r.random()),h/2)]);ch=cores[int(r.random()*len(cores))]
        if py>H+80: continue
        c.save();c.translate(px,py);c.rotate(giro);c.scale(1,vi if abs(vi)>.12 else .12);c.drawPath(q,P(ch));c.drawPath(q,P(TINTA,1,max(3,w*.09)));c.restore()
def velocidade(c,t,a=1.,ang=0,n=34,h='#e9dcea',s=3,v=5200):
    """Linhas de velocidade horizontais (gire com ang)."""
    c.save();c.translate(W/2,H/2);c.rotate(ang);r=sorte(s)
    for k in range(n): y=(r.random()-.5)*2300;L=180+r.random()*620;x=((r.random()*3200-t*v*(.6+.7*r.random()))%3200)-1600;linha_tinta(c,[(x+q*L/7,y) for q in range(8)],3+r.random()*9,h,a*(.35+.5*r.random()))
    c.restore()
def raios(c,t,x,y,a=1.,n=26,r0=420,r1=1500,h=TINTA,s=4,esp=16):
    """Linhas de foco apontando para o centro; redesenhadas a 12 quadros por segundo."""
    r=sorte(s,int(t*12))
    for k in range(n):
        g=(k+r.random()*.7)/n*2*math.pi;q=r0*(1+.25*r.random());w=esp*(.4+r.random())/r1;c.drawPath(poli([(x+math.cos(g)*q,y+math.sin(g)*q),(x+math.cos(g-w)*r1,y+math.sin(g-w)*r1),(x+math.cos(g+w)*r1,y+math.sin(g+w)*r1)]),P(h,a))
def poeira(c,t,n=26,s=1,h='#f5dca0',a=.5,area=(0,200,W,1200)):
    r=sorte(s)
    for k in range(n): x=area[0]+(r.random()*area[2]+math.sin(t*.5+k)*40+t*9)%area[2];y=area[1]+(r.random()*area[3]-t*(8+14*r.random()))%area[3];c.drawCircle(x,y,1.6+2.6*r.random(),P(h,a*(.5+.5*math.sin(t*1.3+k*2.1))))
def cone(c,t,x,y,ang=118,ab=30,L=1700,h='#ffdf8e',a=.16,pisca=True):
    """Luz da lâmpada: oscila de leve e às vezes falha."""
    f=a*(1+.10*math.sin(t*9)+.07*math.sin(t*23))
    if pisca and sorte(int(t*14),9).random()<.035: f*=.35
    p=[(x,y)]+[(x+math.cos(math.radians(ang+d+ruido(t*.6)*1.4))*L,y+math.sin(math.radians(ang+d+ruido(t*.6)*1.4))*L) for d in(-ab/2,ab/2)];c.drawPath(poli(p),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kScreen,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),L,[cor(h,f*2.2),cor(h,f),cor(h,0)],[0,.45,1])))
def holofote(c,x,y,r,a=.72):
    """Escurece tudo menos o centro da atenção."""
    c.saveLayer(None,None);c.drawRect(skia.Rect.MakeLTRB(-600,-600,W+600,H+600),P('#0d0612',a));c.drawOval(skia.Rect.MakeXYWH(x-r,y-r*.95,r*2,r*1.9),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kDstOut,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10)));c.restore()
@functools.lru_cache(None)
def _grao():
    r=np.random.default_rng(1);g=cv2_blur(r.normal(0,1,(H//2,W//2)));a=np.zeros((H//2,W//2,4),np.uint8);v=(g*16);a[...,3]=np.clip(np.abs(v)*.6,0,16);a[...,:3]=np.where(v[...,None]>0,255,0);a[...,:3]=(a[...,:3]*(a[...,3:]/255.)).astype(np.uint8);return skia.Image.fromarray(a.copy(),skia.kN32_ColorType)
def cv2_blur(x):
    import cv2;return cv2.GaussianBlur(x,(0,0),.8)*1.8
def acabamento(c,t):
    """Vinheta e grão de papel de gibi."""
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(W/2,H*.45),1250,[cor('#0d0514',0),cor('#0d0514',0),cor('#0d0514',.42)],[0,.58,1])))
    k=int(t*12)%4;c.save();c.scale(2*(-1 if k&1 else 1),2*(-1 if k&2 else 1));c.drawImage(_grao(),-W/2 if k&1 else 0,-H/2 if k&2 else 0);c.restore()
# ---------- transições (cobrem a tela inteira em u=.5, onde a cena troca)
def tr_fumaca(c,u,s=1):
    r=sorte(s,11);k=volta(cl(u/.46),1.1) if u<.5 else 1-entra(cl((u-.52)/.48));b=[]
    for i in range(9):
        for j in range(6): b.append((j*216+(i%2)*108-20+r.random()*40,i*236+r.random()*50+(1-k)*(500 if u<.5 else -300),k*(190+60*r.random())))
    for x,y,q in sorted(b,key=lambda q:q[1]):
        if q<4: continue
        for dx,dy,f in((-.62,.18,.62),(.60,.16,.66),(0,-.25,.80)): c.drawCircle(x+dx*q,y+dy*q,q*f+9,P(TINTA))
        for dx,dy,f in((-.62,.18,.62),(.60,.16,.66),(0,-.25,.80),(0,.35,.7)): c.drawCircle(x+dx*q,y+dy*q,q*f,P(FUM))
        c.drawArc(skia.Rect.MakeXYWH(x-q*.5,y-q*.8,q,q),200,90,False,P(TINTA,.55,6))
def tr_papeis(c,u,s=1,cores=(PAPEL,'#e6ddc6',VERM,PAPEL,'#d9d2c2')):
    r=sorte(s,12)
    for k in range(12):
        a=k/12*.30;v=cl((u-a)/.70);x=(k%3)*400+120+(r.random()-.5)*160;y=mix(H+900,-1100,v)+(k//3-1.5)*330;g=(r.random()-.5)*70+(v-.5)*80;c.save();c.translate(x,y);c.rotate(g);q=serr(820,980,k);c.save();c.translate(16,20);c.drawPath(q,P('#120818',.45));c.restore();c.drawPath(q,P(cores[k%len(cores)]))
        for l in range(9): c.drawLine(-330,-380+l*92,300-90*(l%3),-380+l*92,P('#6d6570',.4,5))
        c.drawPath(q,P(TINTA,1,11));c.restore()
def serr(w,h,s):
    from numeros import serrilha
    return serrilha(w,h,11,40,s)
def tr_estouro(c,u,s=3):
    k=entra(cl(u/.48)) if u<.5 else 1;a=1 if u<.5 else 0
    for e,h in zip((1,.78,.55),(VERM,'#f0c24d',FUM)):
        z=sorte(s);p=[];R=2300*k*e if u<.5 else 2300
        for i in range(36): rr=R*(1+.25*z.random() if i%2==0 else .68);p.append((math.cos(i*math.pi/18)*rr,math.sin(i*math.pi/18)*rr))
        q=poli(p);c.save();c.translate(W/2,H*.42)
        if u>=.5: f=skia.Path();rr=2400*sai(cl((u-.5)/.5));f.addPath(poli([(math.cos(i*math.pi/18)*rr*(1.2 if i%2==0 else .75),math.sin(i*math.pi/18)*rr*(1.2 if i%2==0 else .75)) for i in range(36)]));c.clipPath(f,skia.ClipOp.kDifference,True);c.drawPath(f,P(TINTA,1,26))
        c.drawPath(q,P(h));c.drawPath(q,P(TINTA,1,16));c.restore()
TR={'fumaca':tr_fumaca,'papeis':tr_papeis,'estouro':tr_estouro}
