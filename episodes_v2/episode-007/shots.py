import sys; sys.path.insert(0,'pipeline/v4'); from follow import path,orbit
import os,math,numpy as np
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
W_=os.environ['MB_V2_WORK']; PB=np.load(W_+'/v3/perf_B.npz',allow_pickle=True); HB=PB['Luna_pose'].astype(float)[:,list(PB['Luna_names']).index('head')][:,:3,3]
try: PX=np.load(W_+'/v4/ep007/perf_R.npz')['push_x']
except Exception: PX=np.zeros(150)-1.45
def camB(f,u): h=HB[f+39]; return tuple(h+[-1.34+.18*u,.30,.0]),tuple(h+[0,0,-.02]),64,tuple(h+[-.09,.02,.05]),.75
def camA(f,u): k=sm(u); return L((-1.35,-6.3,1.35),(-1.2,-5.7,1.25),k),L((-.72,0,1.18),(-.76,0,1.14),k),27,(-1.8,-.1,1.1),.8
def camX(f,u): x=PX[f-1]; return L((x-.35,-4.7,.62),(x+.05,-4.3,.46),sm(u)),L((x+.62,0,.62),(x+.80,0,.56),sm(u)),31,(x+.8,-1.1,.2),1.2
def camC(f,u): u=(f-55)/95; k=sm(u); x=PX[f-1]; return L((-2.6,-5.9,2.2),(-2.3,-6.4,2.6),k),L((x+.42,0,1.62),(x+.36,0,1.55),k),33,(x+.2,0,1.6),.8
def camY(f,u): u=(f-1)/107; k=sm(u); x=PX[f-1]; return L((-1.75,-5.9,1.35),(-1.35,-6.1,1.5),k),L((x+.42,0,1.70),(x+.42,0,1.66),k),33,(x+.2,0,1.6),.8
def camZ(f,u): return L((-2.0,-3.1,1.0),(-1.95,-2.75,.98),sm(u)),L((-1.82,0,.92),(-1.80,0,.95),sm(u)),36,(-1.75,-.1,1.1),.9
def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
S_=dict(tweak=soft,blend='v4/ep007/wS.blend',N=72); R=dict(tweak=soft,blend='v4/ep007/wR.blend',N=150)
SHOTS=dict(A=dict(S_,cam=camA,lock=(1,72)),Z=dict(S_,cam=camZ,lock=(1,54)),X=dict(R,cam=camX,lock=(1,72),lock_objs=('block','pencil*')),C=dict(R,cam=camC,lock=(55,126),lock_objs=('block','pencil*')),Y=dict(R,cam=camY,lock=(1,84),lock_objs=('block','pencil*')),B=dict(blend='v4/ep007/wB.blend',N=60,shake=.006,cam=camB))
Q_=path('v4/ep007/perf_R.npz'); W_c=orbit(Q_,-82,3.1,up=.1,drop=.22,lens=42,fs=.8)
SHOTS['W']=dict(R,cam=W_c)      # added close-up
