"""Ep 95: two equal clear plastic jars roll down a ramp, one empty, one full of water. The full one wins: its water slides along without having to turn, while nearly all of the empty jar is rim that must be spun up. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=278; SLOW=5.5; G=245.; TH=math.radians(16.); R,LJ,W=.70,1.30,.025; REL=118; TRAVEL=4.8; YB,Z0B=-1.75,.30; XF,XE=-.82,.82      # ramp angle; jar radius, length, wall; release; way; foot of the ramp; lanes: full, empty
ms=2*math.pi*(R*4)*(LJ*4)*(W*4)*1.2; me=2*math.pi*(R*4)**2*(W*4)*1.2; mw=math.pi*((R-W)*4)**2*((LJ-2*W)*4); film=2*math.pi*(R*4)*(LJ*4)*.055*1.      # grams: wall, both ends, water; water that the wall drags along (a skin of half a millimeter)
IJ=ms+me/2; AF=(ms+me+mw)/(ms+me+mw+IJ+film); AE=(ms+me)/(ms+me+IJ)      # share of g sin(angle) that each jar gets
def solve(k):
    s=v=0.; O=[]; hit=None; sub=40; dt=1/30/SLOW/sub
    for f in range(-39,N+6):
        O.append(s)
        if f<REL: continue
        for _ in range(sub):
            v+=k*G*math.sin(TH)*dt; s+=v*dt
            if s>TRAVEL:
                s=TRAVEL; hit=hit or f; v=-v*.22 if v>1.5 else 0.
    return O,hit
SF,HF=solve(AF); SE,HE=solve(AE); at=lambda O,f:O[min(max(0,f+39),len(O)-1)]
t_=(math.cos(TH),math.sin(TH)); n_=(-math.sin(TH),math.cos(TH)); U0=.62+R+TRAVEL      # up the ramp; away from it; start distance from the foot
P=lambda u,h=0.:(YB+u*t_[0]+h*n_[0],Z0B+u*t_[1]+h*n_[1])
who=dict(Bob=('ep005:K',(-2.55,-1.7,0,-35),0),Luna=('ep009:U',(2.55,-1.75,0,-160),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G_):
    K=Kit(G_); K.park(); bpy=K.bpy; from mathutils import Matrix; TT=range(K.F0,K.F0+K.T); wx=K.wood('rampw',(.45,.27,.13),(.72,.50,.29),axis=1,rough=.42); wd=K.wood('dstand',(.18,.09,.04),(.38,.21,.10),axis=1,rough=.45); fe=K.mat('felt',(.50,.03,.03),rough=.95,bump=(160.,.35)); st=K.mat('steel',(.66,.67,.70),rough=.18,metal=1); cl=K.mat('plastic',(.985,.99,.99),rough=.0,trans=1,ior=1.46); wa=K.mat('juice',(1.,.50,.12),rough=0,trans=1,ior=1.333); wh=K.mat('white',(.90,.88,.83),rough=.45); rd=K.mat('redm',(.72,.03,.02),rough=.3,coat=.4); bl=K.mat('bluem',(.03,.17,.48),rough=.3,coat=.4)
    UL=U0+R+.45; r=(TH,0,0); K.box('ramp',(3.55,UL,.12),(0,)+P(UL/2,-.06),wx,.02,r)
    for i,x in enumerate((-1.66,0,1.66)): K.box(f'rail{i}',(.07,UL,.16),(x,)+P(UL/2,.08),wd,.015,r)
    for x in(-1.5,1.5): y,z=P(UL-.35,-.12); K.box(f'leg{x}',(.16,.16,z),(x,y,z/2),wd,.02); y,z=P(.35,-.12); K.box(f'legf{x}',(.16,.16,z+.02),(x,y,z/2),wd,.02)
    K.box('stop',(3.4,.16,.72),(0,)+P(.46,.36),wd,.02,r); K.box('stopf',(3.2,.08,.62),(0,)+P(.58,.36),fe,.02,r)
    X=Matrix.Rotation(math.pi/2,4,'Y')
    for nm,x0,O,cm in(('full',XF,SF,rd),('empty',XE,SE,bl)):
        q=[]; j=K.lathe('jar'+nm,tight([(0,-LJ/2),(R-.02,-LJ/2),(R,-LJ/2+.02),(R,LJ/2-.02),(R-.02,LJ/2),(0,LJ/2),(0,LJ/2-W),(R-W-.01,LJ/2-W),(R-W,LJ/2-W-.01),(R-W,-LJ/2+W+.01),(R-W-.01,-LJ/2+W),(0,-LJ/2+W)]),cl,(0,0,0),128); j.data.transform(X); j.visible_shadow=False; q.append(j)
        for s in(-1,1):
            h=K.lathe(f'hoop{nm}{s}',[(R+.001,s*LJ/2-s*.13-.05),(R+.012,s*LJ/2-s*.13-.045),(R+.012,s*LJ/2-s*.13+.045),(R+.001,s*LJ/2-s*.13+.05)],cm,(0,0,0),128); h.data.transform(X); q.append(h)
        for i in range(4): b=K.box(f'mk{nm}{i}',(LJ-.44,.085,.012),(0,0,0),wh if i else cm,.003); [setattr(v,'co',v.co+K.V((0,0,R+.004))) for v in b.data.vertices]; b.data.transform(Matrix.Rotation(i*math.pi/2,4,'X')); q.append(b)
        if nm=='full':
            rw=R-W+.004; w=K.lathe('water',tight([(0,-LJ/2+W-.004),(rw-.012,-LJ/2+W-.004),(rw,-LJ/2+W+.008),(rw,LJ/2-W-.008),(rw-.012,LJ/2-W+.004),(0,LJ/2-W+.004)]),wa,(0,0,0),128); w.data.transform(X); w.visible_shadow=False
        for f in TT:
            s=at(O,f); y,z=P(U0-s,R+.012)
            for o in q: o.location=(x0,y,z); o.rotation_euler=(s/R+.5,0,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
            if nm=='full': w.location=(x0,y,z); w.keyframe_insert('location',frame=f)
    g=K.cyl('gate',.04,3.7,(0,0,0),st,bev=.006); g.data.transform(X); po=[K.cyl(f'gp{s}',.03,1.9,(s*1.80,)+P(U0-R-.052,.80),st,(TH,0,0),.004) for s in(-1,1)]
    for f in TT: y,z=P(U0-R-.052,R+.012+1.0*sm(REL-1,REL+7,f)); g.location=(0,y,z); g.keyframe_insert('location',frame=f)
def faces(G_,shot): watch(G_,REL+10,True)
if __name__=='__main__': print('grams wall %.0f ends %.0f water %.0f'%(ms,me,mw),'share of slope pull: full %.2f empty %.2f'%(AF,AE),'hits',HF,HE,'time ratio %.2f'%math.sqrt(AF/AE),[(f,round(at(SF,f),2),round(at(SE,f),2)) for f in(50,70,90,HF,110,HE,140)],'top',P(U0+R))
