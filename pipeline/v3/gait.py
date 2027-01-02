"""gait metrics from joint positions only, so source capture and our character are compared the same way"""
import os,sys; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(os.path.dirname(H),'v2')]
import sys,numpy as np; sys.path.insert(0,'/home/user/Micro-build-')
D=np.degrees; nz=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
def ang(a,b): return D(np.arccos(np.clip((nz(a)*nz(b)).sum(-1),-1,1)))
def gait(P,fps=30):
    g=P; hip=(g('thigh_l')+g('thigh_r'))/2; T=hip[-1]-hip[0]; f=T*[1,1,0]; f=f/np.linalg.norm(f); up=np.array([0,0,1.]); o={}
    leg=np.linalg.norm(g('thigh_l')-g('calf_l'),axis=1).mean()+np.linalg.norm(g('calf_l')-g('foot_l'),axis=1).mean()
    o['speed m/s']=np.linalg.norm(T[:2])/len(hip)*fps; k=np.concatenate([ang(g('calf_'+s)-g('thigh_'+s),g('foot_'+s)-g('calf_'+s)) for s in 'lr']); o['knee min']=np.percentile(k,3); o['knee max']=np.percentile(k,98)
    tr=(g('neck_01')-hip); o['trunk lean']=np.median(D(np.arctan2(tr@f,tr@up)))
    for n,a,b in(('hip swing','thigh','foot'),('arm swing','upperarm','hand')):
        r=[]
        for s in 'lr': v=g(b+'_'+s)-g(a+'_'+s); t=D(np.arctan2(v@f,-(v@up))); r.append(np.percentile(t,97)-np.percentile(t,3))
        o[n]=np.mean(r)
    o['elbow mean']=np.mean([ang(g('lowerarm_'+s)-g('upperarm_'+s),g('hand_'+s)-g('lowerarm_'+s)).mean() for s in 'lr']); o['hip bob cm']=(np.percentile(hip[:,2],97)-np.percentile(hip[:,2],3))*100; o['leg cm']=leg*100
    o['hip/leg']=(hip[:,2]-min(np.percentile(g('foot_l')[:,2],3),np.percentile(g('foot_r')[:,2],3))).mean()/leg
    return {k:round(float(v),2) for k,v in o.items()}
