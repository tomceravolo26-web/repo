import json,urllib.request,duckdb
def ls(ds):
    j=json.load(urllib.request.urlopen(f"https://huggingface.co/api/datasets/{ds}?blobs=true",timeout=60)); return [(s['rfilename'],s.get('size') or 0) for s in j['siblings']]
for ds in ["common-canvas/commoncatalog-cc-by","common-canvas/commoncatalog-cc-by-sa","wikimedia/wit_base","Spawning/PD12M"]:
    f=[x for x in ls(ds) if x[0].endswith('.parquet')]
    print(ds,len(f),round(sum(s for _,s in f)/1e12,2),'TB',f[len(f)//2])
    json.dump(f,open(ds.split('/')[1]+'.json','w'))
c=duckdb.connect(); c.execute("install httpfs; load httpfs;")
f=json.load(open('commoncatalog-cc-by.json')); import time
import urllib.parse as u
url="https://huggingface.co/datasets/common-canvas/commoncatalog-cc-by/resolve/main/"+u.quote(f[len(f)//2][0])
t=time.time(); print(c.execute(f"describe select * from read_parquet('{url}')").fetchall())
print(c.execute(f"select count(*) from read_parquet('{url}')").fetchall(),time.time()-t)
