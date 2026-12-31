import sys,json,time,re
sys.argv=['x','commoncatalog-cc-by','/tmp','0','999999']
src=open('index.py').read().split("cols=['photoid'")[0]; exec(src)
f=json.load(open('wit_base.json'))
import pyarrow as pa
PT=re.compile(r"Ford\s*l[âa]ndia|Belterra|Victor Lustig|Gimli|Friendly Floatees|Curtis Ebbesmeyer|Cardiff City|Vincent Tan|Get[úu]lio Vargas|Tour Eiffel|Torre Eiffel|Eiffel Tower|Red Bull Salzburg|Austria Salzburg|Wimbledon F\.?C|AFC Wimbledon|Milton Keynes Dons|Henry Ford|Microcyclus|South American leaf blight|Hevea|Rubber duck|Coffee production in Brazil|[Cc]afé|Caf[ée]icultura|Boeing 767|Air Canada|Stout Scarab|Alves dos Reis|Santos|Wall Street Crash|Crise de 1929|Crash of 1929|H[ôo]tel de Crillon|Rubber boom|Ciclo da borracha|Sitka|Evergreen",re.I)
def do(a):
    i,(nm,sz)=a; r=R(resolve("https://huggingface.co/datasets/wikimedia/wit_base/resolve/main/"+nm),sz); r.want=300000; p=pq.ParquetFile(r); out=[]
    r.want=65536
    for g in range(p.metadata.num_row_groups):
        t=p.read_row_group(g,columns=['image_url','original_width','original_height','wit_features.page_title.list.item','caption_attribution_description']).to_pylist()
        for k,x in enumerate(t):
            ti=x['wit_features']; ti=ti['page_title'] if isinstance(ti,dict) else [z.get('page_title') for z in ti or []]
            s=' ; '.join(z for z in (ti or []) if z)
            if PT.search(s) or re.search(r'fordl|lustig|floatee|gimli',x['image_url'],re.I): out.append([nm,g,k,x['image_url'],x['original_width'],x['original_height'],s[:200],(x['caption_attribution_description'] or '')[:300]])
    return out
n=0
with ThreadPoolExecutor(8) as ex, open('wit_hits.jsonl','a') as o:
    def s(a):
        for z in range(3):
            try: return do(a)
            except Exception as e: err=repr(e)
        print(a[0],err[:200],flush=True); return []
    for h in ex.map(s,list(enumerate(f))):
        n+=1
        for x in h: o.write(json.dumps(x,ensure_ascii=False)+'\n')
        o.flush()
        if n%20==0: print(n,flush=True)
print('FIM')
