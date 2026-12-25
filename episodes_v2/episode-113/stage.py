"""Ep 113: a china teapot in a tilting stand. Tipped a little, the tea creeps out slowly, turns round the lip, runs back under the spout and drips off the belly. Tipped more, it shoots clear and lands in the glass. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight,glassware,liquid
from scipy.interpolate import CubicSpline
BOOKS=[]; DESK_Z=0.; TOP=0.; N=310; G=245.; PV=np.array([-.55,0.,3.05]); T1,T2=40.,55.; CX,CR,CH=1.86,.52,1.15; TR=.12      # pivot; the two tilts; glass; tray top
S1=(22,58); S2=(176,206); V2=11.5      # tipping times; speed of the quick stream (units/s)
tilt=lambda f:math.radians(T1*sm(*S1,f)-T1*sm(150,172,f)+T2*sm(*S2,f))
def rot(P,a): P=np.asarray(P,float); c,s=math.cos(a),math.sin(a); return np.stack([P[...,0]*c+P[...,2]*s,P[...,1],-P[...,0]*s+P[...,2]*c],-1)
# pot, seen from the side: body outline (radius, height about the pivot) and the spout's middle line
BP=[(.0,-.66),(.42,-.66),(.50,-.62),(.70,-.42),(.80,-.10),(.76,.20),(.58,.44),(.40,.54),(.36,.57)]
_q=np.array(BP[2:]); _u=np.r_[0,np.cumsum(np.hypot(*np.diff(_q,axis=0).T))]; _b=CubicSpline(_u,_q); BODY=np.r_[np.array(BP[:2]),_b(np.linspace(0,_u[-1],50))]
SP=CubicSpline([0,.35,.7,1.],np.array([(.60,-.22),(.93,-.12),(1.14,.20),(1.42,.52)]),bc_type='natural'); SR=lambda s:.20-.115*s**.8      # spout middle and outer radius
def under():      # the way of the clinging tea, in the pot's own frame: from inside the lip, round it, under the spout, down the belly
    s=np.linspace(1,.12,40); P=SP(s); D=SP(s,1); D/=np.linalg.norm(D,axis=1)[:,None]; n=np.c_[D[:,1],-D[:,0]]; lo=P+n*(SR(s)[:,None]+.012); tip,d,nn=P[0],D[0],n[0]; r=SR(1.); a=np.linspace(0,np.pi,9)[1:-1]; w=.03; c=tip+nn*(r-.018)
    A=[tip-d*.25+nn*(r-.055),tip-d*.05+nn*(r-.052)]+[c+d*(.030*math.sin(q))+nn*(-.030*math.cos(q)) for q in a]; back=BODY[(BODY[:,1]<-.24)][::-1]; lowest=rot(np.c_[BODY[:,0],0*BODY[:,0],BODY[:,1]],math.radians(T1)); z=lowest[:,2]; k=int(np.argmin(z)); b=BODY[k:][BODY[k:,1]<-.30][::-1]*1.012
    return np.r_[np.array(A),lo,b]
UP=under(); _c=np.r_[0,np.cumsum(np.hypot(*np.diff(UP,axis=0).T))]; UL=_c[-1]; way=lambda s:np.stack([np.interp(s,_c,UP[:,0]),np.interp(s,_c,UP[:,1])],-1)
DRIP=(118,150)      # the front has reached the bottom; the pot is tipped back
front=lambda f:UL*min(1,max(0,(f-S1[1]+6)/(DRIP[0]-S1[1]+6)))**.85
who=dict(Bob=('ep005:K',(-2.25,-1.9,0,-40),0),Luna=('ep009:U',(1.05,-2.35,0,-170),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.2),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); from mathutils import Matrix as M; TT=range(K.F0,K.F0+K.T); ch=K.mat('china',(.90,.90,.88),rough=.10,coat=.7,sss=.15,sssr=(.08,.08,.08)); bl=K.mat('blueg',(.03,.10,.42),rough=.12,coat=.7); te=K.mat('tea',(.62,.17,.015),rough=0,trans=.95,ior=1.333); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); wz=K.wood('postz',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); wx=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45)
    K.box('tray',(4.9,2.9,TR),(.25,.10,TR/2),ch,.05); K.box('post',(.24,.24,3.5),(PV[0],1.22,TR+1.75),wz,.03); K.box('foot',(.9,.40,.10),(PV[0],1.22,TR+.05),wx,.02)
    pot=[]; add=lambda o:(pot.append(o),o)[1]
    B=[tuple(q) for q in BODY]; add(K.lathe('body',tight(B+[(.33,.57),(.33,.52),(.52,.40),(.70,.18),(.74,-.10),(.64,-.38),(.40,-.58),(0,-.60)]),ch,PV,128)); add(K.lathe('foot2',tight([(.36,-.64),(.40,-.72),(.45,-.72),(.46,-.64)]),ch,PV,96))
    f_=lambda z:float(np.interp(z,BODY[2:,1],BODY[2:,0])); [add(K.lathe(f'line{i}',[(f_(z)+.0025,z) for z in np.linspace(z0,z1,6)],bl,PV,128)) for i,(z0,z1) in enumerate(((.17,.21),(.235,.25)))]
    add(K.lathe('lid',tight([(.0,.70),(.06,.70),(.20,.665),(.33,.60),(.365,.575),(.33,.56),(0,.56)]),ch,PV,96)); add(K.lathe('knob',[(0,.69),(.05,.70),(.05,.73)]+[(.085*math.cos(a),.80+.085*math.sin(a)) for a in np.linspace(-.9,1.57,16)],bl,PV,48))
    s=np.linspace(0,1,48); k=48; an=np.linspace(0,2*np.pi,k,endpoint=False); P=SP(s); D=SP(s,1); D/=np.linalg.norm(D,axis=1)[:,None]; n=np.c_[-D[:,1],D[:,0]]; r=SR(s); L=[]
    ring=lambda c,nn,q:np.stack([c[0]+q*np.cos(an)*nn[0],q*np.sin(an),c[1]+q*np.cos(an)*nn[1]],1)
    for i in range(48): L.append(ring(P[i],n[i],r[i]))
    for q in np.linspace(0,np.pi,7)[1:-1]: L.append(ring(P[-1]+D[-1]*.018*math.sin(q),n[-1],r[-1]-.018+.018*math.cos(q)))
    for i in range(47,20,-1): L.append(ring(P[i],n[i],r[i]-.036))
    V=np.concatenate(L); o=add(K.mesh('spout',V,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(L)-1) for j in range(k)],ch)); o.location=PV; o=add(K.tube('sline',[tuple(ring(P[43],n[43],r[43]+.0015)[j%k]) for j in range(k+1)],.010,bl,8)); o.location=PV
    h=CubicSpline(np.linspace(0,1,5),[(-.66,0,.32),(-1.05,0,.46),(-1.28,0,.10),(-1.10,0,-.30),(-.70,0,-.36)])(np.linspace(0,1,50)); o=add(K.tube('handle',h,.070,ch,16)); o.location=PV
    c=add(K.lathe('cradle',[(.83+.028*math.cos(a),-.02+.028*math.sin(a)) for a in np.linspace(0,2*math.pi,17)],br,PV,128)); q=add(K.cyl('pin',.045,.42,(0,0,0),br,(math.pi/2,0,0),.01)); q.data.transform(M.Rotation(math.pi/2,4,'X')); q.rotation_euler=(0,0,0); q.data.transform(M.Translation((0,1.03,-.02))); q.location=PV
    for f in TT:
        for o in pot: o.rotation_euler=(0,tilt(f),0); o.keyframe_insert('rotation_euler',frame=f)
    # tea level seen just inside the lip while pouring
    # the clinging tea
    m=90; kk=16; a_=np.linspace(0,2*np.pi,kk,endpoint=False); fr=[]
    for f in TT:
        F=front(f); on=F>.05 and f<DRIP[1]+16; w0=(1-sm(DRIP[1]-6,DRIP[1]+14,f)); q=np.linspace(0,max(F,.06),m); C=way(q); D=np.gradient(C,axis=0); D/=np.linalg.norm(D,axis=1)[:,None]+1e-9; N_=np.c_[-D[:,1],D[:,0]]; e=np.sqrt(np.clip((F-q)/.07,0,1)); fat=1+.45*np.exp(-((F-q-.07)/.07)**2)+.10*np.sin(q*9-f*.55); W=.062*fat*e*(.35+.65*w0)+.0005; H=.026*fat*e*w0+.0005
        P3=np.concatenate([np.stack([np.full(kk,0.)+C[i,0]+H[i]*np.cos(a_)*N_[i,0],W[i]*np.sin(a_)+.012*math.sin(q[i]*5),C[i,1]+H[i]*np.cos(a_)*N_[i,1]],1) for i in range(m)]); P3=rot(P3,tilt(f))+PV; fr.append(P3 if on else P3*0+[PV[0],0,-2.])
    Fk=[(i*kk+j,i*kk+(j+1)%kk,(i+1)*kk+(j+1)%kk,(i+1)*kk+j) for i in range(m-1) for j in range(kk)]+[tuple(range(kk))[::-1],tuple((m-1)*kk+j for j in range(kk))]
    o=K.mesh('cling',fr[0],Fk,te); K.anim(o,fr); o.visible_shadow=False
    # drops from the lowest point of the pot, and their puddle
    E=rot([UP[-1,0],0,UP[-1,1]],math.radians(T1))+PV; th=np.linspace(0,np.pi,12); U=np.array([(math.sin(x)*math.cos(y),math.sin(x)*math.sin(y),math.cos(x)) for x in th for y in a_]); nd=9; fr=[]; per=5.
    for f in TT:
        V=[]
        for j in range(nd):
            u=(f-DRIP[0])-per*(j if True else 0); u=u%(per*nd) if u>=0 else -1; t0=f-u; ok=u>=0 and DRIP[0]<=t0<=DRIP[1]+4; t_=max(0,u-3)/30; z=E[2]-.05-.5*G*t_*t_; grow=min(1,(u+1)/4); rr=.062*grow; ok=ok and z>TR+.03; st_=1.25 if t_==0 else 1+.25*math.sin(u*1.7); V.append(U*[rr/st_**.5,rr/st_**.5,rr*st_]+[E[0],0,z] if ok else U*.0005+[E[0],0,-1.])
        fr.append(np.concatenate(V))
    o=K.mesh('drips',fr[0],[(j*192+x*16+y,j*192+(x+1)*16+y,j*192+(x+1)*16+(y+1)%16,j*192+x*16+(y+1)%16) for j in range(nd) for x in range(11) for y in range(16)],te); K.anim(o,fr); o.visible_shadow=False
    na,nr=96,16; al=np.linspace(0,2*np.pi,na,endpoint=False); R0=1+.10*np.sin(2*al+1)+.07*np.sin(3*al)+.04*np.sin(7*al+2); rr=np.linspace(0,1,nr)[1:]; fr=[]
    for f in TT:
        k_=.80*math.sqrt(min(1,max(0,(f-DRIP[0]-5)/45))); hh=.055*min(1,k_*6); V=[(E[0],0,TR+.001+hh)]
        for e in rr: rp=max(.002,k_)*R0*e*(1+.0*e); V+=np.c_[E[0]+rp*np.cos(al)*1.15,rp*np.sin(al)*.8,TR+.001+hh*np.sqrt(np.maximum(0,1-e**4))+.006*k_*np.sin(20*rp-f*1.1)*(1-e)*(DRIP[0]<f<DRIP[1]+20)].tolist()
        V=np.array(V); V[:,2]-=0 if k_>.01 else .3; fr.append(V)
    o=K.mesh('puddle',fr[0],[(0,1+j,1+(j+1)%na) for j in range(na)]+[(1+i*na+j,1+(i+1)*na+j,1+(i+1)*na+(j+1)%na,1+i*na+(j+1)%na) for i in range(nr-2) for j in range(na)],te); K.anim(o,fr); o.visible_shadow=False
    # the quick stream and the glass
    glassware(K,'cup',(CX,0,TR),CR,CH,floor=.10); on2=S2[1]-8; vol=.62; lev=lambda f:max(0.,vol*sm(on2+8,296,f)*.95); liquid(K,'cupt',(CX,0,TR),CR,CH,lev,te,floor=.10,wave=lambda f,r,a:.016*math.sin(13*r-f*1.3)*math.exp(-r*3)*(on2+8<f<300)); m=70; fr=[]
    for f in TT:
        a0=tilt(f); q=1.-.10; c0=rot([SP(1.)[0],0,SP(1.)[1]],a0)+PV; d=rot([SP(1.,1)[0],0,SP(1.,1)[1]],a0); d/=np.linalg.norm(d); nn=np.array([d[2],0,-d[0]]); c0=c0+nn*(SR(1.)-.066)-d*.12; run=max(0,f-on2)/30; vz,vx=V2*d[2],V2*d[0]; zt=TR+.10+lev(f)-.02; h=c0[2]-zt; Tm=(vz+math.sqrt(vz*vz+2*G*h))/G; te_=min(Tm,run); s_=np.linspace(0,1,m)*te_; C=np.c_[c0[0]+vx*s_,.010*(s_/Tm)*np.sin(40*s_/Tm-f*1.7),c0[2]+vz*s_-.5*G*s_**2]; D=np.gradient(C,axis=0); D/=np.linalg.norm(D,axis=1)[:,None]+1e-9; y_=np.array([0,1.,0]); w=np.cross(D,y_); v=np.sqrt(vx*vx+(vz-G*s_)**2); r=.047*np.sqrt(V2/v)*(1+.10*(s_/Tm)*np.sin(np.arange(m)*.9-f*2.2)); on=run>0; r=r if on else r*0+.0005
        fr.append(np.concatenate([C[i]+r[i]*(np.outer(np.cos(a_),w[i])+np.outer(np.sin(a_),y_)) for i in range(m)]) if on else np.tile(U[:kk]*.0005+[CX,0,.02],(m,1)))
    o=K.mesh('stream',fr[0],Fk,te); K.anim(o,fr); o.visible_shadow=False
def faces(G_,shot): watch(G_,110,True)
if __name__=='__main__':
    for T in(T1,T2): a=math.radians(T); t=rot([SP(1.)[0],0,SP(1.)[1]],a)+PV; d=rot([SP(1.,1)[0],0,SP(1.,1)[1]],a); print('tilt',T,'lip at',t.round(2),'pointing',round(math.degrees(math.atan2(d[2],d[0]))),'deg')
    e=rot([UP[-1,0],0,UP[-1,1]],math.radians(T1))+PV; print('way under the pot',round(UL,2),'drips from',e.round(2)); a=math.radians(T2); t=rot([SP(1.)[0],0,SP(1.)[1]],a)+PV; dr=math.atan2(*(rot([SP(1.,1)[0],0,SP(1.,1)[1]],a)[[2,0]])); 
    vz,vx=V2*math.sin(dr),V2*math.cos(dr); h=t[2]-CH; tt=(vz+math.sqrt(vz*vz+2*G*h))/G; print('quick stream crosses the rim at x',round(t[0]+vx*tt,2),'glass',CX-CR,CX+CR)
