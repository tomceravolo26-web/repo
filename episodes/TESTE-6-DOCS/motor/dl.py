import sys,os,json,requests,time
from concurrent.futures import ThreadPoolExecutor
ds,pre,out=sys.argv[1:4]; th=int(sys.argv[4])
s=requests.get(f'https://huggingface.co/api/datasets/{ds}?blobs=true',timeout=60).json()['siblings']
L=[x for x in s if x['rfilename'].startswith(pre)]
def g(x):
    o=out+'/'+x['rfilename'].split('/')[-1]
    if os.path.exists(o) and os.path.getsize(o)==x['size']: return
    for a in range(6):
        try:
            with requests.get(f"https://huggingface.co/datasets/{ds}/resolve/main/{x['rfilename']}",stream=True,timeout=60) as r:
                if r.status_code!=200: raise IOError(r.status_code)
                with open(o,'wb') as f:
                    for c in r.iter_content(1<<20): f.write(c)
            if os.path.getsize(o)==x['size']: return
        except Exception as e: time.sleep(5*(a+1))
    print('FALHOU',o,flush=True)
t=time.time()
with ThreadPoolExecutor(th) as ex:
    for i,_ in enumerate(ex.map(g,L)):
        if i%200==0 or th<8: print(i,len(L),round(time.time()-t),flush=True)
print('FIM',flush=True)
