"""Ep 181: a tube of sand and a tube of water with equal contents run out through holes: the water ever slower, the sand at one steady pace. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware,liquid,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=600; REL=140; T_=330.; XS,XW=-.95,.95; R,HC,HT,LV=.50,.42,2.35,2.05; SP=.055; ZO=1.92; JR,JH=.78,1.25; TA=math.tan(math.radians(33)); ZJ=.02      # opened; running time; places; tube, funnel, height, first level; hole; height of the holes; jars; slope of sand
def wall(z): return SP+(R-SP)*np.clip(np.asarray(z,float)/HC,0,1)
zz=np.linspace(0,HT,2400); vv=np.r_[0,np.cumsum(math.pi*wall(zz[:-1])**2*np.diff(zz))]; V0=float(np.interp(LV,zz,vv))
def part(f,sand):
    """share of the contents still in the tube"""
    q=min(1.,max(0.,(f-REL)/T_)); return 1-q if sand else (1-q)**2
def left(f,sand): return float(np.interp(V0*part(f,sand),vv,zz))
def got(f,sand): return V0*(1-part(max(f-6,0),sand))/(math.pi*(JR-.05)**2)          # depth in the jar (six frames to fall)
who=dict(Bob=('ep005:K',(-2.55,-1.55,0,-32),0),Luna=('ep009:U',(2.55,-1.55,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wd=K.wood('base',axis=0); wz=K.wood('postw',axis=2); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); sd=K.mat('sand',(.74,.55,.31),rough=.82,noise=(42.,(.56,.39,.20),8.),bump=(105.,.6)); wa=K.mat('water',(.12,.52,.95),rough=0,trans=1,ior=1.33); gl=K.mat('hglass',(.985,.99,.985),rough=0,trans=1,ior=1.46); red=K.mat('redm',(.72,.03,.02),rough=.3,coat=.4); n=72; an=np.linspace(0,2*np.pi,n,endpoint=False)
    for tag,x,sand in(('s',XS,True),('w',XW,False)):
        w=.035; g=K.lathe('tube'+tag,tight([(SP,-.05),(SP+w,-.05),(SP+w+.004,0),(R+w,HC-.01),(R+w,HT),(R,HT),(R,HC),(SP,0),(SP,-.05)]),gl,(x,0,ZO),96); g.visible_shadow=False
        for i in range(5): K.lathe(f'mk{tag}{i}',[(R+w+.001,-.008),(R+w+.006,-.008),(R+w+.006,.008),(R+w+.001,.008),(R+w+.001,-.008)],red,(x,0,ZO+HC+(LV-HC)*i/4),96)
        for i,z in enumerate((HC+.12,HT-.25)):
            K.lathe(f'ring{tag}{i}',tight([(R+w+.004,-.04),(R+w+.06,-.04),(R+w+.06,.04),(R+w+.004,.04),(R+w+.004,-.04)]),br,(x,0,ZO+z),96); K.box(f'arm{tag}{i}',(.09,1.05-R-w-.04,.07),(x,(1.05+R+w+.04)/2,ZO+z),br,.015)
        K.box('post'+tag,(.20,.20,ZO+HT),(x*1.62,1.22,(ZO+HT)/2+.08),wz,.02)
        gt=K.box('gate'+tag,(.36,.16,.022),(0,0,0),red,.006); K.key(gt,lambda f,x=x:((x-.02-.26*sm(REL-4,REL,f),0,ZO-.064),(0,0,0)))
        # contents of the tube
        k1,k2=30,14; fr=[]
        for f in TT:
            Lq=left(f,sand); V=[]
            if part(f,sand)<.0004: fr.append(np.zeros(((k1+k2)*n,3))+[x,0,-1.]); continue
            Rt=float(wall(Lq)); dip=(min(.55*Rt,Lq*.8)*sm(REL,REL+20,f) if sand else 0.); top=Lq+dip*.33; off=.002 if sand else -.003
            for z in np.linspace(-.045 if not sand else -.02,top,k1): r=float(wall(z))-off; V.append(np.c_[x+r*np.cos(an),r*np.sin(an),np.full(n,ZO+z)])
            r1=float(wall(top))-off
            for u in np.linspace(0,1,k2+1)[1:]:
                r=r1*(1-u)+.0015; h=-dip*u if sand else .004*math.sin(9*r-.2*f)*(1-u); V.append(np.c_[x+r*np.cos(an),r*np.sin(an),np.full(n,ZO+top+h)])
            fr.append(np.concatenate(V))
        o=K.mesh('in'+tag,fr[0],[(p*n+j,p*n+(j+1)%n,(p+1)*n+(j+1)%n,(p+1)*n+j) for p in range(k1+k2-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((k1+k2-1)*n+j for j in range(n))],sd if sand else wa); K.anim(o,fr)
        # jar and what has arrived in it
        glassware(K,'jar'+tag,(x,0,ZJ),JR,JH)
        if not sand: liquid(K,'liq',(x,0,ZJ),JR,JH,lambda f:got(f,False),wa,wave=lambda f,r,a:.018*math.exp(-3*r)*math.sin(14*r-.8*f)*min(1,2.2*math.sqrt(part(f,False)))*sm(REL+6,REL+14,f)*(part(f,False)>.0004))
        else:
            ri=JR-.052; m=40; fr=[]
            for f in TT:
                h=got(f,True); vol=h*math.pi*ri*ri; rp=(3*vol/(math.pi*TA))**(1/3)      # a cone, until its foot reaches the glass; then its foot climbs
                rr=np.linspace(1,0,m)*ri; H=(TA*np.maximum(0,rp-rr) if rp<ri else h-TA*ri/3+TA*(ri-rr)); H=H-TA*.10*np.exp(-(rr/.10)**2)*(vol>.02); V=[np.c_[x+ri*np.cos(an),ri*np.sin(an),np.full(n,ZJ+.143)]]+[np.c_[x+max(r,.001)*np.cos(an),max(r,.001)*np.sin(an),ZJ+.146+max(0,q)*(1+.004*np.sin(5*an+40*r+f*.12)*(r<ri*.97))+np.zeros(n)] for r,q in zip(rr,H)]; V=np.concatenate(V); fr.append(V if h>.0005 else V*[1,1,0]+[0,0,-1.])
            o=K.mesh('pile',fr[0],[(p*n+j,p*n+(j+1)%n,(p+1)*n+(j+1)%n,(p+1)*n+j) for p in range(m) for j in range(n)]+[tuple(range(n))[::-1],tuple(m*n+j for j in range(n))],sd); K.anim(o,fr)
        # falling stream
        q=np.linspace(0,1,40); a8=np.linspace(0,2*np.pi,16,endpoint=False); fr=[]
        for f in TT:
            on=REL<f<REL+T_-1; bot=ZJ+.14+(got(f,sand)+(.18 if sand and got(f,True)>.12 else .05 if sand else -.01)); hz=ZO-.05-bot; fall=min(1,((f-REL)/30)**2*.5*245/hz) if on else 0; v=1. if sand else max(.25,math.sqrt(part(f,sand))); r=(SP*.80*(1-.38*q**.6) if sand else SP*.94*(1+q*hz*3.2/v**2)**-.25)*(1 if on else .001)
            z=ZO-.045-hz*fall*q; fr.append(np.concatenate([np.c_[x+r[i]*np.cos(a8)*(1+(.10*np.sin(3*a8+1.7*i-2.1*f) if sand else .03*np.sin(.9*i-1.3*f))),r[i]*np.sin(a8)*(1+(.10*np.cos(4*a8-1.3*i+2.7*f) if sand else 0)),np.full(16,z[i] if on else -1.)] for i in range(40)]))
        o=K.mesh('stream'+tag,fr[0],[(i*16+j,i*16+(j+1)%16,(i+1)*16+(j+1)%16,(i+1)*16+j) for i in range(39) for j in range(16)]+[tuple(range(16))[::-1],tuple(39*16+j for j in range(16))],sd if sand else wa); K.anim(o,fr)
    K.box('card',(3.5,.05,2.95),(0,1.06,ZO+1.30),K.mat('cardm',(.80,.78,.72),rough=.85),.015)
    K.box('foot',(3.7,1.0,.12),(0,1.35,.06),wd,.02)
def faces(G,shot): watch(G,REL+30,True)
if __name__=='__main__': print(round(V0,2),[(f,round(left(f,1),2),round(left(f,0),2),round(got(f,1),2)) for f in(140,180,230,250,300,345,400,450,469)])
