#!/bin/bash
# unpack.sh NNN : fn.pack/ (made by pack.sh) -> fn/ with the same PNG frames
S=/tmp/claude-0/s/869988156575/scratchpad; PYTHONPATH=$S/lib /home/user/Micro-build-/.venv/bin/python - $S/v4/ep$1 <<'E'
import cv2,os,sys,json,glob,shutil,subprocess as sp,numpy as np
w=sys.argv[1]; k=w+'/fn.pack/'; o=w+'/fn/'; os.makedirs(o,exist_ok=True)
for s,x in json.load(open(k+'index.json')).items():
    W,h=x['size']; r=sp.Popen(['ffmpeg','-v','error','-i',f'{k}{s}.mkv','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE)
    for i in x['frames']: cv2.imwrite(f'{o}{s}_{i:04d}.png',np.frombuffer(r.stdout.read(W*h*3),np.uint8).reshape(h,W,3))
for p in glob.glob(k+'*'):
    if not p.endswith('.mkv') and not p.endswith('index.json'): shutil.copy(p,o)
print('unpacked',len(os.listdir(o)))
E
