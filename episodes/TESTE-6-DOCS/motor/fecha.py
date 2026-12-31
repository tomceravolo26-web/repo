import json,subprocess,os,sys
N={'saf':'1 - Ele trocou a cor do time','ford':'2 - A cidade que Ford nunca visitou','cafe':'3 - Cafe como lenha de trem','torre':'4 - Venderam a Torre Eiffel','patos':'5 - Patinhos perdidos no mar','aviao':'6 - O aviao sem combustivel'}
O='/mnt/user-data/outputs/6 videos teste'; os.makedirs(O,exist_ok=True)
def ts(t): h,m=divmod(int(t),3600); m,s=divmod(m,60); return f'{h:02d}:{m:02d}:{s:02d},{int(round((t-int(t))*1000))%1000:03d}'
for e in sys.argv[1:]:
    J=json.load(open(f'ep/{e}/words.json')); o=f'{O}/{N[e]}.mp4'
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'out/{e}_0.mp4','-i',f'ep/{e}/final.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','20','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',o],check=True)
    open(f'{O}/{N[e]}.srt','w').write('\n'.join(f"{i+1}\n{ts(max(0,c['s']-.05))} --> {ts(c['e'])}\n{' '.join(w['w'] for w in c['w'])}\n" for i,c in enumerate(J['caps'])))
    print(o,os.path.getsize(o)//10**6,'MB')
