"""neck.py perf.npz ... : straighten necks in solved takes (act.py also calls fix() on new ones).
Retargeted CMU clips left the neck up to 18 deg off to one side and leaning backwards. Here the neck follows the chest with a natural forward lean,
shares the head's turn, and the head keeps the way it faces but loses most of its sideways roll."""
import os,sys,numpy as np; W=os.environ['MB_V2_WORK']+'/'
from scipy.spatial.transform import Rotation as Ro
UP=np.array([0,0,1.]); FW=np.array([0,-1.,0]); nz=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-6); dg=np.degrees
def head_yaw(v): return np.unwrap(np.arctan2(v[:,0],-v[:,1]))      # 0 = facing -y
def tilt(v,f):
    s=np.cross(f,UP); return np.arctan2((v*f).sum(-1),v[:,2]),np.arctan2((v*s).sum(-1),np.hypot(v[:,2],(v*f).sum(-1)))
def fix(arm,names,P):
    """P: frames x bones x 4 x 4 (world) -> corrected copy"""
    B=arm.data.bones; n=list(names); P=np.array(P,float); T=lambda k:np.array(arm.matrix_world@B[k].head_local); M0=lambda k:np.array((arm.matrix_world@B[k].matrix_local).to_3x3().normalized()); g=lambda k:P[:,n.index(k),:3,3].copy(); ns=n.index('neck_01'); h=n.index('head')
    scale=np.linalg.norm(P[:,:,:3,:3],axis=2,keepdims=True); rot=lambda k:np.einsum('tij,kj->tik',P[:,n.index(k),:3,:3]/scale[:,n.index(k)],M0(k))
    Wc,Wh=rot('spine_03'),rot('head'); sh=g('upperarm_l')-g('upperarm_r'); sg=np.sign(np.cross(T('upperarm_l')-T('upperarm_r'),UP)@FW); f=np.cross(sh,UP)*sg; f[:,2]=0; f=nz(f)
    c,cs=tilt(nz(g('neck_01')-g('spine_03')),f); face=Wh@FW; ff=face.copy(); ff[:,2]=0; turn=np.arctan2(np.cross(f,nz(ff))[:,2],(f*nz(ff)).sum(1)); turn=np.clip(turn,-1.1,1.1)*np.clip(np.linalg.norm(ff,axis=1)*2,0,1)
    # head: same facing, 35 % of the roll
    side=nz(np.cross(ff,UP)); up=nz(np.cross(side,face)); hu=Wh@UP; roll=np.arctan2((hu*side).sum(1),(hu*up).sum(1)); w=np.clip((np.linalg.norm(ff,axis=1)-.3)/.4,0,1)*np.clip((1.2-np.abs(roll))/.4,0,1)
    Wn=Ro.from_rotvec(nz(face)*(roll*.65*w)[:,None]).as_matrix(); Wn1=Wn@Wh; chk=np.abs(np.arctan2(((Wn1@UP)*side).sum(1),((Wn1@UP)*up).sum(1))); Wn2=np.transpose(Wn,(0,2,1))@Wh; bad=np.median(chk-np.abs(roll))>0; Wn=Wn2 if bad else Wn1; r2=roll*(1-.65*w)
    # neck direction in the chest's facing plane
    d0=nz(T('head')-T('neck_01')); rest_c=np.arctan2(*(nz(T('neck_01')-T('spine_03'))[[1,2]]*[-1,1])); rest_n=np.arctan2(-d0[1],d0[2]); fw=np.clip(rest_n+.25*(c-rest_c),c+rest_n-rest_c-np.radians(36),c+rest_n-rest_c+np.radians(14)); sd=np.clip(.5*cs+.25*r2,-np.radians(9),np.radians(9))
    f2=Ro.from_rotvec(UP*(turn*.35)[:,None]).apply(f); s2=np.cross(f2,UP); d=np.sin(sd)[:,None]*s2+np.cos(sd)[:,None]*(np.sin(fw)[:,None]*f2+np.cos(fw)[:,None]*UP)
    Y=Ro.from_rotvec(UP*(np.arctan2(f2[:,1],f2[:,0])-np.arctan2(FW[1],FW[0]))[:,None]); a=Y.apply(np.tile(d0,(len(P),1))); ax=np.cross(a,d); sn=np.linalg.norm(ax,axis=1); ang=np.arctan2(sn,(a*d).sum(1)); Wk=(Ro.from_rotvec(ax/np.maximum(sn,1e-6)[:,None]*ang[:,None])*Y).as_matrix()
    kids=[i for i,q in enumerate(n) if q in B and any(p.name=='head' for p in B[q].parent_recursive)]; loc={i:np.linalg.inv(P[:,h])@P[:,i] for i in kids}; L=np.linalg.norm(g('head')-g('neck_01'),axis=1)[:,None]
    P[:,ns,:3,:3]=(Wk@M0('neck_01'))*scale[:,ns]; P[:,h,:3,:3]=(Wn@M0('head'))*scale[:,h]; P[:,h,:3,3]=P[:,ns,:3,3]+d*L
    for i,l in loc.items(): P[:,i]=P[:,h]@l
    fix.note=f"neck fwd {dg(np.median(fw)):.0f} side {dg(np.median(sd)):.0f} (max {dg(np.abs(sd).max()):.0f}), head roll {dg(np.median(roll)):.0f} -> {dg(np.median(np.arctan2(((Wn@UP)*side).sum(1),((Wn@UP)*up).sum(1)))):.0f}, biggest frame step {np.linalg.norm(np.diff(P[:,h,:3,3]-P[:,n.index('spine_03'),:3,3],axis=0),axis=1).max():.3f}"
    return P
if __name__=='__main__':
    import bpy
    for p in sys.argv[1:]:
        D=dict(np.load(p,allow_pickle=True))
        if 'neck_ok' in D: print('already',p); continue
        np.savez(p[:-4]+'.oldneck.npz',**D)
        for nm in('Bob','Luna'):
            if nm+'_pose' not in D: continue
            bpy.ops.wm.open_mainfile(filepath=W+f'v3/{nm}.d.blend'); D[nm+'_pose']=fix(bpy.data.objects[nm],D[nm+'_names'],D[nm+'_pose']).astype(np.float32); print('NECK',p[-20:],nm,fix.note)
        D['neck_ok']=1; np.savez(p,**D)
