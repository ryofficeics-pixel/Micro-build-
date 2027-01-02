# every sound effect of every episode called with the right arguments?
import runpy,glob,inspect,sys,os; sys.path[:0]=['pipeline/v4','pipeline/v3','pipeline/v2']
import ast
SRC='pipeline/v4/sound.py'; C=[n for n in ast.parse(open(SRC).read()).body if isinstance(n,ast.ClassDef) and n.name=='Mix'][0]; D={n.name:([a.arg for a in n.args.args][1:],len(n.args.defaults)) for n in C.body if isinstance(n,ast.FunctionDef)}
for p in sorted(glob.glob('episodes_v2/episode-*/edit_spec.py')):
    try: m=runpy.run_path(p)
    except Exception as e: print(p[20:31],'ERR',repr(e)[:80]); continue
    fx=m.get('FX') or m.get('fx') or []
    for x in (fx(lambda *a:0.) if callable(fx) else fx):
        k=x[-1] if isinstance(x[-1],dict) else {}
        if x[0] not in D: print(p[20:31],x,'unknown'); continue
        ar,nd=D[x[0]]; need=ar[1:len(ar)-nd]; bad=[n for n in need if n not in k]+[n for n in k if n not in ar]
        if bad: print(p[20:31],x,bad)
