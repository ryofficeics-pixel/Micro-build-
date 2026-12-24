# fetch Poly Haven assets: ph.py model|texture|hdri id res
import json,sys,os,urllib.request,concurrent.futures as cf
B=__import__('os').environ['MB_V2_WORK']+'/dl/ph'
def get(u,p):
    if os.path.exists(p): return
    os.makedirs(os.path.dirname(p),exist_ok=True)
    r=urllib.request.Request(u,headers={'User-Agent':'curl/8'}); d=urllib.request.urlopen(r,timeout=60).read(); open(p,'wb').write(d)
jobs=[]
for a in sys.argv[1:]:
    k,i,res=a.split(':')
    f=json.load(urllib.request.urlopen(urllib.request.Request('https://api.polyhaven.com/files/'+i,headers={'User-Agent':'curl/8'})))
    if k=='m':
        b=f['blend'][res]['blend']; jobs.append((b['url'],f'{B}/{i}/{i}.blend'))
        for r,x in b.get('include',{}).items(): jobs.append((x['url'],f'{B}/{i}/{r}'))
    elif k=='t':
        for m in('Diffuse','nor_gl','Rough','Displacement'):
            if m in f: jobs.append((f[m][res]['jpg']['url'],f'{B}/{i}/{m}.jpg'))
    else: jobs.append((f['hdri'][res]['hdr']['url'],f'{B}/{i}.hdr'))
with cf.ThreadPoolExecutor(8) as e: list(e.map(lambda j:get(*j),jobs))
