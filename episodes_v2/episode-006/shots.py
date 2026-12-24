import os,math,numpy as np
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
W_=os.environ['MB_V2_WORK']; PB=np.load(W_+'/v3/perf_B.npz',allow_pickle=True); HB=PB['Luna_pose'].astype(float)[:,list(PB['Luna_names']).index('head')][:,:3,3]
def camB(f,u): h=HB[f+39]; return tuple(h+[-1.34+.18*u,.30,.0]),tuple(h+[0,0,-.02]),64,tuple(h+[-.09,.02,.05]),.75
def camA(f,u): u=(f-91)/71; return L((1.7,-5.0,1.35),(1.2,-4.5,1.15),sm(u)),L((.02,0,.55),(.02,0,.58),sm(u)),36,(.3,-.2,.9),.5
def camX(f,u): u=(f-1)/71; k=sm(u*1.1); return L((.5,-5.4,1.05),(.3,-5.0,-.62),k),L((0,0,.45),(0,0,-.30),k),38,(0,-.7,.0),.7
def camC(f,u): u=(f-55)/107; k=sm(u); return L((-1.6,-4.4,.35),(-2.6,-6.4,2.1),k),L((.0,0,.50),(0,0,.12),k),36,L((.2,-.1,.8),(0,0,.4),k),.5
def camY(f,u): u=(f-1)/107; return L((-1.9,-5.6,.95),(-1.3,-5.9,.75),sm(u)),L((0,0,.30),(0,0,.34),sm(u)),36,(.2,-.2,.7),.55
def clearer(bpy): c=bpy.context.scene.cycles; c.transmission_bounces=10; c.max_bounces=12
J=dict(tweak=clearer,blend='v4/ep006/wJ.blend',N=162); K=dict(tweak=clearer,blend='v4/ep006/wK.blend',N=108)
SHOTS=dict(A=dict(J,cam=camA),X=dict(J,cam=camX),C=dict(J,cam=camC),Y=dict(K,cam=camY),B=dict(blend='v4/ep006/wB.blend',N=60,shake=.006,cam=camB))
