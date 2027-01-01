"""Ep 146: a glider made of two paper cups. Bob throws it without a spin: it drops in front of Luna's feet. Luna winds a rubber band around the middle, pulls and lets go: the cups leave spinning backwards, climb, hang, and float down into Bob's hands (Magnus lift).
Scenes: A (Bob throws), B (Luna shoots). The flight is solved with drag and spin lift in real units, 4 times slower. Units: m; people 1.7 tall; z 0 = floor."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,idle,smooth as sm,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; UP=np.array([0,0,1.]); NS=dict(A=190,B=300); MB=.5; SLOW=4.; RE,RW,LC=.036,.023,.088; AR,MA=.0144,.011; YL=-.15; REL=dict(A=50,B=86)      # mouth and waist radius, length of a cup; area, kg of the two cups; the lane; hand lets go
VEL=dict(A=(3.9,10.,0.),B=(5.,30.,1.)); LEAVE=dict(A=np.array([-.50,1.27]),B=np.array([-.55,1.25])); RUN=dict(A=.33,B=.27)      # speed, angle, spin (surface speed / air speed); where it is free; length of the push
TP={s:2*RUN[s]/VEL[s][0]*30*SLOW for s in NS}; LV={s:REL[s]+TP[s] for s in NS}; DIRN={s:np.array([math.cos(math.radians(v[1])),math.sin(math.radians(v[1]))]) for s,v in VEL.items()}
def fly(s):
    v,_,s0=VEL[s]; x,z=LEAVE[s]; vx,vz=v*DIRN[s]; w=s0*v; n=20; h=1/(30*SLOW*n); k=.5*1.2*AR/MA; ph=0.; P=[(x,z,0.)]; land=None
    for i in range(NS[s]+5):
        for _ in range(n):
            if land is None:
                q=math.hypot(vx,vz); S_=min(w/max(q,1e-6),3.); cl=min(1.1,.75*S_); cd=.75+.15*min(S_,2.); vx,vz=vx+(-k*cd*q*vx-k*cl*q*vz)*h,vz+(-9.8-k*cd*q*vz+k*cl*q*vx)*h; x+=vx*h; z+=vz*h; w*=1-.35*h; ph-=w/RE*h
                if z<RE: land=i; z=RE; vz=-.35*vz; vx*=.55
            else:      # small hops on the floor, then it rolls out
                vz-=9.8*h; z+=vz*h
                if z<RE: z=RE; vz=-.30*vz if vz<-.15 else 0.
                vx*=1-1.6*h; x+=vx*h; ph+=vx/RE*h
        P.append((x,z,ph))
    return np.array(P),land
FL={s:fly(s) for s in NS}; TH0=-VEL['B'][2]*VEL['B'][0]/RE*TP['B']/(30*SLOW)/2      # turned during the push
_j=int(FL['B'][0][:,1].argmax()); CAT=next(i for i in range(_j,400) if FL['B'][0][i,1]<1.22); CF=LV['B']+CAT; CP=FL['B'][0][CAT]      # Bob catches it here
def pos(s,f):      # x, z, turn
    if f<=REL[s]: return np.array([*(LEAVE[s]-DIRN[s]*RUN[s]*(1 if s=='A' else .25+.75*sm(36,66,f))),0.])
    if f<LV[s]: q=(f-REL[s])/TP[s]; p=LEAVE[s]-DIRN[s]*RUN[s]*(1-q*q); return np.array([*p,(TH0*q*q if s=='B' else 0.)])
    P,_=FL[s]; d=f-LV[s]
    if s=='B' and d>CAT: e=f-CF; g=sm(0,16,e); return np.array([CP[0]+.05*g,CP[1]-.05*g+.03*sm(24,50,e),CP[2]-.10*(1-math.exp(-e/3))*3])
    i=min(int(d),len(P)-2); return P[i]*(1-(d-i))+P[i+1]*(d-i)
def at(s,f): p=pos(s,f); return np.array([p[0],YL,p[1]])
W3=lambda p,y=YL:np.array([p[0],y,p[1]])
STK=W3(LEAVE['B']+DIRN['B']*.055-np.array([-DIRN['B'][1],DIRN['B'][0]])*.064)      # end of the stick that holds the band
def free_hand(s,f):      # the throwing hand goes on a little after it lets go
    d=max(0.,f-(LV['A'] if s=='A' else REL['B'])); v=VEL['A'][0]/(30*SLOW) if s=='A' else -.002; u=16.; return W3((LEAVE[s] if s=='A' else LEAVE[s]-DIRN[s]*RUN[s])+DIRN[s]*v*u*(1-math.exp(-d/u))*.45)
def bob_a(f,Sm):
    p=at('A',f) if f<LV['A'] else free_hand('A',f); return {'r':(p+np.array([-.030,.0,.026]),(.90,.05,.36),(.36,.0,-.93),1-sm(LV['A']+20,LV['A']+50,f))}
def luna_b(f,Sm):
    p=at('B',f) if f<REL['B'] else free_hand('B',f)+[-.05*sm(REL['B'],REL['B']+5,f),0,.02*sm(REL['B'],REL['B']+5,f)]; return {'r':(p+np.array([-.036,-.004,.020]),(.84,.05,.52),(.50,.0,-.86),1-sm(REL['B']+24,REL['B']+54,f)),'l':(STK+[-.004,.155,.022],(.92,-.20,-.10),(.0,-.10,-1.),1-sm(CF-10,CF+16,f))}
def bob_b(f,Sm):
    c=at('B',max(f,CF)); o=.085*(1-sm(CF-5,CF+1,f)); u=sm(REL['B']+18,REL['B']+50,f); dr=.14*(1-sm(CF-34,CF-8,f)); return {k:(c+[.018,d*(LC+.014+o),-.012-dr],(-.82,-d*.10,.56),(-.10,-d,0),u) for k,d in(('l',-1),('r',1))}
f0=lambda f,x,y:(0.,UP)
yw=lambda K_,a:(lambda f:(K_(f)[0]+a,)+tuple(K_(f)[1:]))      # the clips look 35 degrees aside: turn the head back
bob=lambda **q:dict(dict(clip='shrug2',start=lambda i:12+max(0,i)*.22,floor=f0,neck=.4),**q)
luna=lambda **q:dict(dict(clip='scare2',start=idle(.22),floor=f0,neck=.4),**q)
LA=int(LV['A'])+(FL['A'][1] or 60); BX=float(CP[0])+.38
TAKES=dict(
 A=dict(N=NS['A'],cast=dict(Bob=bob(x=-.96,y=.06,stand=(-.96,.06),aim=-26,hold=bob_a,curl=dict(l=(16,20,14),r=(30,36,26)),lift=lambda f:3*(1-sm(REL['A'],LV['A'],f))-4*sm(REL['A'],LV['A'],f)*(1-sm(LV['A']+20,LV['A']+50,f)),keys=lambda f:(10-10*sm(LA+30,LA+44,f),-5+4*sm(60,100,f)-7*sm(LA-20,LA,f)*(1-sm(LA+30,LA+46,f)),0)),Luna=luna(x=.92,y=.14,stand=(.92,.14),aim=-138,lift=0,keys=lambda f:(60*sm(85,145,f)-4,-4-10*sm(LA-20,LA,f)*(1-sm(LA+34,LA+50,f)),0)))),
 B=dict(N=NS['B'],cast=dict(Luna=luna(x=-.96,y=.06,stand=(-.96,.06),aim=-50,hold=luna_b,curl=dict(l=(62,76,48),r=(26,32,24)),lift=lambda f:2*sm(36,66,f)*(1-sm(REL['B'],REL['B']+10,f)),keys=lambda f:(60*sm(85,145,f)+28,-3+8*sm(LV['B'],LV['B']+24,f)*(1-sm(CF-30,CF-4,f)),0)),Bob=bob(x=BX,y=.06,stand=(BX,.06),aim=-158,hold=bob_b,curl=(20,26,18),lift=lambda f:2*sm(LV['B'],LV['B']+30,f)*(1-sm(CF,CF+14,f)),keys=lambda f:(4+20*sm(CF+40,CF+56,f),-4+4*sm(60,100,f)+7*sm(LV['B']+4,LV['B']+28,f)*(1-sm(CF-28,CF,f))-5*sm(CF-20,CF,f)*(1-sm(CF+36,CF+52,f)),0)))))
for T_ in TAKES.values():
    for c in T_['cast'].values(): c['keys']=yw(c['keys'],33)
bn=((-1.2,-6.4,4.2),(0,-.2,1.5),300)
SHOTS={s:dict(N=NS[s],who=['Bob','Luna'],bounce=bn) for s in TAKES}
def set_(G):
    K=Kit(G); s=G['shot']; K.park(); TT=range(K.F0,K.F0+K.T); wh=K.mat('paper',(.90,.88,.82),rough=.7); red=K.mat('redp',(.80,.06,.04),rough=.55); rb=K.mat('rubber',(.10,.36,.62),rough=.6); wd=K.wood('stickw',(.50,.30,.14),(.76,.53,.30),axis=1,rough=.45)
    t=.0012; prof=tight([(RE-t,-LC),(RE,-LC-.001),(RE+.0016,-LC+.001),(RE+.0005,-LC+.004),(RW,-.004),(RW+.0006,-.003),(RW+.0006,.003),(RW,.004),(RE+.0005,LC-.004),(RE+.0016,LC-.001),(RE,LC+.001),(RE-t,LC),(RW-t,.007),(0,.007),(0,-.007),(RW-t,-.007),(RE-t,-LC)],mn=.0008); o=K.lathe('glider',prof,wh,(0,0,0),96); o.data.materials.append(red)
    for p in o.data.polygons: q=p.center; a=(math.atan2(q.y,q.x)/(2*math.pi))%1; p.material_index=int(a<.5 and abs(q.z)<LC-.004)      # half red: the spin shows
    K.key(o,lambda f:((lambda p:((p[0],YL,p[1]),(math.pi/2,p[2],0)))(pos(s,f))))
    if s=='B':
        K.cyl('stick',.007,.20,(STK[0],STK[1]+.085,STK[2]),wd,(math.pi/2,0,0),.002,24); n=40; fr=[]; EN=LV['B']-TP['B']*.10
        for f in TT:      # the band: from the stick to the underside of the waist, one turn around it; free: it swings from the stick
            p=pos(s,f); c=np.array([p[0],p[1]]); k=np.array([STK[0],STK[2]])
            if f<EN:
                d=c-k; D=np.linalg.norm(d); be=math.asin(min(.99,(RW+.0025)/D)); a=math.atan2(-d[1],-d[0]); r=RW+.0025; a1=a-(math.pi/2-be); u=np.linspace(0,1,n); m=12; arc=a1-np.linspace(0,1,n-m)*(2*math.pi*(1-sm(REL['B'],EN,f))*.98+.02); tan=c+r*np.array([math.cos(a1),math.sin(a1)]); L=[k+(tan-k)*q for q in np.linspace(0,1,m,endpoint=False)]+[c+r*np.array([math.cos(q),math.sin(q)]) for q in arc]; fr.append([(x,YL+.0016*j/n,z) for j,(x,z) in enumerate(L)])
            else: e=f-EN; an=-math.pi/2+1.9*math.exp(-e/26)*math.cos(e*.24); fr.append([(k[0]+.11*q*math.cos(an+.5*(q-1)*math.exp(-e/20)),YL+.0016*j/n,k[1]+.11*q*math.sin(an+.5*(q-1)*math.exp(-e/20))) for j,q in enumerate(np.linspace(0,1,n))])
        K.tube('band',np.array(fr),.0022,rb,8)
def faces(G,shot):
    face,b=G['face'],G['blink']; w=lambda *a:list(a); N=NS[shot]; l=int(LV[shot])
    if shot=='A': face('Bob',dict(mouthSmile=w((1,.8),(l,.9),(LA-10,.6),(LA+6,.0)),eyeWide=w((l,.1),(l+16,.6),(LA+30,.1)),browInnerUp=w((1,.2),(LA,.4),(LA+18,1.),(N,.9)),mouthFrown=w((LA+6,.0),(LA+26,.7),(N,.6)),eyeBlink=b([24,l+20,LA+24,LA+54]))); face('Luna',dict(mouthSmile=w((1,.4),(l,.5),(LA,.3),(LA+20,.8),(N,.8)),browInnerUp=w((1,.3),(l+10,.7),(N,.5)),eyeWide=w((l,.1),(l+12,.6),(LA+10,.1)),eyeBlink=b([30,l+30,LA+34])))
    else: c=int(CF); face('Luna',dict(mouthPress=w((30,.0),(60,.7),(REL['B'],.7),(REL['B']+8,.0)),eyeSquint=w((40,.0),(64,.4),(REL['B'],.4),(l,.0)),mouthSmile=w((l,.2),(l+20,.9),(N,1.)),eyeWide=w((l,.0),(l+16,.8),(c,.4),(N,.2)),jawOpen=w((l,.0),(l+18,.35),(c-10,.2),(c+10,.4),(N,.2)),browInnerUp=w((1,.2),(l+16,.8),(N,.5)),eyeBlink=b([22,l+44,c+30]))); face('Bob',dict(eyeWide=w((1,.2),(l+6,.3),(l+24,1.),(c,.8),(c+30,.3)),jawOpen=w((l+4,.0),(l+24,.5),(c-6,.3),(c+8,.6),(c+40,.3)),browInnerUp=w((1,.4),(l+24,1.),(N,.7)),mouthSmile=w((1,.3),(c-4,.3),(c+10,1.),(N,1.)),eyeBlink=b([28,70,c+26,c+62])))
if __name__=='__main__':
    for s in NS: P,l=FL[s]; j=int(P[:,1].argmax()); print(s,'free at',round(LV[s],1),'top',P[j,:2].round(2),'frame',round(LV[s]+j),'lands',l and round(LV[s]+l),P[min(l or -1,len(P)-1),:2].round(2),'end',pos(s,NS[s])[:2].round(2))
    print('catch frame',round(CF),CP.round(2),'Bob x',round(BX,2),'spin rev/s',round(VEL['B'][2]*VEL['B'][0]/RE/6.283,1),'stick',STK.round(2),'seconds in the air',round(CAT/30/SLOW,2)); d=[np.linalg.norm(at('B',f)[[0,2]]-STK[[0,2]]) for f in np.arange(REL['B'],LV['B']+12,.5)]; print('closest to the stick',round(min(d),3),'needs',round(RE+.007,3))
