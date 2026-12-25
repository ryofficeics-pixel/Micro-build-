"""badpng.py dirs.. : delete my own unreadable frames so that render.sh makes them again"""
import sys,glob,os; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
def bad(p):
    try: Image.open(p).load(); return None
    except Exception: return p
L=[p for d in sys.argv[1:] for p in glob.glob(d+'/*.png')]
with ThreadPoolExecutor(4) as e:
    for p in filter(None,e.map(bad,L)): print('BAD',p,os.path.getsize(p)); os.path.islink(p) or os.remove(p)
print(len(L),'checked')
