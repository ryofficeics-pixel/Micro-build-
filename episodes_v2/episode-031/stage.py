"""Ep 31: Bob wants a marble to rest on top of a wooden hill; it always rolls off. Luna flips the hill over into a valley, and now it always comes back to the middle.
Scenes: H hill (he lets go, it rolls away), U upset (marble on the desk, Luna's idea), V valley (they push it to and fro), P payoff (it settles in the middle by itself). Units: 1 = 4 cm; z 0 = desk.
Rolling without slipping is solved on the real curve, shown SLOW times slower."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.
SLOW=3.; G_=9.81/.04/(30*SLOW)**2; R=3.55; TH=.12; RM=.29; HW=.24; QE=.72; Z0=.42          # gravity per frame, radius of the track face the marble rolls on, board thickness, marble, half width, half angle, lowest point of the valley face
HT=1.02; LH=R+RM; LV=R-RM                                                                   # top of the hill; radius of the marble's path on the hill / in the valley
NS=dict(H=150,U=130,V=215,P=150); pi=math.pi; fl=lambda f,x,y:(0.,np.array([0,0,1.]))
OFF=34                                                                                      # H: frame on which he lets go
def hill(n=NS['H'],q0=.012,f0=OFF):
    """centre x, z and turn of the marble on the hill, frames 1..n; later free rolling over the desk"""
    q,w=q0,0.; out=False; X=[]; x=z=vx=vz=t=0.; rq=QE-.02
    for f in range(1,n+1):
        if not out: x,z=LH*math.sin(q),HT-R+LH*math.cos(q)
        X.append((x,z,t))
        if f<f0: continue
        for _ in range(40):
            h=1/40
            if not out:
                w+=5*G_/(7*LH)*math.sin(q)*h; q+=w*h; t+=w*LH/RM*h; x,z=LH*math.sin(q),HT-R+LH*math.cos(q)
                if q>rq or z<RM+.01: out=True; vx,vz=w*LH*math.cos(q),-w*LH*math.sin(q)
            else:
                vz-=G_*h; x+=vx*h; z+=vz*h; t+=vx/RM*h
                if z<RM: z=RM; vz=-.3*vz if vz<-.03 else 0.
                vx*=1-.012*h
    return np.array(X)
A0=.50                                                                                      # V: how far up the side they take it
def valley(n,q0,f0,kicks=(),loss=.010):
    """angle and turn on every frame 1..n; each kick (first frame, last frame, angle it leaves with) is a hand that stops the marble and sends it back"""
    q,w=q0,0.; Q=[]; kk=[]
    for f in range(1,n+1):
        Q.append(q)
        if f<f0: continue
        for _ in range(40):
            h=1/40; w0=w; w+=(-5*G_/(7*LV)*math.sin(q)-loss*w)*h; q+=w*h
            if w0*w<0 and len(kk)<len(kicks): kk.append(f); w=-kicks[len(kk)-1]*np.sign(q)
    return np.array(Q),kk
VQ,VK=valley(NS['V'],A0,30,(.017,.017,.017),.0035); PQ,_=valley(NS['P'],-.46,-200+200,(),.020)
vp=lambda q:(LV*math.sin(q),Z0+R-LV*math.cos(q))
H_=hill()
def side(q,s):      # palm on the marble's side s (+1: right), face of the palm towards its middle
    x,z=vp(q); return (x+s*RM,-.02,z+.02)
def hold2(c,f,a,b,w1=1.):      # both palms on a ball at c; they open at a and are gone at b
    o=.10*sm(a,a+7,f); w=w1*(1-sm(a+5,b,f)); up=.03*sm(a,b,f); return {s:((c[0]+k*(RM+o),c[1]+.03,c[2]+up),(-k*.12,-1.,.10),(-k,0,0),w) for s,k in(('l',1),('r',-1))}
def ctr(Q,f): x,z=vp(Q[min(max(int(f),1),len(Q))-1]); return x,z
def wait(Q,k,s,hand,a,b,rest):
    """one hand waits beside the turning point k, follows the marble while it is touching (palm never goes through it), then drops"""
    def g(f):
        c=ctr(Q,min(max(f,k),k+5)); gap=.03*(1-sm(k-3,k,f))+.05*sm(k+5,k+12,f)
        return {hand:((c[0]+s*(RM+gap),0.02,c[1]+.03),(-s*.20,-1.,.15),(-s,0,-.05),sm(a,k-9,f)*(1-sm(k+6,b,f)))}
    return g
def both(*gs):
    def g(f,Sm):
        o={}
        for e in gs:
            for h,v in e(f).items():
                if h not in o or v[3]>o[h][3]: o[h]=v
        return o
    return g
BY=.50
def eyes(P,x0,base=0.,pit=10.,lag=3):      # head follows the marble: yaw from its x
    return lambda f:(float(np.clip(math.degrees(math.atan2(P(max(1,f-lag))[0]-x0,BY+.15))*.75,-48,48))+base,-pit,0)
hP=lambda f:(H_[min(max(int(f),1),len(H_))-1][0],0)
vP=lambda f:(ctr(VQ,f)[0],0); pP=lambda f:(ctr(PQ,f)[0],0)
k1,k2,k3=(VK+[999]*3)[:3]; XR,XL=vp(A0)[0],-vp(A0)[0]
TAKES=dict(
 H=dict(N=NS['H'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.35,x=0,y=BY,stand=(0,BY),aim=-90,floor=fl,neck=.4,lift=lambda f:-10+10*sm(OFF,OFF+30,f),keys=eyes(hP,0,pit=14),hold=lambda f,Sm:hold2((H_[min(max(int(f),1),150)-1][0] if f<OFF+2 else H_[OFF+1][0],0,HT+RM),f,OFF,OFF+30)),
                            Luna=dict(clip='scare2',start=lambda i:150+max(0,i)*.8,x=-1.75,y=.75,stand=(-1.75,.75),aim=-62,floor=fl))),
 U=dict(N=NS['U'],cast=dict(Bob=dict(clip='quarrel2',start=lambda i:20+max(0,i)*.72,x=.85,y=-1.15,stand0=(.85,-1.15),aim=-98,floor=fl,neck=.3),
                            Luna=dict(clip='dir2',start=lambda i:330+max(0,i)*.95,x=-1.75,y=-.95,stand=(-1.75,-.95),aim=-62,floor=fl))),
 V=dict(N=NS['V'],cast=dict(Bob=dict(clip='shrug2',start=lambda i:12+max(0,i)*.35,x=XR-.05,y=BY,stand=(XR-.05,BY),aim=-96,floor=fl,neck=.4,lift=lambda f:-12+4*sm(40,62,f),keys=eyes(vP,XR,pit=14),hold=both(lambda f:hold2((XR,0,vp(A0)[1]),f,30,58),wait(VQ,k2,1,'l',k2-44,k2+30,0))),
                            Luna=dict(clip='scare2',start=lambda i:4+max(0,i)*.30,x=XL+.05,y=BY-.06,stand=(XL+.05,BY-.06),aim=-84,floor=fl,neck=.4,lift=-10,keys=eyes(vP,XL,pit=14),hold=both(wait(VQ,k1,-1,'r',6,k1+30,0),wait(VQ,k3,-1,'r',k3-44,k3+30,0))))),
 P=dict(N=NS['P'],cast=dict(Bob=dict(clip='laugh2',start=lambda i:100+max(0,i)*.95,x=1.55,y=.95,stand=(1.55,.95),aim=-100,floor=fl,neck=.3),
                            Luna=dict(clip='conduct1',start=lambda i:505+max(0,i)*.85,x=-1.5,y=.9,stand=(-1.5,.9),aim=-76,floor=fl,neck=.3))))
bn=((-1.2,-6.6,4.2),(0,-.2,1.0),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); K.park(); K.closeup(4.6); shot=G['shot']; F0,T=K.F0,K.T
    w1=K.wood('beech',(.50,.29,.13),(.76,.52,.29)); w2=K.wood('walnut',(.16,.075,.035),(.33,.17,.08)); brass=K.mat('brass',(.80,.55,.20),.25,metal=1)
    up=shot in('H','U')      # hill or valley: the same bent board, the other way up
    def bent(r0,r1,hw,name,m,q=QE,n=90,cz=0.,s=1):
        V=[]; F=[]; Q=np.linspace(-q,q,n); rim=.02
        prof=[(r0+rim,-hw),(r0,-hw+rim),(r0,hw-rim),(r0+rim,hw),(r1-rim,hw),(r1,hw-rim),(r1,-hw+rim),(r1-rim,-hw)]; k=len(prof)
        for a in Q: V+=[(r*math.sin(a),y,cz+s*r*math.cos(a)) for r,y in prof]
        for i in range(n-1): F+=[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for j in range(k)]
        F+=[tuple(range(k)),tuple(range((n-1)*k+k-1,(n-1)*k-1,-1))]
        o=K.mesh(name,V,F,m,True); b=o.modifiers.new('n','WEIGHTED_NORMAL'); return o
    cz=HT-R if up else Z0+R; s=1 if up else -1; a,b=(R-TH,R) if up else (R,R+TH)
    bent(a,b,HW,'board',w1,cz=cz,s=s)
    for y in(-HW+.05,HW-.05):      # low rails keep the marble on the board
        r0,r1=(R,R+.06) if up else (R-.06,R); [setattr(o,'location',(0,y,0)) for o in[bent(r0-.01,r1+.0,.035,f'rail{y:.1f}',w2,cz=cz,s=s)]]
    zb=lambda x:cz+s*math.sqrt(((a if up else b))**2-x*x)      # underside
    if up: P_=[(x,zb(x)) for x in(-1.25,1.25)]
    else: P_=[(x,zb(x)) for x in(-1.35,1.35)]
    for x,z in P_:
        for y in(-HW+.07,HW-.07): K.cyl(f'leg{x:.1f}{y:.1f}',.055,z+.02,(x,y,(z+.02)/2),w2)
        K.cyl(f'bar{x:.1f}',.035,2*HW-.12,(x,0,.16),w2,(pi/2,0,0))
    if not up: K.box('foot',(.9,2*HW,.05),(0,0,.022),w2,.015)
    m,t,p=K.nt('marble'); n=t.nodes.new; k=t.links.new; tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave'); w.inputs['Scale'].default_value=1.2; w.inputs['Distortion'].default_value=5; w.inputs['Detail'].default_value=2; k(tc.outputs['Object'],w.inputs['Vector']); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.35; e[0].color=(.02,.10,.42,1); e[1].position=.55; e[1].color=(.85,.83,.78,1); k(w.outputs[0],r.inputs[0]); k(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.06; p.inputs['Coat Weight'].default_value=1
    o=K.lathe('marble',[(RM*math.sin(v),-RM*math.cos(v)) for v in np.linspace(0,pi,48)],m,n=72)
    def pos(f):
        i=min(max(f,1),NS[shot])-1
        if shot=='H': x,z,a_=H_[i]; return (x,0,z),(0,a_,.3)
        if shot=='U': return (1.95,-1.05,RM),(.4,2.1,.3)
        q=(VQ if shot=='V' else PQ)[i]; x,z=vp(q); return (x,0,z),(0,-q*LV/RM,.3)
    K.key(o,pos)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]
    if shot=='H':
        face('Bob',dict(mouthPress=w((1,.6),(34,.5),(46,.0)),browDownLeft=w((1,.45),(40,.2),(52,.0)),browDownRight=w((1,.45),(40,.2),(52,.0)),browInnerUp=w((44,.0),(62,.9),(N,.9)),eyeWide=w((44,.0),(60,.55),(100,.2)),jawOpen=w((50,.0),(66,.35),(95,.12),(N,.05)),mouthFrown=w((80,.0),(110,.8),(N,.8)),eyeBlink=b([12,40,92,131])))
        face('Luna',dict(mouthSmile=w((1,.3),(60,.0)),browInnerUp=w((40,.1),(70,.7)),eyeWide=w((40,.0),(64,.4),(N,.1)),jawOpen=w((54,.0),(70,.2),(100,.04)),eyeBlink=b([22,77,128])))
    elif shot=='U':
        face('Bob',dict(browDownLeft=w((1,.5),(30,.8),(N,.5)),browDownRight=w((1,.5),(30,.8),(N,.5)),browInnerUp=w((1,.5),(N,.8)),mouthFrown=w((1,.8),(N,.8)),jawOpen=w((1,.05),(14,.35),(28,.1),(40,.38),(56,.08),(76,.3),(92,.05)),eyeSquint=w((1,.2),(N,.3)),eyeBlink=b([10,46,87,115])))
        face('Luna',dict(browOuterUpLeft=w((1,.2),(20,.8)),browOuterUpRight=w((1,.2),(20,.8)),eyeWide=w((1,.1),(20,.35),(N,.15)),mouthSmile=w((1,.2),(26,.9),(N,.9)),jawOpen=w((8,.0),(22,.2),(38,.05),(52,.2),(70,.04),(84,.16),(100,.04)),eyeBlink=b([14,58,102])))
    elif shot=='V':
        face('Bob',dict(browInnerUp=w((1,.3),(70,.6),(N,.4)),mouthPress=w((1,.3),(30,.0)),mouthSmile=w((40,.0),(110,.7),(N,1.)),jawOpen=w((60,.0),(84,.22),(110,.06),(150,.3),(180,.1)),eyeWide=w((60,.0),(84,.4),(130,.1)),eyeBlink=b([20,66,109,160,198])))
        face('Luna',dict(mouthSmile=w((1,.6),(60,.9),(N,1.)),jawOpen=w((60,.0),(76,.2),(100,.05),(160,.25),(190,.08)),browOuterUpLeft=w((1,.3),(N,.4)),eyeBlink=b([30,82,121,176])))
    else:
        face('Bob',dict(mouthSmile=w((1,.9),(N,1.)),jawOpen=w((1,.15),(40,.5),(70,.25),(100,.5),(N,.25)),eyeSquint=w((1,.4),(50,.7),(N,.5)),browInnerUp=w((1,.4),(N,.4)),eyeBlink=b([24,70,118])))
        face('Luna',dict(mouthSmile=w((1,.9),(N,1.)),jawOpen=w((1,.15),(44,.35),(80,.1),(110,.3)),eyeSquint=w((1,.3),(N,.5)),eyeBlink=b([18,64,112])))
if __name__=='__main__':
    print('hill x',H_[::10,0].round(2)); print('valley',VQ[::10].round(2),VK,[round(vp(VQ[k-1])[0],2) for k in VK]); print('settle',PQ[::10].round(2)); print('hold z',round(HT+RM,2),round(vp(A0)[1],2),'x',round(XR,2),'board end',round(R*math.sin(QE),2),'end z',round(Z0+R-R*math.cos(QE),2),round(HT-R+R*math.cos(QE),2))
    tc=math.sqrt(7*(LH*.04)/(5*9.81)); q1=.001/(LH*.04); print('1 mm off: seconds to roll off',round(tc*math.acosh(.7/q1),2),'LH cm',LH*4)
