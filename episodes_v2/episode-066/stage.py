"""Ep 66: very clean water, colder than freezing and still liquid. One crumb of ice falls in, and ice feathers shoot through the whole glass in seconds. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,watch,glassware,liquid,clips
BOOKS=[]; DESK_Z=0.; TOP=0.; N=250; RG,HG=1.40,3.6; FLR=.14; LW=2.85; WZ=FLR+LW; REL=44; ZS=5.6
DT=6.; VT=3.2; FI=4.18*DT/334      # degrees below freezing; speed of the feather tips in cm per s at that cold; share of the water that can freeze before the rest is warmed to 0
who=dict(Bob=('ep005:K',(-2.10,-1.40,0,-50),0),Luna=('ep009:U',(2.20,-1.40,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn),H=dict(N=130,who=['Bob','Luna'],cast=who,bounce=bn)); G_=245/900
HIT=REL+math.sqrt(2*(ZS-.08-WZ)/G_); V=VT/4/30      # units per frame
def grow(seed=7):
    """six-sided ice trees from one point: tips run at V, side arms leave at 60 degrees and are slower; nothing passes the glass. Rows: start, direction, length, frame it starts, growth per frame, width, side vector"""
    g=np.random.default_rng(seed); O=[]; o=np.array([.05,-.05,WZ-.04]); rr=RG-.075; un=lambda v:v/np.linalg.norm(v)
    def reach(p,d):
        a=d[0]**2+d[1]**2; b=p[0]*d[0]+p[1]*d[1]; c=p[0]**2+p[1]**2-rr**2; t=(-b+math.sqrt(max(0,b*b-a*c)))/a if a>1e-9 else 9.; return min(t,(FLR+.03-p[2])/d[2] if d[2]<-1e-6 else (WZ-.02-p[2])/d[2] if d[2]>1e-6 else 9.)
    for i in range(58):
        k=(i+.5)/58; el=math.acos(1-k*.995); az=i*2.39996+g.normal(0,.1); d=un(np.array([math.sin(el)*math.cos(az),math.sin(el)*math.sin(az),-math.cos(el)])+g.normal(0,.05,3)); L=reach(o,d); q=un(np.cross(d,g.normal(size=3))); v=V*g.uniform(.86,1.06); O.append((o,d,L,HIT+1,v,.020,q))
        s=.12+.03*g.uniform()
        while s<L-.05:
            for sg in(-1,1):
                p=o+d*s; e=un(d*.5+sg*q*.866+g.normal(0,.05,3)); l=min(reach(p,e),.16+.42*(1-s/L)*g.uniform(.5,1.1)+.22*s/3*g.uniform(.3,1)); t0=HIT+1+s/v+1; w=np.cross(e,np.cross(d,q)); O.append((p,e,l,t0,v*.55,.013,un(w))); u=.09
                while u<l-.04:
                    for s2 in(-1,1): p2=p+e*u; e2=un(e*.5+s2*un(w)*.866+g.normal(0,.08,3)); O.append((p2,e2,max(.02,min(reach(p2,e2),(l-u)*.55*g.uniform(.5,1.1))),t0+u/(v*.55)+1,v*.35,.009,un(np.cross(e2,g.normal(size=3)))))
                    u+=.10*g.uniform(.8,1.3)
            s+=.125*g.uniform(.8,1.25)
    return [np.array(c,float) for c in zip(*O)]
ICE=grow(); DONE=float(np.percentile(ICE[3]+ICE[2]/ICE[4],99))
def set_(G):
    late=1000 if G['shot']=='H' else 0; HT,RL,DN=HIT+late,REL+late,DONE+late      # shot H: the crumb is not dropped yet, the water just stays liquid
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wt=K.mat('water',(.84,.95,.99),rough=0,trans=1,ior=1.333); rip=lambda f,r,q:(.022*math.exp(-(f-HT)/9)*math.sin(8*r-.6*(f-HT))*min(1,(f-HT)/3) if f>HT else 0.)
    glassware(K,'glass',(0,0,0),RG,HG); liquid(K,'water',(0,0,0),RG,HG,lambda f:LW+.012*min(1,max(0,(f-HT)/(DN-HT))),wt,wave=rip)
    p,d,L,t0,v,w,sd=ICE; t0=t0+late; fr=[]; m=len(L)
    for f in TT:
        l=np.clip((f-t0)*v,0,L); k=np.minimum(1,l/.05); e=d*l[:,None]; s=sd*(w*k)[:,None]; off=np.where(l<=1e-4,1,0)[:,None]; b=p*(1-off)+off*np.array([0,0,.06]); fr.append(np.stack([b-s*.5,b+s*.5,b+e*.7+s,b+e,b+e*.7-s],1).reshape(-1,3))
    im=K.mat('feathers',(.93,.97,1.),rough=.35,sss=.4,sssr=(.1,.1,.1),spec=.4); next(n for n in im.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Alpha'].default_value=.45; o=K.mesh('feathers',fr[0],[(5*i,5*i+1,5*i+2,5*i+3,5*i+4) for i in range(m)],im,False); K.anim(o,fr); o.visible_shadow=False
    # frost breath on the outside of the cold glass stays off: dry air. The crumb and its tweezers
    ic=K.mat('crumb',(.95,.98,1.),rough=.15,trans=.6,ior=1.31); c=K.box('crumb',(.13,.11,.12),(0,0,0),ic,.03,rot=(.3,.5,.2))
    for f in TT:
        z=ZS-.09 if f<RL else ZS-.09-.5*G_*(f-RL)**2; z=max(z,WZ-.045) if f<HT+3 else WZ-.045+rip(f,0,0); c.location=(.05,-.05,z); c.rotation_euler=(.3+.12*max(0,min(f,HT)-RL),.5,.2); c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_euler',frame=f)
    clips(K,'tw',(.05,-.05,ZS-.02),ZS+3.2,RL,.075)
def faces(G,shot): watch(G,int(HIT)+12+(1000 if shot=='H' else 0),True)
if __name__=='__main__': print('hit',round(HIT),'done',round(DONE),'pieces',len(ICE[2]),'frozen share %.1f %%'%(FI*100),'farthest',round(float((ICE[2][:58]).max()),2))
