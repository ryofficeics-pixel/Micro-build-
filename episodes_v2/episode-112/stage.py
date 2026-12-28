"""Ep 112: two equal bottles hang upside down, full of water, corked. The right one gets a swirl. Both corks are pulled: the left one glugs, water and air taking turns; in the right one a whirlpool opens a tunnel for the air, and it is empty in half the time. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight,tank,pool
BOOKS=[]; DESK_Z=0.; TOP=0.; N=362; G=245.; REL=92; XL,XR_=-1.15,1.15; ZN=1.62; RB,RNK=.66,.165; HB=2.75; L0=2.35; WT=.34; TR,TL=4.7,9.6      # corks out; places; height of the mouths; bottle, neck; length; water height over the mouth; tray water; seconds to empty
def wall(z):      # inside radius at height z over the mouth
    z=np.asarray(z,float); u=np.clip((z-.42)/.62,0,1); return RNK+(RB-RNK)*(u*u*(3-2*u))
zz=np.linspace(0,HB,600); VV=np.r_[0,np.cumsum(np.pi*wall((zz[1:]+zz[:-1])/2)**2*np.diff(zz))]; V0=float(np.interp(L0,zz,VV)); lvl=lambda v:float(np.interp(v,VV,zz))
GL=11.      # frames between two glugs
def level(nm,f):
    t=max(0,f-REL)/30
    if nm=='R': v=V0*max(0,1-t/TR); return lvl(v)
    n=max(0,f-REL)/GL; k=math.floor(n); u=n-k; w=k+min(1,u/.55)**1.3; return lvl(V0*max(0,1-w*GL/30/TL))
def core(f): return sm(6,REL+22,f)      # how far the whirlpool reaches down, 0..1
who=dict(Bob=('ep005:K',(-1.95,-2.35,0,-30),0),Luna=('ep009:U',(2.00,-2.45,0,-155),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
OM=.55      # swirl: turn of its ripples per frame
def set_(G_):
    K=Kit(G_); K.park(); TT=range(K.F0,K.F0+K.T); wz=K.wood('postz',(.18,.09,.04),(.38,.21,.10),axis=2,rough=.45); wx=K.wood('postw',(.18,.09,.04),(.38,.21,.10),axis=0,rough=.45); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); wa=K.mat('water',(.66,.88,.97),rough=0,trans=1,ior=1.333); ck=K.mat('cork',(.52,.33,.17),rough=.85,noise=(30.,(.36,.21,.10),5.)); bu=K.mat('bubble',(.98,.99,1.),rough=0,trans=1,ior=.75)
    tank(K,'tray',2.55,1.05,.80,wall=.05,floor=.08); hits=lambda f:[(XL,min(1,max(0,(f-REL-5)/6))),(XR_,min(1,max(0,(f-REL-5)/6))*(level('R',f)>.02))]
    pool(K,'trayw',2.55,1.05,lambda f:WT+(2*V0-np.interp(level('L',f),zz,VV)-np.interp(level('R',f),zz,VV))/(4*2.55*1.05),wa,floor=.08,rings=30,wave=lambda f,x,y:sum(.020*k*math.sin(10*math.hypot(x-c,y)-1.2*f)*math.exp(-1.3*math.hypot(x-c,y)) for c,k in hits(f)))
    zg=np.r_[0,np.linspace(.03,HB-.30,60)]; o_=[(float(wall(z))+.045+.03*(z<.10)*(z>0),z) for z in zg]; q=np.linspace(0,math.pi/2,16)[1:]; o_+=[((RB+.045-.28)+.28*math.cos(a) if a<1.57 else RB-.24,HB-.30+.30*math.sin(a)) for a in q]+[(0,HB)]; i_=[(0,HB-.05)]+[(RB-.26+.26*math.cos(a) if a<1.57 else RB-.26,HB-.31+.26*math.sin(a)) for a in q[::-1]]+[(float(wall(z)),z) for z in zg[::-1]]
    for nm,x in(('L',XL),('R',XR_)):
        g=K.lathe('bottle'+nm,tight(o_+i_+[o_[0]]),K.mat('bglass',(.985,.99,.985),rough=0,trans=1,ior=1.46),(x,0,ZN),96); g.visible_shadow=False
        K.lathe('ring'+nm,tight([(RB+.05,1.10),(RB+.15,1.10),(RB+.15,1.22),(RB+.05,1.22),(RB+.05,1.10)]),br,(x,0,ZN),96); K.box('arm'+nm,(.16,.62,.105),(x,RB+.42,ZN+1.16),br,.02)
        if nm=='R':      # it is swung round in small circles before the corks go
            for f in TT: k=.045*sm(-30,-15,f)*(1-sm(20,34,f)); g.location=(x+k*math.cos(f*.42),k*math.sin(f*.42),ZN); g.keyframe_insert('location',frame=f)
    for s in(-1,1): K.box(f'post{s}',(.24,.24,3.3),(s*2.35,1.42,1.65),wz,.03)
    K.box('beam',(4.95,.24,.24),(0,1.42,ZN+1.16),wx,.03)
    na,n1,n2=96,46,46; an=np.linspace(0,2*np.pi,na,endpoint=False); ca,sa=np.cos(an),np.sin(an); Fq=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(n1+n2-1) for j in range(na)]+[tuple(range(na))[::-1]]
    def body(nm,f):
        L=level(nm,f); 
        if L<.02: return np.c_[np.tile(ca*.001,n1+n2),np.tile(sa*.001,n1+n2),np.full(na*(n1+n2),-1.5)]
        V=[]; z1=np.linspace(0,1,n1)**.8*L
        for z in z1: r=float(wall(z))+.003; V.append(np.c_[r*ca,r*sa,np.full(na,z)])
        R=float(wall(L))+.003; c=core(f) if nm=='R' else 0.; D=c*L if nm=='R' else 0.; s=np.linspace(0,1,n2+1)[1:]
        for q_ in s:
            if nm=='R' and D>.02:
                z=L-D*q_**2.2; aa=D/123.; r=1/math.sqrt(max(1e-9,(L-z)/aa+1/R**2)); r=min(r,.74*float(wall(z)))*(1 if c>.995 else (1-q_**5)**.5+.002); rp=r*(1+.07*min(1,q_*4)*np.sin(3*an+7*z-OM*3*f*.5)+.04*np.sin(2*an-5*z-OM*2*f*.5)); V.append(np.c_[rp*ca,rp*sa,np.full(na,z)])
            else:
                r=R*(1-q_)+1e-3; u=max(0,f-REL)/GL; k=max(0.,1-(u%1)*1.1)*(f>REL)*.055; z=L+k*np.sin(5.5*r*ca/R+f*.7)*(r/R)+k*.6*np.sin(4*r*sa/R-f*.5)*(r/R); V.append(np.c_[r*ca,r*sa,np.full(na,1.)*z])
        return np.concatenate(V)
    for nm,x in(('L',XL),('R',XR_)):
        fr=[]
        for f in TT:
            v=body(nm,f)+[x,0,ZN]
            if nm=='R': k=.045*sm(-30,-15,f)*(1-sm(20,34,f)); v+=[k*math.cos(f*.42),k*math.sin(f*.42),0]
            fr.append(v)
        o=K.mesh('wat'+nm,fr[0],Fq,wa); K.anim(o,fr); o.visible_shadow=False
    # glug bubbles: one enters per beat, squeezes up the neck, swells and wobbles to the top
    th=np.linspace(0,np.pi,20); be=np.linspace(0,2*np.pi,32,endpoint=False); U=np.array([(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)) for a in th for b in be]); Fb=[(i*32+j,(i+1)*32+j,(i+1)*32+(j+1)%32,i*32+(j+1)%32) for i in range(19) for j in range(32)]
    for m in range(3):
        fr=[]
        for f in TT:
            n=(f-REL)/GL; k=math.floor(n) if n>=0 else -1; k-=(k-m)%3; u=(n-k)*GL if k>=0 else -1; L=level('L',f); z=.10+.028*max(0,u)+.0034*max(0,u)**2; vis=k>=0 and z<L-.02 and u>=0
            if not vis: fr.append(U*.0005+[XL,0,ZN-1.2]); continue
            r=min(.125+.012*u,.30,float(wall(z))*.86); g=np.random.default_rng(k); sq=1+.18*math.sin(u*1.3+k); fl=.62+.5*max(0,1-u/5); V=U*[r*sq,r/sq**.5,r*fl]; V[:,2]=np.where(U[:,2]<0,V[:,2]*.55,V[:,2]); V[:,2]=np.minimum(V[:,2],L-z-.01); w=.16*min(1,z/1.1); fr.append(V+[XL+w*math.sin(u*.45+g.uniform(0,6)),w*math.cos(u*.45+g.uniform(0,6))*.7,ZN+z])
        o=K.mesh(f'glug{m}',fr[0],Fb,bu); K.anim(o,fr); o.visible_shadow=False
    # what runs out
    k=48; m=70; b_=np.linspace(0,2*np.pi,k,endpoint=False)
    for nm,x in(('L',XL),('R',XR_)):
        fr=[]
        for f in TT:
            H=ZN-WT+.03; s=np.linspace(0,1,m); L=level(nm,f); fall=min(1.,max(0,(f-REL)/30)**2*.5*G/H+.02*(f>REL)); on=f>REL and L>.02; V=[]
            tail=0 if L>.02 else 1
            for q_ in s:
                d=H*q_*fall; v=math.sqrt(1+d*2*G/45**2*4); 
                if nm=='L': pu=.5+.5*math.cos(2*math.pi*((f-REL)/GL-.30-q_*.22)); r=RNK*(.42+.52*pu)/v**.5*np.ones(k)*(1+.10*np.sin(2*b_+9*q_-f*.9)+.07*np.sin(3*b_-14*q_+f*1.3))
                else: r=RNK*(.97+.18*q_)/v**.35*(1+(.10+.10*q_)*np.sin(3*b_+11*q_-f*OM*1.5)+.05*np.sin(5*b_+15*q_-f*1.1))
                if not on: r=r*0+.0005
                V.append(np.c_[x+r*np.cos(b_),r*np.sin(b_),np.full(k,ZN+.02-d if on else .02)])
            fr.append(np.concatenate(V))
        o=K.mesh('run'+nm,fr[0],[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(m-1) for j in range(k)]+[tuple(range(k)),tuple((m-1)*k+j for j in range(k))[::-1]],wa); K.anim(o,fr); o.visible_shadow=False
    # corks drop into the tray and float off
    for s,x in((-1,XL),(1,XR_)):
        c=K.cyl(f'cork{s}',.155,.34,(0,0,0),ck,bev=.03)
        for f in TT:
            t=max(0,f-REL+3)/30; z=max(ZN-.03-.5*G*t*t,WT-.02+.05*math.sin(f*.35+s)*math.exp(-max(0,t-.1)/2)); u=sm(REL+2,REL+70,f); c.location=(x+s*.62*u,-.50*u-.10*sm(REL-2,REL+2,f),z+.05*u); c.rotation_euler=(1.45*sm(REL,REL+14,f),0,s*.8*u); c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_euler',frame=f)
def faces(G_,shot): watch(G_,REL+10,True)
if __name__=='__main__': print('water in one bottle, ml',round(V0*64),[(f,round(level('L',f),2),round(level('R',f),2)) for f in(40,60,90,120,150,180,200,240,300)])
