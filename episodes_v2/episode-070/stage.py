"""Ep 70: a black and a white metal plate at the same distance from one hot lamp. A coin is stuck to each with wax. The black plate gets hot first and drops its coin. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,watch,coin,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=290; ON=40; LAPSE=4.; PX,LY,LZ=1.0,1.55,2.45; HW=.72; RC,HC=.30,.045; G_=245/900; D=math.hypot(PX,LY)
FLUX=250*.9/(4*math.pi*(D*.04)**2); CAP=2700*.0005*900; HL=22.; TA,TM=22.,55.; AB=dict(black=.95,white=.35)      # W/m2; J/m2K of 0.5 mm aluminium; loss both sides; room, wax melts; share absorbed (white paint, lamp light with much infrared)
temp=lambda c,f:TA+FLUX*AB[c]/HL*(1-math.exp(-max(0,f-ON)/30*LAPSE*HL/CAP))
def lets_go(c): return next((f for f in range(ON,2000) if temp(c,f)>=TM),9999)
REL={c:lets_go(c) for c in AB}
who=dict(Bob=('ep005:K',(-2.15,-1.75,0,-50),0),Luna=('ep009:U',(2.15,-1.75,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def fall(rel,z0):
    """coin seen from the side: a stick of length 2 RC in the plane (away from the plate, up), knocking on plate and desk"""
    p=np.array([HC/2+.012,z0]); v=np.zeros(2); a=0.; w=0.; O=[]; sub=1600; dt=1/30/sub; g=245/4*1.; g=981/4; I=RC**2/4; down=0
    for f in range(-39,N+6):
        O.append((p[0],p[1],a))
        if f<rel-10: continue
        if f<rel: u=(f-rel+11)/10; p=np.array([HC/2+.012,z0-.10*u*u]); continue      # the softening wax lets it creep down
        if f==rel: w=-1.2
        for _ in range(sub):
            v[1]-=g*dt; ax=np.array([-math.sin(a),math.cos(a)]); nn=np.array([math.cos(a),math.sin(a)])
            for e in(-1,1):
                for h in(-1,1):
                    r=ax*e*RC+nn*h*HC/2; q=p+r; u=v+w*np.array([-r[1],r[0]])
                    for d,pen in((1,-q[1]),(0,-q[0] if q[1]>LZ-HW else -1)):
                        if pen>0:
                            un=u[d]; F=max(0,6e5*pen-110*un); ft=-min(.30*F,400*abs(u[1-d]))*np.sign(u[1-d]); J=np.zeros(2); J[d]=F; J[1-d]=ft; v+=J*dt; w+=(r[0]*J[1]-r[1]*J[0])/I*dt; u=v+w*np.array([-r[1],r[0]])
            p=p+v*dt; a+=w*dt; w*=1-1.2*dt
    return O
ZC=LZ+.02; SO={c:fall(REL[c],ZC) if REL[c]<N else [(HC/2+.012,ZC,0.)]*(N+45) for c in AB}
HIT=next(f for f in range(REL['black'],N) if SO['black'][f+39][1]-RC*abs(math.cos(SO['black'][f+39][2]))<.05)
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); s=lambda c,f:SO[c][min(max(0,f+39),len(SO[c])-1)]; st=K.mat('steel',(.72,.72,.74),rough=.25,metal=1); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); cu=K.mat('coinm',(.86,.60,.22),rough=.24,metal=1); wx=K.mat('wax',(.92,.86,.62),rough=.35,sss=.4,sssr=(.1,.08,.04)); on=lambda f:min(1,max(0,(f-ON)/8))
    for c,x,m in(('black',-PX,K.mat('black',(.012,.012,.013),rough=.55)),('white',PX,K.mat('white',(.86,.86,.84),rough=.5))):
        n=np.array([x,-LY])/D; yaw=math.atan2(n[1],n[0]); R_=lambda q,z:(x+n[0]*q,n[1]*q,z)      # n points away from the lamp, to the viewer
        K.box(c+'plate',(.03,2*HW,2*HW),R_(-.015,LZ),m,.012,(0,0,yaw)); K.cyl(c+'post',.045,LZ-HW+.25,R_(-.08,(LZ-HW+.25)/2),st); K.box(c+'foot',(.80,.95,.14),R_(-.52,.07),wd,.03,(0,0,yaw))
        o=coin(K,c+'coin',RC,HC,cu); 
        for f in TT:
            q,z,a=s(c,f); M=K.M([(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]); import mathutils as mu; M=mu.Matrix.Translation(R_(q,z))@mu.Matrix.Rotation(yaw,4,'Z')@mu.Matrix.Rotation(math.pi/2-a,4,'Y')@mu.Matrix.Translation((0,0,-HC/2)); o.rotation_mode='QUATERNION'; o.location=M.to_translation(); o.rotation_quaternion=M.to_quaternion(); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
        # wax: a pat that shows round the coin; when it melts it runs down the plate
        a=np.linspace(0,2*math.pi,60,endpoint=False); fr=[]; r0=.335+.022*np.sin(3*a+1)+.014*np.sin(7*a)
        for f in TT:
            u=min(1,max(0,(f-REL[c]+14)/60)); L=[]
            for j,(k,h) in enumerate(((1.,.001),(.985,.016),(.94,.024),(.5,.024),(.02,.024))):
                y=r0*k*np.cos(a); z=r0*k*np.sin(a); dn=np.clip(-np.sin(a),0,1)*k; z=z-u*.26*dn**2*(.55+.45*np.sin(9*a+2))**2; hh=h*(1-.55*u*(1-dn)); L.append(np.stack([x+n[0]*hh-n[1]*y,n[1]*hh+n[0]*y,ZC+z],1))
            fr.append(np.concatenate(L))
        o=K.mesh(c+'wax',fr[0],[(j*60+i,j*60+(i+1)%60,(j+1)*60+(i+1)%60,(j+1)*60+i) for j in range(4) for i in range(60)],wx); K.anim(o,fr)
    # halogen lamp: quartz capsule with a coil on a small post
    K.box('lampfoot',(1.0,1.0,.16),(0,LY+.0,.08),wd,.03); K.cyl('lamppost',.07,LZ-.50,(0,LY,(LZ-.50)/2+.1),st); K.cyl('socket',.17,.30,(0,LY,LZ-.42),K.mat('ceram',(.85,.83,.78),rough=.5)); K.lathe('capsule',tight([(0,LZ-.30),(.12,LZ-.28),(.14,LZ-.20),(.14,LZ+.22),(.10,LZ+.33),(.03,LZ+.38),(0,LZ+.40)]),K.mat('quartz',(.98,.99,.99),rough=0,trans=1,ior=1.45),(0,LY,0),32)
    m,t,p=K.nt('coil'); t.nodes.remove(p); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.72,.40,1); t.links.new(e.outputs[0],next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL').inputs[0]); th=np.linspace(0,1,160); K.tube('coil',np.stack([.045*np.cos(th*50),LY+.045*np.sin(th*50),LZ-.17+.34*th],1),.009,m,6); l=bpy.data.lights.new('halogen','POINT'); l.shadow_soft_size=.06; l.color=(1.,.80,.55); lo=bpy.data.objects.new('halogen',l); K.col.objects.link(lo); lo.location=(0,LY,LZ)
    for f in TT: l.energy=110*on(f); l.keyframe_insert('energy',frame=f); e.inputs[1].default_value=60*on(f)+.0; e.inputs[1].keyframe_insert('default_value',frame=f)
def faces(G,shot): watch(G,HIT-8,True)
if __name__=='__main__':
    print('flux %.0f W/m2'%FLUX,'lets go',REL,'seconds',{c:round((REL[c]-ON)/30*LAPSE) for c in REL},'coin lands',HIT)
    for f in list(range(0,120,40))+list(range(REL['black']-6,REL['black']+40,4))+[289]: print(f,'black %.0f C white %.0f C'%(temp('black',f),temp('white',f)),'coin',np.round(SO['black'][f+39],2))
