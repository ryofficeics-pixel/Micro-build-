"""Ep 44: five equal glasses, five water levels, one tune. Levels are solved so that each glass really has its note: (f0/f)^2 = 1 + B (depth/height)^4. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,glassware,liquid,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; RJ,HJ=.52,1.95; XG=[-2.5,-1.25,0.,1.25,2.5]; F0=659.; NOTE=[659.,587.,523.,440.,392.]; B_=1.25/5*(1000*RJ*.04)/(2500*.0009)      # empty glass (E), the notes, water's share of the moving mass
LEV=[(((F0/n)**2-1)/B_)**.25 for n in NOTE]; COL=[None,(.98,.55,.42),(.99,.86,.40),(.50,.86,.52),(.42,.68,.95)]
TAPS=dict(H=[(74,0),(98,4)],S=[(58,0),(78,1),(98,2),(118,3),(138,4)],M=[(36,0),(50,1),(64,2),(78,1),(92,0),(106,0),(120,0)])
who=dict(Bob=('ep005:K',(-1.85,-1.25,0,-55),0),Luna=('ep009:U',(1.90,-1.20,0,-130),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.2),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',130),('S',170),('M',160))}
def tip(shot,f):
    """pencil tip: from glass to glass, touching the rim at each tap"""
    T=TAPS[shot]; T=[(T[0][0]-34,T[0][1])]+T+[(T[-1][0]+40,T[-1][1])]; f=min(max(f,T[0][0]),T[-1][0]); i=max(k for k in range(len(T)-1) if T[k][0]<=f); (a,g0),(b,g1)=T[i],T[i+1]; u=(f-a)/(b-a); off=.62 if i in(0,len(T)-2) else .34; s=math.sin(math.pi*u) if 0<i<len(T)-2 else (math.cos(u*math.pi/2) if i==0 else math.sin(u*math.pi/2)); x=XG[g0]+(XG[g1]-XG[g0])*sm(.12,.88,u); return np.array([x,-RJ-.045-off*s,HJ-.16+.10*s])
def set_(G):
    K=Kit(G); shot=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T)
    for i,x in enumerate(XG):
        glassware(K,f'glass{i}',(x,0,0),RJ,HJ,wall=.035,floor=.10)
        if LEV[i]<=0: continue
        tp=[t for t,g in TAPS[shot] if g==i]
        def wave(f,r,q,tp=tp): return sum(.011*math.exp(-(f-t)/16)*math.cos(2*q+.5*math.pi)*math.exp(-(RJ-r)*5)*math.cos(2.2*(f-t)+14*(RJ-r)) for t in tp if f>=t)
        liquid(K,f'water{i}',(x,0,0),RJ,HJ,lambda f,d=LEV[i]*(HJ-.10):d,K.mat(f'dye{i}',COL[i],rough=0,trans=1,ior=1.333),wall=.035,floor=.10,wave=wave)
    d=np.array([.16,-.30,1.]); d/=np.linalg.norm(d); q=K.V(d).to_track_quat('Z','Y'); ps=[K.lathe('pencilE',[(0,0),(.07,0),(.105,.03),(.11,.07),(.11,.22)],K.mat('rubber',(.62,.17,.16),rough=.8),(0,0,0),40),K.lathe('pencilF',[(.115,.20),(.12,.21),(.12,.27),(.112,.29),(.12,.31),(.12,.40),(.115,.41)],K.mat('ferrule',(.70,.66,.50),rough=.25,metal=1),(0,0,0),40),K.lathe('pencilB',[(.118,.40),(.118,16.)],K.mat('pencilbody',(.90,.50,.02),rough=.35,coat=.5),(0,0,0),6)]
    for f in TT:
        p=tip(shot,f)-np.array([0,.10,0])
        for o in ps: o.rotation_mode='QUATERNION'; o.rotation_quaternion=q; o.location=p; o.keyframe_insert('location',frame=f)
def faces(G,shot): watch(G,TAPS[shot][0][0],shot!='H')
if __name__=='__main__': print('B',round(B_,2),'levels',[round(l,2) for l in LEV])
