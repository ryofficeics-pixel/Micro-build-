"""Ep 146: two gliders made of paper cups get the same push. Blue only slides; red leaves spinning backward, climbs, hangs and floats down (Magnus lift). Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch
BOOKS=[]; DESK_Z=0.; TOP=0.; N=500; REL=110; SLOW=19.5; TH=.40; V0=.08; S0=-1.35; PX,PZ=-3.25,2.0; RW,RE,LC=.30,.46,.85; YB,YR=-1.0,1.0; GF=245/(30*SLOW)**2      # push starts; slow motion; launch angle, speed per frame, run-up, end of the ramp; waist, mouth and length of a cup; lanes
TP=2*-S0/V0; LV=REL+TP      # length of the push; frame at which they leave the ramp
def fly(cl,w0,cd=.55,m=.3e-3,cap=2.5,roll=.35):
    """drag and spin lift per unit length from air density, frontal area and mass; lift grows with surface speed / air speed"""
    k=.5*1.2*(2*(RW+RE)/2*2*LC*.0016)/m*.04; x,z=PX,PZ; vx,vz=V0*math.cos(TH),V0*math.sin(TH); w=w0*V0; P=[(x,z,0.)]; ph=0.; land=None; h=.1
    for i in range(N):
        for _ in range(10):
            if land is None:
                s=math.hypot(vx,vz); C=cl*min(cap,w/max(s,1e-6)); vx,vz=vx+(-k*cd*s*vx-k*C*s*vz)*h,vz+(-GF-k*cd*s*vz+k*C*s*vx)*h; x+=vx*h; z+=vz*h; w*=1-.0004; ph-=w/RE*h
                if z<RE: land=i; vb=.22*abs(vz)
            else:      # one small hop, then it rolls out
                z+=vb*h; vb-=GF*h; z,vb=(RE,.25*abs(vb)) if z<RE else (z,vb); vx*=1-.0045; x+=vx*roll*h; ph+=vx*roll*h/RE; vx=0. if vx<.0008 else vx
        P.append((x,z,ph))
    return np.array(P),land
B,LB=fly(0.,0.); R,LR=fly(.9,2.0,roll=.10)
def pos(P,f,spin):
    if f<=REL: return PX+S0*math.cos(TH),PZ+S0*math.sin(TH),0.
    if f<LV: q=(f-REL)/TP; s=S0+(-S0)*q*q; return PX+s*math.cos(TH),PZ+s*math.sin(TH),spin*q**3*TP/3
    d=min(f-LV,N-1.); i=int(d); u=d-i; a=P[i]*(1-u)+P[i+1]*u; return a[0],a[1],a[2]+spin*TP/3
who=dict(Bob=('ep005:K',(-2.55,-2.5,0,-30),0),Luna=('ep009:U',(.55,-2.75,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,2.6),340)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); bk=K.mat('belt',(.05,.05,.055),rough=.6); st=K.mat('steel',(.66,.67,.69),rough=.2,metal=1); wh=K.mat('paper',(.90,.88,.82),rough=.7); red=K.mat('redp',(.80,.06,.04),rough=.55); blu=K.mat('bluep',(.05,.22,.72),rough=.55); u=np.array([math.cos(TH),0,math.sin(TH)]); n=np.array([-math.sin(TH),0,math.cos(TH)]); P0=np.array([PX,0,PZ]); A=lambda s,h,y:tuple(P0+s*u+h*n+[0,y,0]); T=(0,-TH,0)
    # gliders: two cups joined at their bottoms, striped so that the spin shows
    prof=[(RE-.035,-LC),(RE-.022,-LC-.012),(RE,-LC-.012),(RE+.014,-LC+.02),(RE-.002,-LC+.045),(RW+.004,-.05),(RW+.02,-.045),(RW+.02,.045),(RW+.004,.05),(RE-.002,LC-.045),(RE+.014,LC-.02),(RE,LC+.012),(RE-.022,LC+.012),(RE-.035,LC),(RW-.03,.06),(0,.06),(0,-.06),(RW-.03,-.06),(RE-.035,-LC)]
    for nm,y,c,P,sp in(('blue',YB,blu,B,0.),('red',YR,red,R,-2.0*V0/RE)):
        o=K.lathe('glider_'+nm,prof,wh,(0,0,0),96); o.data.materials.append(c)
        for p in o.data.polygons: q=p.center; p.material_index=int(((math.atan2(q.y,q.x)/(2*math.pi))%1)*8)%2 if abs(q.z)<LC-.03 else 1
        K.key(o,lambda f,P=P,y=y,sp=sp:((lambda a:((a[0],y,a[1]),(math.pi/2,a[2],0)))(pos(P,f,sp))))
    # ramp: a rail under each waist, a pusher behind, a belt over the red lane that turns the cups backward
    for nm,y in(('b',YB),('r',YR)):
        K.box('rail_'+nm,(2.15,.10,.12),A(-.88,-(RW+.085),y),st,.02,T); q=A(-1.75,-(RW+.10),y); w=A(-.12,-(RW+.10),y); K.box('pa_'+nm,(.14,.16,q[2]-.05),(q[0],y,(q[2]-.05)/2+.05),wz,.02); K.box('pb_'+nm,(.14,.16,w[2]-.05),(w[0],y,(w[2]-.05)/2+.05),wz,.02)
    K.box('foot',(2.3,3.1,.12),(PX-.95,0,.06),wd,.03); o=K.box('bar',(.10,2.5,.12),(0,0,0),br,.02)
    def push(f): s=S0 if f<=REL else S0+(-S0)*((f-REL)/TP)**2 if f<LV else -.55*sm(LV,LV+26,f); return s
    K.key(o,lambda f:(A(push(f)-RW-.10,0,0),T))
    for nm,y in(('b',YB),('r',YR)): o=K.cyl('tab_'+nm,.09,.05,(0,0,0),bk,None,.015,32); K.key(o,lambda f,y=y:(A(push(f)-RW-.03,0,y),(0,math.pi/2-TH,0)))
    L0,L1,rp=-1.55,-.10,.13; h=RW+.045+rp; a=np.linspace(-math.pi/2,math.pi/2,14); loop=[(L1+(rp+.02)*math.cos(t),h+(rp+.02)*math.sin(t)) for t in a]+[(L0-(rp+.02)*math.cos(t),h-(rp+.02)*math.sin(t)) for t in a]; V=[]; m=len(loop)
    for y in(YR-.09,YR+.09): V+=[A(s,z,y) for s,z in loop]
    o=K.mesh('belt',V,[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)],bk); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.03; q.offset=0
    for i,s in enumerate((L0,L1)):
        o=K.cyl(f'pul{i}',rp,.16,(0,0,0),br,None,.015,48); e=o.modifiers.new('e','EDGE_SPLIT'); K.key(o,lambda f,s=s:(A(s,h,YR),(math.pi/2,-1.0*V0/rp*max(0,f-48)*sm(48,75,f),0)))
        o=K.box(f'spoke{i}',(.20,.05,.05),(0,0,0),bk,.01); K.key(o,lambda f,s=s:(A(s,h,YR-.10),(0,-1.0*V0/rp*max(0,f-48)*sm(48,75,f),0)))
    for i,s in enumerate((L0,L1)): q=A(s,h,YR+.32); K.box(f'arm{i}',(.10,.10,q[2]),(q[0],YR+.38,q[2]/2+.05),wz,.02); K.cyl(f'ax{i}',.035,.42,A(s,h,YR+.20),st,(math.pi/2,0,0),.008,20)
def faces(G,shot): watch(G,REL+60,True)
if __name__=='__main__': print('leave',round(LV),'blue lands',round(LV)+LB,B[LB].round(2),'ends',B[-1].round(2),'red top',R[R[:,1].argmax()].round(2),'at',round(LV)+int(R[:,1].argmax()),'lands',round(LV)+LR,R[LR].round(2),'ends',R[-1].round(2)); print([(f,[round(v,2) for v in pos(R,f,0)[:2]],[round(v,2) for v in pos(B,f,0)[:2]]) for f in range(110,470,20)])
