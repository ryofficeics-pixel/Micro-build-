import os,math,numpy as np
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
W_=os.environ['MB_V2_WORK']; PB=np.load(W_+'/v3/perf_B.npz',allow_pickle=True); HB=PB['Luna_pose'].astype(float)[:,list(PB['Luna_names']).index('head')][:,:3,3]
def camB(f,u): h=HB[f+39]; return tuple(h+[-1.34+.18*u,-.40,.0]),tuple(h+[0,0,-.02]),64,tuple(h+[-.09,-.02,.05]),.75
def camA(f,u): u=(f-91)/71; return L((1.55,-3.7,.55),(1.25,-3.3,.85),sm(u)),L((.10,0,.62),(.10,0,.92),sm(u)),36,(.55,0,.8),.55
def camX(f,u): u=(f-1)/71; return L((-.35,-2.15,.62),(-.62,-1.85,.42),sm(u)),L((-.80,0,.52),(-.86,0,.34),sm(u)),40,(-.95,-.05,.3),.42
def camC(f,u): u=(f-55)/107; k=sm(u*1.15); return L((.75,-3.5,.95),(2.3,-6.6,1.75),k),L((-.45,0,.72),(.12,.0,.42),k),36,L((-.9,-.2,1.),(.2,0,.9),k),.45*(1-k)+.6*k
def camY(f,u): u=(f-1)/107; return L((2.9,-3.6,1.35),(2.2,-4.1,1.15),sm(u)),L((-.05,0,.66),(-.10,0,.72),sm(u)),35,(-.2,-.1,.9),.5
J=dict(blend='v4/ep005/wJ.blend',N=162); K=dict(blend='v4/ep005/wK.blend',N=108)
SHOTS=dict(A=dict(J,cam=camA),X=dict(J,cam=camX),C=dict(J,cam=camC),Y=dict(K,cam=camY),B=dict(blend='v4/ep005/wB.blend',N=60,shake=.006,cam=camB))
