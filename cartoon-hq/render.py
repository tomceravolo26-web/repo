"""Renderiza um episódio cartoon. Uso: render.py <ep> final|previa [ini fim]  |  render.py <ep> q t1 t2 ... (quadros soltos numa folha)
Dois processos em paralelo, cada um com metade dos quadros; depois junta com o áudio."""
import sys,os,subprocess,importlib,time
AQ=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQ);import skia
from motor import W,H
def arr(s): return s.makeImageSnapshot().tobytes()
def parte(ep,a,b,fps,esc,arq):
    E=importlib.import_module('ep_'+ep);w,h=int(W*esc)//2*2,int(H*esc)//2*2;s=skia.Surface(w,h);c=s.getCanvas()
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{w}x{h}','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','16' if esc==1 else '24','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',arq],stdin=subprocess.PIPE);t0=time.time()
    for k in range(a,b):
        c.save();c.scale(esc,esc);E.quadro(c,k/fps);c.restore();p.stdin.write(arr(s))
        if (k-a)%150==0: print(arq[-8:],k-a,'/',b-a,round(time.time()-t0),'s',flush=True)
    p.stdin.close();p.wait()
if __name__=='__main__':
    ep,modo=sys.argv[1:3]
    if modo=='parte': parte(ep,int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),sys.argv[7]);raise SystemExit
    E=importlib.import_module('ep_'+ep);out=f'{AQ}/out';os.makedirs(out,exist_ok=True)
    if modo=='q':
        ts=[float(x) for x in sys.argv[3:]];n=len(ts);col=min(6,n);lin=-(-n//col);z=.34 if n>3 else .6;S=skia.Surface(int(W*z*col),int(H*z*lin));C=S.getCanvas()
        for i,t in enumerate(ts): C.save();C.translate((i%col)*W*z,(i//col)*H*z);C.clipRect(skia.Rect.MakeWH(W*z,H*z));C.scale(z,z);E.quadro(C,t);f=skia.Font(None,44);C.drawRect(skia.Rect.MakeWH(150,56),skia.Paint(Color=0xff000000));C.drawString(f'{t:.2f}',8,44,f,skia.Paint(Color=0xffffff00));C.restore()
        S.makeImageSnapshot().save(f'{out}/q.jpg',skia.kJPEG);print('ok');raise SystemExit
    fps,esc=(30,1.) if modo=='final' else (15,.4);a=float(sys.argv[3]) if len(sys.argv)>3 else 0;b=float(sys.argv[4]) if len(sys.argv)>4 else E.DUR;A,B=int(a*fps),int(round(b*fps));m=(A+B)//2;ps=[]
    for i,(x,y) in enumerate(((A,m),(m,B))): ps.append(subprocess.Popen([sys.executable,__file__,ep,'parte',str(x),str(y),str(fps),str(esc),f'{out}/{ep}_p{i}.mp4']))
    if any(p.wait() for p in ps): raise SystemExit('falhou')
    open(f'{out}/{ep}.txt','w').write(''.join(f"file '{out}/{ep}_p{i}.mp4'\n" for i in(0,1)));fi=f'{out}/{ep}_{modo}.mp4'
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{out}/{ep}.txt','-ss',str(a),'-t',str(b-a),'-i',f'{AQ}/ep/{ep}/final.wav','-map','0:v','-map','1:a',*(['-c:v','libx264','-preset','veryfast','-b:v','11M','-maxrate','16M','-bufsize','22M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709'] if modo=='final' else ['-c:v','copy']),'-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',fi],check=True);print('PRONTO',fi)
