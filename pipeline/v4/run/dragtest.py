import sys,cv2,glob,os,numpy as np
sys.path.insert(0,'pipeline/v4'); import between as B
S=os.environ['S']
for n in sys.argv[1:]:
    ls=open(f'{S}/ep{n}/list.txt').read().strip().split(';'); tot=0; w=[]
    for q in ls:
        s,a,b,_=q.split('|')
        for i in range((int(a)+2)//2*2,int(b),6):
            P=[cv2.imread(f'{S}/ep{n}/fn/{s}_{k:04d}.png') for k in(i-1,i,i+1)]
            if any(x is None for x in P): continue
            tot+=1; c=int(B.drag(P[0],P[2],P[1]).sum()); w.append((c,s,i))      # P[1] = frame that was used
    w.sort(reverse=True); print(n,'checked',tot,'over 60 px:',sum(c>60 for c,_,_ in w),'worst',w[:4],flush=True)
