import sys; sys.path.insert(0,'pipeline/v4'); from follow import path,orbit
import os,math
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
import numpy as np
W_=os.environ['MB_V2_WORK']; PB=np.load(W_+'/v3/perf_B.npz',allow_pickle=True); HB=PB['Luna_pose'].astype(float)[:,list(PB['Luna_names']).index('head')][:,:3,3]
def camB(f,u): h=HB[f+39]; return tuple(h+[-1.34+.18*u,-.34,.03]),tuple(h+[0,0,-.02]),64,tuple(h+[-.09,.0,.05]),.75
def camA(f,u): u=(f-1)/71; return L((1.5,-3.3,-.55),(1.2,-2.9,-.30),u),L((-.04,0,.58),(-.02,0,.66),u),35,(0,-.05,1.2),.5
def camX(f,u): u=(f-1)/71; return L((-.75,-1.25,.34),(-.45,-1.35,.26),u),(0,0,.10),46,(0,-.08,.05),.45
def camC(f,u):
    u=(f-1)/107; k=sm((u-.62)/.38); at=L((-.03,0,.75),(-.75,.2,-.35),k); r=3.6*(1-k)+9.5*k; az=math.radians(-62*(1-k)-82*k); el=math.radians(3*(1-k)+11*k); return tuple(a+r*q for a,q in zip(at,(math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)))),at,35,(0,0,.8),.42*(1-k)+.7*k
def camY(f,u): u=(f-91)/107; return L((1.7,-4.9,.25),(1.15,-4.4,.10),sm(u)),L((-.78,.2,.30),(-.80,.2,.42),sm(u)),34,(-.2,0,1.),.6
Q=dict(blend='v4/ep004/wQ.blend',N=200); J=dict(blend='v4/ep004/wJ.blend',N=108)
SHOTS=dict(A=dict(Q,cam=camA),X=dict(Q,cam=camX),Y=dict(Q,cam=camY),C=dict(J,cam=camC),B=dict(blend='v4/ep004/wB.blend',N=60,shake=.006,cam=camB))
Q_=path('v4/ep004/perf_Q.npz'); O_=orbit(Q_,-30,2.7,up=-.2,drop=.22,lens=44,fs=.5)
def W_c(f,u):      # from his face down to the shell under his boot
    l,a,n,p,s=O_(f,u); k=sm((f-24)/48); return (l[0],l[1],l[2]-.95*k),(a[0]*(1-k),a[1]*(1-k),a[2]*(1-k)-.02*k),n,(p[0]*(1-k),p[1]*(1-k)-.05*k,p[2]*(1-k)+.02*k),s
SHOTS['W']=dict(Q,cam=W_c)      # added close-up
