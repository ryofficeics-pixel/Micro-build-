import sys; sys.path.insert(0,'pipeline/v4'); from follow import path,orbit
import os,math,numpy as np
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
W_=os.environ['MB_V2_WORK']; PB=np.load(W_+'/v3/perf_B.npz',allow_pickle=True); HB=PB['Luna_pose'].astype(float)[:,list(PB['Luna_names']).index('head')][:,:3,3]
def camB(f,u): h=HB[f+39]; return tuple(h+[-1.34+.18*u,-.40,.0]),tuple(h+[0,0,-.02]),64,tuple(h+[-.09,-.02,.05]),.75
def camA(f,u): u=(f-91)/71; return L((1.0,-6.6,.90),(.9,-6.0,1.05),sm(u)),L((.42,0,.60),(.44,0,.74),sm(u)),36,(.3,0,.8),.6
def camX(f,u): u=(f-1)/71; return L((-.35,-2.15,.62),(-.62,-1.85,.42),sm(u)),L((-.80,0,.52),(-.86,0,.34),sm(u)),40,(-.95,-.05,.3),.42
def camC(f,u): u=(f-55)/107; k=sm(u*1.15); return L((.75,-3.5,.95),(1.6,-7.2,1.7),k),L((-.45,0,.72),(.08,.0,.48),k),36,L((-.9,-.2,1.),(.2,0,.9),k),.45*(1-k)+.6*k
def camY(f,u): u=(f-1)/107; return L((1.8,-7.1,1.6),(1.4,-6.8,1.4),sm(u)),L((-.08,0,.62),(-.12,0,.68),sm(u)),36,(-.2,-.1,.9),.55
def clearer(bpy): c=bpy.context.scene.cycles; c.transmission_bounces=12; c.max_bounces=14
J=dict(tweak=clearer,blend='v4/ep005/wJ.blend',N=162); K=dict(tweak=clearer,blend='v4/ep005/wK.blend',N=108)
SHOTS=dict(A=dict(J,cam=camA),X=dict(J,cam=camX),C=dict(J,cam=camC),Y=dict(K,cam=camY),B=dict(blend='v4/ep005/wB.blend',N=60,shake=.006,cam=camB))
Q_=path('v4/ep005/perf_K.npz'); W_c=orbit(Q_,30,3.2,up=.1,drop=.35,lens=44,fs=.6)
SHOTS['W']=dict(K,cam=W_c)      # added close-up
