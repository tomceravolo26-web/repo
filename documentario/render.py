"""python render.py ep [quadros t1 t2 ...] | render"""
import sys,importlib,subprocess,os,time,json,cv2,numpy as np
import kit
ep=sys.argv[1]; m=importlib.import_module('cenas_'+ep); cs=m.cenas(); leg=kit.Legenda(m.T.J['caps']); dur=m.T.dur
for a,b in zip(cs,cs[1:]): assert a.ini<b.ini,(a.ini,b.ini)
if sys.argv[2]=='q':
    ts=[float(x) for x in sys.argv[3:]] or [ (s.ini+min((cs[i+1].ini if i+1<len(cs) else dur)-s.ini,2.6)*.72) for i,s in enumerate(cs)]
    T=[]; t0=time.time()
    for t in ts:
        a=kit.quad_final(cs,leg,dur,int(t*30)); a=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2BGR); a=cv2.resize(a,(324,576),interpolation=cv2.INTER_AREA); cv2.putText(a,f'{t:.1f}',(6,20),0,.55,(0,255,255),2); T.append(a)
    print('s/quadro',(time.time()-t0)/len(ts),'cenas',len(cs))
    while len(T)%6: T.append(np.zeros_like(T[0]))
    cv2.imwrite(f'sheets/q_{ep}.jpg',np.vstack([np.hstack(T[k:k+6]) for k in range(0,len(T),6)]),[1,88])
else:
    k0,k1=int(sys.argv[3]),int(sys.argv[4]); N=int(round(dur*30)); a=N*k0//k1; b=N*(k0+1)//k1; o=f'out/{ep}_{k0}.mp4'; os.makedirs('out',exist_ok=True)
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-threads','1',o+'.t.mp4'],stdin=subprocess.PIPE)
    t0=time.time()
    for k in range(a,b): p.stdin.write(kit.quad_final(cs,leg,dur,k).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(o+'.t.mp4',o); json.dump(sorted(set(kit.USADAS)),open(f'ep/{ep}/usadas.json','w')); print(ep,k0,b-a,'quadros',round(time.time()-t0),'s')
