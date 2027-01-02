"""stage 1: performance. perform.py A|B|C -> perf_<shot>.npz (poses incl. A-pose lead-in, paper surface)"""
import os,sys; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(os.path.dirname(H),'v2')]
import sys; 
from mv import *; from motion import Plate; from gait import gait
shot=sys.argv[-1]; N=dict(A=72,B=60,C=108)[shot]; RAMP,SET=26,14; PRE=RAMP+SET; GAP,PW=3.9,3.7; FP,FD=.07,.2
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def person(nm):
    bpy.ops.wm.open_mainfile(filepath=V+f'{nm}.d.blend'); return bpy.data.objects[nm],next(o for o in bpy.data.objects if 'boots' in o.name)
def feet(poses,con,mass):
    r=[]
    for f,P in enumerate(poses):
        w=np.array([con['l'][f],con['r'][f]])+1e-3; w/=w.sum(); r.append([(*(P['foot_'+s][:2,3]*.4+P['ball_'+s][:2,3]*.6),w[i]) for i,s in enumerate('lr')])
    return r
class Sheet:
    def __init__(s,pl,U): s.pl,s.U=pl,U
    def __call__(s,f,x,y):
        pl=s.pl; pl.u[:]=0; pl.u=(s.U[min(f,len(s.U)-1)]/pl.sc).ravel(); z,gx,gy=pl.at(x,y,True); return z+OFF,nz(np.array([-gx,-gy,1.]))
OFF=.003; WIDE=0
def lead(arm,P0,M):
    """A-pose -> first pose, so cloth starts from its sewn shape and settles"""
    B=arm.data.bones; R0={b.name:np.array(arm.matrix_world@b.matrix_local) for b in B}; out=[]
    for i in range(RAMP):
        t=sm(0,RAMP-1,i); W={}
        for b in B:
            n=b.name; p=b.parent.name if b.parent else None; r0,r1=(R0[n],P0[n]) if p is None else (np.linalg.inv(R0[p])@R0[n],np.linalg.inv(P0[p])@P0[n]); a,c=Ro.from_matrix(orth(r0[:3,:3])),Ro.from_matrix(orth(r1[:3,:3])); L=np.eye(4); L[:3,:3]=(a*Ro.from_rotvec((a.inv()*c).as_rotvec()*t)).as_matrix(); L[:3,3]=r0[:3,3]*(1-t)+r1[:3,3]*t
            if n=='pelvis':
                q0,q1=R0[n],P0[n]; a,c=Ro.from_matrix(orth(q0[:3,:3])),Ro.from_matrix(orth(q1[:3,:3])); L=np.eye(4); L[:3,:3]=(a*Ro.from_rotvec((a.inv()*c).as_rotvec()*t)).as_matrix(); L[:3,3]=q1[:3,3]+np.array([0,0,(q0[2,3]-q1[2,3])*(1-t)]); W[n]=L; continue
            W[n]=L if p is None else W[p]@L
        out.append(W)
    return out
def look(base,keys):
    """gentle added head turn on top of the capture: keys f->(yaw,pitch,roll) deg"""
    wt=dict(spine_03=.1,neck_01=.4,head=1.)
    def a(f,n):
        if n[:-2] in('upperarm','lowerarm','hand') and WIDE: return rv(base,math.radians(WIDE)*{'u':1,'l':.7,'h':.1}[n[0]]*(1 if n[-1]=='l' else -1))
        if n not in wt: return None
        y,p,r=[math.radians(q)*wt[n] for q in keys(f-SET)]; F=base; S_=np.cross(F,UP); return rv(UP,y)@rv(S_,p)@rv(F,r)
    return a
def run(nm,clip,start,x,y,mass,plate=None,ridge=None,heading=0.,speed=1.,keys=None,face=None):
    arm,bo=person(nm); c=Clip(clip); T=N+SET; h=np.array([math.cos(heading),math.sin(heading),0]) if face is None else face; kw=dict(x0=x,y0=y,heading=heading,speed=speed,ridge=ridge,add=look(h,keys) if keys else None)
    P,i=move(arm,bo,c,start,T,**kw); U=None
    if plate is not None:
        for it in range(2):
            pl=plate(); pl.u[:]=0; pl.v[:]=0; F=feet(P,i['con'],mass); acc=np.gradient(np.gradient(gf(np.array([Q['pelvis'][2,3] for Q in P]) if it==0 else i['pel'][:,2],2)))*900; U=[]
            for q in range(20): pl.step(F[0],mass)
            for f in range(T): U.append(pl.step([(a,b,w*float(np.clip(1+acc[f]/9.81,.5,1.6))) for a,b,w in F[f]],mass).copy())
            P,i=move(arm,bo,c,start,T,floor=Sheet(pl,np.array(U)),**kw)
    g=gait(J(P[SET:])); print('PERF',shot,nm,clip,g); names=[b.name for b in arm.data.bones]; L=lead(arm,P[0],mass)+P; return names,np.array([[W[n] for n in names] for W in L],np.float32),(None if U is None else np.concatenate([np.repeat(np.array(U[:1]),RAMP,0),np.array(U)]).astype(np.float32))
D={}
def put(nm,r,**k): D[nm+'_names']=np.array(r[0]); D[nm+'_pose']=r[1]; 
if shot=='A':
    pl=lambda:Plate(GAP,PW,tension=float(os.environ.get('TEN','1.1'))); r=run('Bob',os.environ.get('CA','b7'),int(os.environ.get('SA','60')),-1.55,0,80,pl,speed=1.0,keys=lambda f:(-10*sm(34,52,f),-4+14*sm(34,50,f),0)); put('Bob',r); D['sag']=r[2]
if shot=='B':
    WIDE=9; r=run('Luna','Neutral_ID',60,2.75,.1,60,heading=math.radians(HB:=float(os.environ.get('HB','42'))),keys=lambda f:(float(os.environ.get("YA","12"))+17*math.sin(max(0,f-12)*.36)*sm(12,20,f)*(1-sm(32,42,f)),float(os.environ.get("PI","18.5"))-2*sm(34,48,f),float(os.environ.get("RO","0"))+4*sm(34,48,f)),face=np.array([-1.,0,0])) ; put('Luna',r)
if shot=='C':
    pl=lambda:Plate(GAP,16*FP,fold=FD/25)
    WIDE=9; a=run('Bob','w49',int(os.environ.get('SB','28')),-2.75,.27,80,pl,ridge=2*FP,speed=1.,keys=lambda f:(-24*sm(4,26,f)+10*sm(60,90,f),3,0)); put('Bob',a)
    WIDE=10; b=run('Luna','w16',int(os.environ.get('SL','2')),-1.55,-.27,60,pl,ridge=2*FP,speed=.93,keys=lambda f:(16*sm(18,36,f)*(1-sm(62,84,f)),2,0)); put('Luna',b); D['sag']=a[2]+b[2]
np.savez(V+f'perf_{shot}.npz',PRE=PRE,**D); print('sag max cm (scene)',{k:float(-v.min()*100) for k,v in D.items() if k=='sag'}); print('SAVED perf',shot,{k:getattr(v,'shape',v) for k,v in D.items()})
