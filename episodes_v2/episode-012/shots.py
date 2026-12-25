import os,math,numpy as np
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
W_=os.environ['MB_V2_WORK']; PB=np.load(W_+'/v3/perf_B.npz',allow_pickle=True); HB=PB['Luna_pose'].astype(float)[:,list(PB['Luna_names']).index('head')][:,:3,3]
def camB(f,u): h=HB[f+39]; return tuple(h+[-1.34+.18*u,.30,.0]),tuple(h+[0,0,-.02]),64,tuple(h+[-.09,.02,.05]),.75
def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
S=dict(tweak=soft,blend='v4/ep012/wS.blend',N=130); R=dict(tweak=soft,blend='v4/ep012/wR.blend',N=150); T=dict(tweak=soft,blend='v4/ep012/wT.blend',N=150)
SHOTS=dict(
 A=dict(S,lock=(1,130),lock_objs=('ball',),pad=(50,40,60,50),cam=lambda f,u:((.6,-9.2,2.6),(1.55,0,1.45),30,(.6,-.2,1.1),1.6)),
 W=dict(S,lock=(1,130),lock_objs=('ball',),pad=(40,40,50,40),cam=lambda f,u:((-1.0,-3.9,1.25),(.25,0,1.0),34,(-.2,-.2,1.1),.9)),
 C=dict(R,lock=(1,150),lock_objs=('ball',),pad=(60,40,60,60),cam=lambda f,u:((-2.6,-9.6,2.1),(-.6,0,1.25),29,(-1.5,-.2,1.2),1.8)),
 X=dict(R,lock=(1,150),lock_objs=('ball',),pad=(50,40,60,60),cam=lambda f,u:((-3.0,-3.9,1.0),(-1.6,0,1.05),32,(-2.2,-.2,1.1),.9)),
 Y=dict(T,lock=(1,150),lock_objs=('ball',),pad=(50,40,60,50),cam=lambda f,u:((1.2,-8.0,2.5),(2.0,0,1.75),29,(1.5,-.2,1.7),1.6)),
 B=dict(blend='v4/ep012/wB.blend',N=60,shake=.006,cam=camB))
