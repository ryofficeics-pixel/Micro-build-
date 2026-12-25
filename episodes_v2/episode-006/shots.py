import sys; sys.path.insert(0,'pipeline/v4'); from follow import path,orbit
import os,math,numpy as np
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
W_=os.environ['MB_V2_WORK']; PB=np.load(W_+'/v3/perf_B.npz',allow_pickle=True); HB=PB['Luna_pose'].astype(float)[:,list(PB['Luna_names']).index('head')][:,:3,3]
def camB(f,u): h=HB[f+39]; return tuple(h+[-1.34+.18*u,.30,.0]),tuple(h+[0,0,-.02]),64,tuple(h+[-.09,.02,.05]),.75
def camA(f,u): u=(f-91)/71; return L((1.9,-5.0,2.75),(1.35,-4.7,2.35),sm(u)),L((.02,0,.42),(.02,0,.40),sm(u)),36,(.3,-.2,.9),.6
def camX(f,u): u=(f-1)/71; k=sm(u*1.1); return L((.6,-5.3,2.2),(.3,-5.7,-.50),k),L((0,0,.35),(0,0,.02),k),36,(0,-.7,.0),.75
def camC(f,u): u=(f-55)/107; k=sm(u); return L((-1.7,-4.6,2.0),(-2.5,-6.0,3.6),k),L((.0,0,.42),(0,0,.0),k),36,L((.2,-.1,.8),(0,0,.4),k),.6
def camY(f,u): u=(f-1)/107; return L((-1.9,-5.2,2.5),(-1.35,-5.3,2.2),sm(u)),L((0,0,.30),(0,0,.34),sm(u)),36,(.2,-.2,.7),.6
def clearer(bpy): c=bpy.context.scene.cycles; c.transmission_bounces=10; c.max_bounces=12; o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
J=dict(tweak=clearer,blend='v4/ep006/wJ.blend',N=162); K=dict(tweak=clearer,blend='v4/ep006/wK.blend',N=108)
M_=('ice','water','bubbles')
SHOTS=dict(A=dict(J,cam=camA,lock=(91,162),lock_objs=M_),X=dict(J,cam=camX),C=dict(J,cam=camC,lock=(55,162),lock_objs=M_),Y=dict(K,cam=camY,lock=(1,108),lock_objs=M_),B=dict(blend='v4/ep006/wB.blend',N=60,shake=.006,cam=camB))
Q_=path('v4/ep006/perf_K.npz'); W_c=orbit(Q_,28,3.0,up=.2,drop=.35,lens=44,fs=.6)
SHOTS['W']=dict(K,cam=W_c)      # added close-up
