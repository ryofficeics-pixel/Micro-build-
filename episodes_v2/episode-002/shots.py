import sys; sys.path.insert(0,'pipeline/v4'); from follow import path,orbit
import os,math,numpy as np
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:u*u*(3-2*u)
PB=np.load(os.environ['MB_V2_WORK']+'/v3/perf_B.npz',allow_pickle=True); HB=PB['Luna_pose'].astype(float)[:,list(PB['Luna_names']).index('head')][:,:3,3]
def camB(f,u): h=HB[f+39]; return tuple(h+[-1.34+.18*u,.50,-.02]),tuple(h+[0,0,-.02]),64,tuple(h+[-.09,.02,.05]),.75
def camC(f,u):
    k=sm(u)**1.2; m=(-1.65+3.2*u,0,1.15); at=L((m[0]+.25,0,m[2]-.15),(.1,0,-.35),k); r=3.7*(1-k)+14.5*k; az=math.radians(-52*(1-k)-76*k); el=math.radians(6*(1-k)+31*k); loc=tuple(a+r*b for a,b in zip(at,(math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)))); return loc,at,34,m,.28*(1-k)+.55*k
SHOTS=dict(
 A=dict(blend='v4/ep002/wA.blend',N=72),
 B=dict(blend='v4/ep002/wB.blend',N=60,shake=.006,cam=camB),
 X=dict(blend='v4/ep002/wA.blend',N=72,cam=lambda f,u:(L((.35,-2.0,.36),(.62,-1.45,.27),u),L((-1.02,0,-.02),(-.14,.12,-.10),u),52,L((-1.1,-.2,.1),(-.15,-.1,0),u),.5)),
 C=dict(blend='v4/ep002/wC.blend',N=108,cam=camC),
 Y=dict(blend='v4/ep002/wC.blend',N=108,cam=lambda f,u:((-1.08+3.35*u+2.55,-2.75,1.05),(-1.08+3.35*u-.42,-.03,.98),36,(-1.08+3.35*u,-.3,1.4),.40)))
Q_=path('v3/perf_C.npz','Bob','pelvis'); W_c=orbit(Q_,40,2.3,up=-.45,drop=.62,lens=44,fs=.8)
SHOTS['W']=dict(dict(blend='v4/ep002/wC.blend',N=108),cam=W_c)      # added close-up
