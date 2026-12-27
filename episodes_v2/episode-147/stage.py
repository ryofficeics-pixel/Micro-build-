"""Ep 147: water runs from a brass tap into a glass bowl. A brass ring that just fits round the stream at the top is slid down: at the bottom there is a wide gap. Red beads ride in the water and spread apart. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware,liquid
BOOKS=[]; DESK_Z=0.; TOP=0.; N=460; REL=58; SLOW=8.; G_=245/(30*SLOW)**2; V0=9./(30*SLOW); R0=.235; ZS=4.05; RB,HB=1.12,1.15; SLIDE=(170,300)      # tap opens; gravity and starting speed per frame; stream radius at the spout (z ZS); bowl; frames in which the ring slides down
Q=math.pi*R0**2*V0; op=lambda f:sm(REL,REL+10,f)
LV0=.22; lv=lambda f:LV0+max(0,f-REL-34)*Q/(math.pi*(RB-.045)**2)
vel=lambda d:math.sqrt(V0*V0+2*G_*d); rad=lambda d:R0*math.sqrt(V0/vel(d)); fall=lambda t:V0*t+.5*G_*t*t if t>0 else 0.
surf=lambda f:.14+lv(f)
ring=lambda f:3.84-2.54*sm(*SLIDE,f)
who=dict(Bob=('ep005:K',(-2.35,-1.0,0,-50),0),Luna=('ep009:U',(2.65,-1.0,0,-145),0)); bn=((-1.2,-6.4,4.6),(0,-.2,2.6),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); TT=range(K.F0,K.F0+K.T); wa=K.mat('water',(.90,.97,1.),rough=0,trans=1,ior=1.333); br=K.mat('brass',(.80,.56,.20),rough=.17,metal=1); wd=K.wood('post',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.5); wf=K.wood('foot',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); re=K.mat('red',(.78,.05,.03),rough=.25,coat=.6)
    glassware(K,'bowl',(0,0,0),RB,HB); liquid(K,'bowlwater',(0,0,0),RB,HB,lv,wa,wave=lambda f,r,a:.030*math.exp(-1.7*r)*math.sin(11*r-.75*(f-REL-30))*sm(REL+30,REL+44,f))
    # tap: pipe from the post, bend, spout, handle
    a=np.linspace(0,math.pi/2,20); P=np.r_[[(0,1.95,ZS+.62),(0,1.2,ZS+.62),(0,.6,ZS+.62)],np.c_[0*a,.42-.42*np.sin(a),ZS+.20+.42*np.cos(a)],[(0,0,ZS+.12)]]; K.tube('pipe',P,.20,br,40); K.lathe('spout',[(.20,.22),(.30,.20),(.31,.02),(.30,0),(.245,0),(.235,.02),(.235,.18)],br,(0,0,ZS)); K.cyl('valve',.27,.40,(0,.95,ZS+.62),br,(math.pi/2,0,0),.03); K.cyl('stem',.06,.34,(0,.95,ZS+.98),br,None,.01,24)
    h=K.lathe('knob',[(0,.10),(.10,.10),(.12,.05),(.10,-.06),(0,-.08)],br,(0,.95,ZS+1.17),40); arms=[K.cyl(f'knoba{i}',.045,.62,(0,.95,ZS+1.17),re,(math.pi/2,0,i*math.pi/2),.02,24) for i in(0,1)]
    for i,o in enumerate(arms): K.key(o,lambda f,i=i:((0,.95,ZS+1.17),(math.pi/2,0,i*math.pi/2+1.5*sm(REL-12,REL+8,f))))
    K.box('tpost',(.34,.34,ZS+1.0),(0,2.05,(ZS+1.0)/2),wd,.03); K.box('tfoot',(1.7,1.3,.16),(0,2.05,.08),wf,.03); K.cyl('flange',.34,.08,(0,1.86,ZS+.62),br,(math.pi/2,0,0),.02)
    # the stream
    n,k=110,40; q=np.linspace(0,2*np.pi,k,endpoint=False); fr=[]
    for f in TT:
        L=ZS+.05-(surf(f)-.03); a_=min(fall(f-REL)+.0,L); on=f>REL; V=[]
        for i in range(n):
            d=a_*i/(n-1); r=rad(d)*(1+.010*math.sin(9*d-.9*f)*min(1,d)) if on else 0
            if on and a_<L: e=(a_-d)/max(.05,r); r*=math.sqrt(max(0,1-(1-min(1,e))**2))
            if on and a_>=L: r*=1+.55*math.exp(-(L-d)/.045)
            V+=[(r*math.cos(b),r*math.sin(b),ZS+.05-d if on else -5) for b in q]
        fr.append(np.array(V))
    o=K.mesh('stream',fr[0],[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n-1) for j in range(k)],wa); K.anim(o,fr); o.visible_shadow=False
    # beads riding in the water, let in at even times
    for i in range(int((N-REL)/9)):
        t0=REL+9+i*9; b=K.lathe(f'bead{i}',[(.045*math.sin(v),-.045*math.cos(v)) for v in np.linspace(0,math.pi,20)],re,n=24); g=np.random.default_rng(i); an=g.uniform(0,6.28); w=g.uniform(.0,.35)
        def pos(f):
            t=f-t0; L=ZS+.02-surf(f)
            if t<0: return (0,0,-5),None
            d=fall(t)
            if d<L: r=rad(d)*w; return (r*math.cos(an),r*math.sin(an),ZS+.02-d),None
            tt=t-next(u for u in range(t+1) if fall(u)>=L); z=surf(f)-.05-(surf(f)-.05-.19)*(1-math.exp(-tt/14)); r=min(RB-.20,.10+.75*(1-math.exp(-tt/26))*(.35+w*1.9)); return (r*math.cos(an+tt*.004),r*math.sin(an+tt*.004),z),None
        K.key(b,pos)
    # ring on a rail
    a=np.linspace(0,2*math.pi,73); rg=K.tube('ring',np.c_[.236*np.cos(a),.236*np.sin(a),0*a],.028,br,14); rd=K.cyl('ringrod',.028,1.21,(0,0,0),br,(0,math.pi/2,0),.006,20); cl=K.box('ringclamp',(.24,.24,.22),(0,0,0),wf,.03); K.cyl('rail',.045,4.3,(1.55,0,2.15),br,None,.01,32); K.cyl('railfoot',.42,.12,(1.55,0,.06),wf,None,.02)
    K.key(rg,lambda f:((0,0,ring(f)),None)); K.key(rd,lambda f:((.26+.605,0,ring(f)),None)); K.key(cl,lambda f:((1.55,0,ring(f)),None))
def faces(G,shot): watch(G,SLIDE[0]+60,False)
if __name__=='__main__':
    L=ZS-surf(200); print('stream width mm: spout',round(80*R0,1),'at the ring top',round(80*rad(ZS-ring(1)),1),'ring down',round(80*rad(ZS-ring(N)),1),'at the water',round(80*rad(L),1)); print('speed m/s',round(V0*30*SLOW*.04,2),'->',round(vel(L)*30*SLOW*.04,2),'times',round(vel(L)/V0,1)); print('first water lands',next(f for f in range(REL,N) if fall(f-REL)>L)); print('level end',round(lv(N),2),'of',HB-.14)
