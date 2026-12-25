"""legcheck.py perf.npz cloth.npz Name : trouser width round each thigh and calf, per frame, as a share of the take's own median. Low = cloth crumpled onto the leg."""
import sys,os,numpy as np,bpy
for a in range(1,len(sys.argv)-2,3):
    pf,cl,nm=sys.argv[a:a+3]; D=np.load(pf,allow_pickle=True); C=np.load(cl); n=list(D[nm+'_names']); P=D[nm+'_pose'].astype(float); k=next(q for q in C.files if 'trousers' in q); bpy.ops.wm.open_mainfile(filepath=os.environ['MB_V2_WORK']+f'/v3/{nm}.d.blend'); M=np.array(bpy.data.objects[k].matrix_world); V=C[k].astype(float); dr=C['DRIFT']; V=V@M[:3,:3].T+M[:3,3]+dr[:,None]; out=[]
    for s in 'lr':
        for p,q in((f'thigh_{s}',f'calf_{s}'),(f'calf_{s}',f'foot_{s}')):
            A=P[:,n.index(p),:3,3]; B=P[:,n.index(q),:3,3]; ax=B-A; L=np.linalg.norm(ax,axis=1); ax/=L[:,None]; d=V-A[:,None]; t=np.einsum('fvi,fi->fv',d,ax)/L[:,None]; r=np.linalg.norm(d-np.einsum('fv,fi->fvi',t*L[:,None],ax),axis=2); out.append([np.percentile(r[f][(t[f]>.3)&(t[f]<.8)&(r[f]<.22)],60) if ((t[f]>.3)&(t[f]<.8)&(r[f]<.22)).sum()>20 else 0 for f in range(len(V))])
    o=np.array(out); w=o/np.median(o,axis=1,keepdims=True); bad=np.where(w.min(0)<.78)[0]-39; print('LEGS',pf[-18:],nm,'width cm',(np.median(o,1)*100).round(1),'lowest',w.min().round(2),'thin frames',(f'{bad.min()}..{bad.max()} ({len(bad)})' if len(bad) else 'none'))
