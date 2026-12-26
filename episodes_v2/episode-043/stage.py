"""Ep 43: a flashlight slides up to Bob and his shadow becomes a giant; Luna, close to the wall, keeps hers. The shadow is really cast by a small lamp; Bob balances with his arms out so it reads as a person. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,torch
BOOKS=[]; DESK_Z=0.; TOP=0.; YW=2.0; A_=np.array([-1.75,-4.5,.64]); B_=np.array([-.42,-1.05,.64]); AIM=(.35,2.,1.55); HB=1.72
who=dict(Bob=('ep004:Q',(0,0,0,-45),0),Luna=('ep009:U',(2.15,1.15,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('E',130),('T',140))}      # far, near, moving
def pos(shot,f): u=dict(H=0.,E=1.)[shot] if shot in 'HE' else sm(12,80,f); return A_+(B_-A_)*u
def height(P): return P[2]+(HB-P[2])*(YW-P[1])/(0-P[1])      # top of Bob's shadow on the card
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); wh=K.mat('card',(.80,.77,.72),rough=.9); wd=K.wood('foot',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5)
    K.box('whitecard',(5.7,.06,5.0),(.75,YW+.03,2.5),wh,.01); K.box('cardfoot',(2.4,.6,.14),(.75,YW+.32,.07),wd,.02)
    d=lambda f:np.linalg.norm(np.array([.4,YW,1.5])-pos(shot,f)); torch(K,'torch',lambda f:pos(shot,f),lambda f:58*d(f)**2,AIM,cone=78)      # turned down as it comes closer, so the card stays equally bright
def faces(G,shot): watch(G,dict(H=60,E=40,T=70)[shot],shot!='H')
if __name__=='__main__': print('shadow top',[round(height(pos('T',f)),2) for f in(1,46,80)],'Bob',HB,'times',[round(height(pos('T',f))/HB,1) for f in(1,80)],'Luna',round(HB*(YW+4.5)/(1.15+4.5),2),round(HB*(YW+1.05)/(1.15+1.05),2))
