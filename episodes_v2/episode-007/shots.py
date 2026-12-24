import os,math,numpy as np
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
W_=os.environ['MB_V2_WORK']; PB=np.load(W_+'/v3/perf_B.npz',allow_pickle=True); HB=PB['Luna_pose'].astype(float)[:,list(PB['Luna_names']).index('head')][:,:3,3]
try: PX=np.load(W_+'/v4/ep007/perf_R.npz')['push_x']
except Exception: PX=np.zeros(150)-1.45
def camB(f,u): h=HB[f+39]; return tuple(h+[-1.34+.18*u,.30,.0]),tuple(h+[0,0,-.02]),64,tuple(h+[-.09,.02,.05]),.75
def camA(f,u): k=sm(u); return L((-2.7,-5.6,1.25),(-2.45,-5.0,1.15),k),L((-.72,0,1.12),(-.80,0,1.08),k),34,(-1.8,0,1.1),.8
def camX(f,u): x=PX[f-1]; return L((x+.1,-3.6,.42),(x+.3,-3.3,.34),sm(u)),L((x+.75,0,.42),(x+.85,0,.40),sm(u)),38,(x+.9,-1.2,.2),1.2
def camC(f,u): u=(f-55)/95; k=sm(u); x=PX[f-1]; return L((-3.2,-6.0,2.3),(-3.0,-7.0,2.9),k),L((x+.45,0,1.55),(x+.35,0,1.45),k),33,(x+.2,0,1.6),.8
def camY(f,u): u=(f-1)/107; k=sm(u); x=PX[f-1]; return L((-3.6,-4.9,1.9),(-3.3,-5.3,1.75),k),L((x+.35,0,1.50),(x+.40,0,1.50),k),33,(x+.0,0,1.6),.8
def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
S_=dict(tweak=soft,blend='v4/ep007/wS.blend',N=72); R=dict(tweak=soft,blend='v4/ep007/wR.blend',N=150)
SHOTS=dict(A=dict(S_,cam=camA),X=dict(R,cam=camX),C=dict(R,cam=camC),Y=dict(R,cam=camY),B=dict(blend='v4/ep007/wB.blend',N=60,shake=.006,cam=camB))
