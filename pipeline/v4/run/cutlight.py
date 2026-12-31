"""cutlight.py cutdir [names to mirror] : cut-outs brighter for the light drawing paper; named ones face the other way"""
import sys,glob
from PIL import Image,ImageOps,ImageEnhance
for f in glob.glob(sys.argv[1]+'/*.png'):
    i=Image.open(f); a=i.getchannel('A'); j=ImageEnhance.Brightness(i.convert('RGB')).enhance(1.35); j.putalpha(a); (ImageOps.mirror(j) if any(n in f for n in sys.argv[2:]) else j).save(f)
