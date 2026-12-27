"""Ep 71: the same ice cube in a plain glass and in a vacuum flask (double glass, no air between, silvered with a clear strip to look in). An hour and a half in time lapse. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,watch,glassware,liquid,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=290; T0=40; T1=250; HOURS=1.6; RG,HG=.80,2.5; FLR=.14; RI=RG-.045; AR=math.pi*RI**2; S0=1.02; B=.40; GX=1.30; TA=22.; INL=60.      # last: strength of the light in the flask
MASS=917*(S0*.04)**3; QL=MASS*334000      # kg, J
AREA=2*math.pi*(RG*.04)*(HG*.04)+2*math.pi*(RG*.04)**2; UP,CORK=6.2,.006      # wall of the plain glass W/m2K; loss through a cork W/K
UV=5.67e-8*4*(284.**3)/(1/.04+1/.04-1)*1.0; WINDOW=.16; UV=UV*(1-WINDOW)+4.4*WINDOW      # vacuum jacket: only radiation, silver 4 % emissive; the clear strip lets more through
PW=dict(plain=(UP*AREA+CORK)*TA,flask=(UV*AREA*.9+CORK)*TA)
def state(c,f):
    """side of the cube, its bottom above the vessel floor, water surface above the floor"""
    t=min(1,max(0,(f-T0)/(T1-T0)))*HOURS*3600; m=max(0,1-PW[c]*t/QL); s=S0*max(m,1e-6)**(1/3); W=.917*S0**3*(1-m); d=W/AR
    # resting on the floor: water stands round the cube; floats once the depth would exceed .917 s
    lv=W/(AR-s*s) if m>0 else d
    if lv>=.917*s: lv=(W+.917*s**3)/AR; return s,lv-.917*s,lv
    return s,0.,lv
who=dict(Bob=('ep005:K',(-2.35,-1.75,0,-50),0),Luna=('ep009:U',(2.45,-1.75,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def arcwall(K,name,r,z0,z1,m,gap,rb):
    """silver on the inside of the jacket, open over +-gap toward the viewer; closed round bottom"""
    a=np.linspace(-math.pi/2+gap,1.5*math.pi-gap,80); L=[(r,z1),(r,z0+rb)]+[(r-rb+rb*math.cos(t),z0+rb-rb*math.sin(t)) for t in np.linspace(.2,math.pi/2,7)]; V=[(q*math.cos(t),q*math.sin(t),z) for q,z in L for t in a]; k=len(a); return K.mesh(name,V,[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(len(L)-1) for j in range(k-1)],m)
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); wt=K.mat('water',(.86,.95,.98),rough=0,trans=1,ior=1.333); ic=K.mat('ice',(.90,.96,1.),rough=.05,trans=1,ior=1.31,bump=(6.,.12)); wd=K.wood('stand',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); ck=K.mat('cork',(.55,.36,.20),rough=.9,noise=None,bump=(30.,.25)); sv=K.mat('silver',(.93,.93,.92),rough=.16,metal=1); gl=K.mat('jacket',(.97,.99,.985),rough=0,trans=1,ior=1.47); hd=K.mat('hand',(.05,.05,.06),rough=.5)
    for c,x in(('plain',-GX),('flask',GX)):
        glassware(K,c+'glass',(x,0,B),RG,HG); s=lambda f:state(c,f); liquid(K,c+'water',(x,0,B),RG,HG,lambda f:max(s(f)[2],1e-3),wt); K.lathe(c+'cork',[(0,B+HG-.30),(RG-.10,B+HG-.30),(RG-.04,B+HG+.02),(RG+.02,B+HG+.30),(RG-.02,B+HG+.34),(0,B+HG+.34)],ck,(x,0,0),64)
        o=K.box(c+'ice',(S0,)*3,(0,0,0),ic,.10,seg=5)
        for f in TT:
            q,z,l=s(f); w=(z>0)*.05; o.scale=(q/S0,)*3; o.location=(x+w*.6*math.sin(f*.05),0,B+FLR+.004+z+q/2); o.rotation_euler=(w*math.sin(f*.07),w*math.cos(f*.06),.5+w*math.sin(f*.02)*4); o.keyframe_insert('scale',frame=f); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        r=1.15 if c=='flask' else .95; K.cyl(c+'base',r,.18,(x,0,.09),wd,bev=.03); K.cyl(c+'pad',.45,B-.18,(x,0,(B+.18)/2),ck,bev=.01)
    # outer glass of the flask, melted onto the inner one at the rim; silver in the gap
    RO=1.04; K.lathe('outer',tight([(0,.20),(RO-.14,.21),(RO-.03,.27),(RO,.38),(RO,B+HG-.16),(RO-.06,B+HG-.05),(RG+.03,B+HG),(RG+.026,B+HG-.05),(RO-.09,B+HG-.10),(RO-.045,B+HG-.20),(RO-.045,.40),(RO-.075,.31),(RO-.16,.255),(0,.245)]),gl,(GX,0,0),72).visible_shadow=False
    ga=math.radians(180*WINDOW)
    for n,r,z0 in(('silverin',RG+.022,B-.02),('silverout',RO-.052,.262)): o=arcwall(K,n,r,z0,B+HG-.12,sv,ga,.12); o.location=(GX,0,0)
    # daylight that the open neck and the clear strip would let in, as a soft light under the cork
    li=bpy.data.lights.new('inside','AREA'); li.shape='DISK'; li.size=1.1; li.energy=INL; li.color=(1.,.96,.90); lo=bpy.data.objects.new('inside',li); K.col.objects.link(lo); lo.location=(GX,0,B+HG-.34); lo.visible_camera=False; lo.visible_transmission=False
    # clock behind: one turn of the hand is one hour
    CZ=4.05; cx=(0,1.15,CZ); K.cyl('dial',.95,.10,cx,K.mat('dialw',(.90,.89,.85),rough=.5),(math.pi/2,0,0)); K.lathe('dialrim',[(.94,-.09),(1.04,-.09),(1.06,0),(1.04,.09),(.94,.09)],K.mat('steel',(.72,.72,.74),rough=.25,metal=1),cx,72,(math.pi/2,0,0)); K.box('clockfoot',(1.0,.8,.16),(0,1.35,.08),wd,.03); K.box('clockpost',(.16,.14,CZ-.95),(0,1.30,(CZ-.95)/2),wd,.02)
    for i in range(12): t=i*math.pi/6; K.box(f'tick{i}',(.05 if i%3==0 else .025,.012,.18 if i%3==0 else .10),(.80*math.sin(t),1.09,CZ+.80*math.cos(t)),hd,.002,(0,t,0))
    for n,L,w,k in(('minute',.70,.045,1.),('hour',.46,.07,1/12)):
        h=K.box(n,(w,.018,L),(0,0,0),hd,.004)
        for v in h.data.vertices: v.co.z+=L/2-.08
        for f in TT: u=min(1,max(0,(f-T0)/(T1-T0)))*HOURS; h.location=(0,1.075-(.02 if n=='minute' else 0),CZ); h.rotation_euler=(0,2*math.pi*u*k+(2*math.pi*9/12 if n=='hour' else 0),0); h.keyframe_insert('rotation_euler',frame=f)
def faces(G,shot): watch(G,150,True)
if __name__=='__main__':
    print('ice %.0f g'%(MASS*1000),'heat in W',{c:round(v,2) for c,v in PW.items()},'hours to melt',{c:round(QL/v/3600,1) for c,v in PW.items()},'U flask %.2f'%UV)
    for f in range(0,290,30): print(f,*('%s side %.2f bottom %.2f water %.2f |'%((c,)+state(c,f)) for c in PW))
