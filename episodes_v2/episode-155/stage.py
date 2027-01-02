"""Ep 155: a plastic sheet and a graphite sheet are set down on two boards of magnets. The plastic lies flat, the graphite hovers; a card slides through the gap; a small push, and it glides and comes back. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=480; SLOW=4.; G_=245.; XA,XB=.66,-.66; MS=.22; NM=4; ZB=.86; ST=.05; ZM=ZB+ST+MS; SH,TS=.60,.0125      # four times slower than real; graphite right, plastic left; magnet cubes, how many a side; wooden block, steel plate, top of the magnets; sheet and its thickness
GAP=.030; UP,H1=.95,.10; LOWER=(92,146); REL=156; CARD=(214,262,300,330); PUSH=(338,372); PX=.09      # rest height 1.2 mm; height of the sheets at the start and when let go; card in and out; push and its length
def solve():
    n=60; h=1/30/SLOW/n; z,v=H1,0.; O=[z]      # lift falls off steeply with height (4th power chosen); eddy currents and the air under the sheet damp it
    for _ in range(N+6-REL):
        for _ in range(n): v+=(-G_+G_*(GAP/max(z,.002))**4-(18.+.6*(.05/max(z,.004))**2)*v)*h; z+=v*h
        O.append(z)
    return O
HA=solve(); T0=math.sqrt(2*H1/G_)*30*SLOW
def zs(f,graphite=True):
    if f<REL: return UP+(H1-UP)*sm(*LOWER,f)
    return HA[min(int(f)-REL,len(HA)-1)] if graphite else max(.0008,H1-.5*G_*((f-REL)/(30*SLOW))**2)
W=2*math.pi/(.55*30*SLOW); TAU=.75*30*SLOW      # glide to and fro: 0.55 s, dies away in 0.75 s (chosen, small sheet over magnets)
def xs(f):
    if f<PUSH[0]+6: return 0.
    if f<=PUSH[1]: return -PX*sm(PUSH[0]+6,PUSH[1],f)
    t=f-PUSH[1]; return -PX*math.exp(-t/TAU)*math.cos(W*t)
def xp(f): return xs(f) if PUSH[0]+6<=f<=PUSH[1] else (.55*(1-sm(PUSH[0]-14,PUSH[0]+6,f)) if f<=PUSH[1] else -PX+.7*sm(PUSH[1],PUSH[1]+7,f))      # the push rod: comes, pushes, jumps back
def zp(f): return 6.*(1-sm(PUSH[0]-40,PUSH[0]-12,f))+6.*sm(PUSH[1]+10,PUSH[1]+40,f)
who=dict(Bob=('ep005:K',(-1.85,-.75,0,-55),0),Luna=('ep009:U',(1.85,-.75,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,1.4),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); wd=K.wood('block',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); ni=K.mat('nickel',(.74,.73,.70),rough=.14,metal=1); st=K.mat('plate',(.42,.43,.45),rough=.35,metal=1); gr=K.mat('graphite',(.045,.047,.052),rough=.26,metal=.6); pl=K.mat('plastic',(.86,.42,.03),rough=.3,coat=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); ru=K.mat('rubber',(.04,.04,.045),rough=.6); cd=K.mat('card',(.80,.05,.04),rough=.7)
    for nm,x in(('a',XA),('b',XB)):
        K.box('block'+nm,(NM*MS+.12,NM*MS+.12,ZB),(x,0,ZB/2),wd,.03); K.box('steel'+nm,(NM*MS+.04,NM*MS+.04,ST),(x,0,ZB+ST/2),st,.01)
        for i in range(NM):
            for j in range(NM): K.box(f'mag{nm}{i}{j}',(MS-.004,)*3,(x+(i-(NM-1)/2)*MS,(j-(NM-1)/2)*MS,ZB+ST+MS/2),ni,.008)
        s=K.box('sheet'+nm,(SH,SH,TS),(0,0,0),gr if nm=='a' else pl,.003); K.key(s,lambda f,x=x,g=nm=='a':((x+(xs(f) if g else 0),0,ZM+zs(f,g)+TS/2),None))
        c=K.lathe('cup'+nm,[(.09,0),(.094,.005),(.06,.04),(.035,.07),(.035,.12),(0,.12)],ru,n=48); q=K.cyl('cuprod'+nm,.02,9.,(0,0,0),br,None,.01,20)
        zc=lambda f:ZM+TS+(zs(f) if f<REL else H1+2.6*sm(REL+10,REL+48,f)); K.key(c,lambda f,x=x:((x,0,zc(f)),None)); K.key(q,lambda f,x=x:((x,0,zc(f)+.11+4.5),None))
    # the card on its rod, through the gap from the front
    a,b,c,d=CARD; yc=lambda f:-1.25+1.0*sm(a,b,f)-1.0*sm(c,d,f); zk=lambda f:6.*(1-sm(a-44,a-6,f))+6.*sm(d,d+30,f)
    o=K.box('cardstrip',(.20,1.0,.008),(0,0,0),cd,0); K.key(o,lambda f:((XA,yc(f)+.0,ZM+.008+zk(f)),None)); r=K.cyl('cardrod',.02,9.,(0,0,0),br,None,.01,20); K.key(r,lambda f:((XA,yc(f)-.46,ZM+.006+4.5+zk(f)),None))
    p=K.cyl('pushrod',.024,9.,(0,0,0),br,None,.012,24); K.key(p,lambda f:((XA+SH/2+.025+xp(f),0,ZM+.006+4.5+zp(f)),None))
def faces(G,shot): watch(G,REL-60,True)
if __name__=='__main__':
    print('magnet top',round(ZM,2),'gap mm',GAP*40,'let go from mm',H1*40,'graphite lowest mm',round(min(HA)*40,2),'at',REL+int(np.argmin(HA)),'plastic lands',round(REL+T0,1)); print('graphite height mm by frame',[(f,round(zs(f)*40,2)) for f in range(REL,REL+40,4)]); print('glide',[(f,round(xs(f)*40,1)) for f in range(PUSH[1],N,16)]); m=2.2*(SH*4)**2*TS*4; print('sheet g',round(m,1),'card mm thick',.008*40)
