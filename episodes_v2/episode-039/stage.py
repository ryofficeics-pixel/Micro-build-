"""Ep 39: a coin under a glass vanishes when water is poured in. Nothing is hidden: the picture is traced ray by ray through glass, water and the thin air gap under the glass. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,glassware,liquid,watch,Pour,coin
BOOKS=[]; DESK_Z=0.; TOP=0.; RJ,HJ=1.0,3.0; HC=.055; RC=.36; P=Pour(9.5,2.,0,82,2.3)
who=dict(Bob=('ep005:K',(-1.80,-1.15,0,-45),0),Luna=('ep009:U',(1.85,-1.15,0,-150),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.6),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('T',130))}      # H full, T pour
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); wt=K.mat('water',(.86,.95,.98),rough=0,trans=1,ior=1.333); glassware(K,'jar',(0,0,HC),RJ,HJ)
    liquid(K,'waterJ',(0,0,HC),RJ,HJ,P.level if shot=='T' else lambda f:P.LV,wt,wave=P.wave if shot=='T' else None)
    if shot=='T': P.stream(K,'stream',wt,.14+HC)
    coin(K,'coin',RC,HC,K.mat('gold',(.86,.60,.22),rough=.24,metal=1),(0,0,0),.4)
def faces(G,shot): watch(G,dict(H=60,T=50)[shot],shot!='H')
if __name__=='__main__': print('arrives',P.ta,P.tb,'critical angle water-air',round(math.degrees(math.asin(1/1.333)),1))
