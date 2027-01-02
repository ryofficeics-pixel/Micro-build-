import os,math,numpy as np
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
W_=os.environ['MB_V2_WORK']; PB=np.load(W_+'/v3/perf_B.npz',allow_pickle=True); HB=PB['Luna_pose'].astype(float)[:,list(PB['Luna_names']).index('head')][:,:3,3]
def camB(f,u): h=HB[f+39]; return tuple(h+[-1.34+.18*u,.30,.0]),tuple(h+[0,0,-.02]),64,tuple(h+[-.09,.02,.05]),.75
def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
H=dict(tweak=soft,blend='v4/ep009/wH.blend',N=130); R=dict(tweak=soft,blend='v4/ep009/wR.blend',N=130); U=dict(tweak=soft,blend='v4/ep009/wU.blend',N=110)
SHOTS=dict(
 A=dict(H,lock=(1,130),pad=(40,40,130,130),cam=lambda f,u:((-1.7,-11.6,2.6),(.05,0,5.0),29,(0,0,4.),1.6)),
 W=dict(H,lock=(1,130),pad=(30,30,60,60),cam=lambda f,u:((-1.9,-4.5,2.5),(.0,0,3.72),34,(0,-.1,3.8),.9)),
 X=dict(R,lock=(1,130),lock_objs=('balloon',),cam=lambda f,u:((-1.3,-9.0,1.9),(.35,0,1.75),29,(-.9,-.2,1.3),1.1)),
 C=dict(U,lock=(1,110),lock_objs=('balloon','scrap*'),cam=lambda f,u:((-1.0,-6.4,.85),(.15,0,1.75),30,(0,-.1,1.3),1.2)),
 Y=dict(U,cam=lambda f,u:(L((-.9,-2.3,1.30),(-.72,-2.05,1.28),sm(u)),L((.02,0,1.50),(.02,0,1.52),sm(u)),36,(0,-.12,1.42),.7)),
 B=dict(blend='v4/ep009/wB.blend',N=60,shake=.006,cam=camB))
