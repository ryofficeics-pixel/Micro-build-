import sys; sys.path.insert(0,'pipeline/v4'); from follow import path,orbit
import os,math,numpy as np
W_=os.environ['MB_V2_WORK']; L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
D=np.load(W_+'/v4/ep003/perf_P.npz',allow_pickle=True); H=D['Bob_pose'].astype(float)[:,list(D['Bob_names']).index('spine_03')][:,:3,3]
k_=np.exp(-.5*(np.arange(-24,25)/9.)**2); k_/=k_.sum(); HS=np.stack([np.convolve(np.pad(H[:,i],24,mode='edge'),k_,'valid') for i in range(3)],1)
PB=np.load(W_+'/v3/perf_B.npz',allow_pickle=True); HB=PB['Luna_pose'].astype(float)[:,list(PB['Luna_names']).index('head')][:,:3,3]
def camB(f,u): h=HB[f+39]; return tuple(h+[-1.34+.18*u,-.42,-.0]),tuple(h+[0,0,-.02]),64,tuple(h+[-.09,-.02,.05]),.75
def camA(f,u):
    u=sm((f-1)/90); b=HS[min(f+39,327)]; return L((2.75,-2.15,-.12),(2.95,-2.1,.02),u),(b[0]*.78-.10,0,.72),34,(b[0],-.05,1.2),.45
def camX(f,u): u=(f-1)/71; return L((-2.35,-2.75,1.25),(-2.15,-2.95,1.12),u),L((.05,-.10,.62),(.22,-.10,.62),u),36,(-.45,-.25,.7),.6
def camC(f,u):
    u=(f-73)/107; k=sm(u*1.25); b=HS[min(max(f,1)+39,327)]; at=L((b[0]-.62,0,b[2]-.35),(1.58,0,.0),k); r=4.8*(1-k)+9.6*k; az=math.radians(-62*(1-k)-80*k); el=math.radians(5*(1-k)+9*k); return tuple(a+r*q for a,q in zip(at,(math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)))),at,36,(b[0],0,b[2]),.35*(1-k)+.7*k
def camY(f,u): u=(f-181)/107; b=HS[min(max(f,1)+39,327)]; return L((6.2,-3.1,.12),(6.7,-3.3,.40),sm(u)),L((2.1,0,.12),(2.42,0,.10),sm(u)),32,(b[0],-.05,b[2]),.55
def tidy(bpy):      # cup and pen out of the wide shot
    for o in bpy.data.objects:
        if 'saucer' in o.name or 'cup_small' in o.name or o.name=='tea' or 'pen_fancy' in o.name: o.location.x+=6
P=dict(blend='v4/ep003/wP.blend',N=288,tweak=tidy)
SHOTS=dict(A=dict(P,cam=camA),X=dict(P,cam=camX),C=dict(P,cam=camC,shake=.02),Y=dict(P,cam=camY),B=dict(blend='v4/ep003/wB.blend',N=60,shake=.006,cam=camB))
Q_=path('v4/ep003/perf_P.npz'); W_c=orbit(Q_,42,2.7,up=-.1,drop=.30,lens=46,fs=.5)
SHOTS['W']=dict(P,cam=W_c)      # added close-up
