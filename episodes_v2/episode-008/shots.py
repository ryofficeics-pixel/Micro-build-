import sys; sys.path.insert(0,'pipeline/v4'); from follow import path,orbit
import os,math,numpy as np
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
W_=os.environ['MB_V2_WORK']; PB=np.load(W_+'/v3/perf_B.npz',allow_pickle=True); HB=PB['Luna_pose'].astype(float)[:,list(PB['Luna_names']).index('head')][:,:3,3]
VT,TD=8.2/30,40; HL=lambda f:VT*max(0,TD-f)      # landing: the camera stands on the desk, which rises past Bob
def camB(f,u): h=HB[f+39]; return tuple(h+[-1.34+.18*u,.30,.0]),tuple(h+[0,0,-.02]),64,tuple(h+[-.09,.02,.05]),.75
def camA(f,u): k=sm((f-1)/129); return L((-2.5,-7.7,1.5),(-1.9,-6.9,1.8),k),L((.1,0,2.35),(.1,0,2.30),k),30,(0,0,1.6),1.4
def camX(f,u): u=(f-60)/70; k=sm(u); return L((-1.1,-3.6,.05),(-.6,-3.9,-.2),k),L((.25,0,2.45),(.35,0,2.5),k),23,(.1,-.2,1.6),1.8
def camC(f,u): h=HL(f); k=sm((f-20)/80); return L((-3.4,-7.6,1.5-h),(-2.8,-7.0,1.7-h),k),L((.1,0,2.1-h),(.15,0,1.5-h),k),31,(0,0,1.2-h*.5),1.4
def camZ(f,u): k=sm((f-60)/44); return L((2.6,-5.6,1.2),(2.2,-5.2,1.3),k),L((0,0,1.6),(0,0,1.0),k),31,(0,-.2,1.2),1.4
def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
D=dict(tweak=soft,blend='v4/ep008/wD.blend',N=130); K=dict(tweak=soft,blend='v4/ep008/wL.blend',N=104)
SHOTS=dict(A=dict(D,cam=camA),X=dict(D,cam=camX),C=dict(K,cam=camC),Z=dict(K,cam=camZ),B=dict(blend='v4/ep008/wB.blend',N=60,shake=.006,cam=camB))
Q_=path('v4/ep008/perf_D.npz',sm=9.); O_=orbit(Q_,24,2.5,up=-.25,drop=.10,lens=40,fs=.7)
SHOTS['W']=dict(D,cam=lambda f,u:O_(f,u,20,123))      # added close-up
