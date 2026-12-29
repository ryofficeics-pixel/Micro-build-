"""Ep 165: two solid glass rods with a red bead at the tip go down into water and into oil. In water the rod still bends light; the oil bends light exactly as much as the glass, so the rod vanishes and only the bead shows. Units: 1 = 4 cm; z 0 = desk."""
import sys,os,math,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,smooth as sm,watch,glassware,liquid,tight
BOOKS=[]; DESK_Z=0.; TOP=0.; N=540; REL=112; XG=1.12; R,H=.80,1.95; LV=1.36; RR,HR=.17,2.05; ZLO,ZHI=.36,2.20      # glasses, liquid depth, rod size, rod bottom low / high
def zb(f): return ZLO+(ZHI-ZLO)*(1-sm(REL,REL+82,f)+sm(352,424,f)-sm(456,528,f))+.0*f
def lvl(f): return LV+.047*min(1,max(0,(LV+.14-zb(f))/(LV+.14-ZLO)))
who=dict(Bob=('ep005:K',(-2.65,-1.75,0,-30),0),Luna=('ep009:U',(2.60,-1.75,0,-150),0)); bn=((-1.2,-6.4,5.2),(0,-.2,1.8),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); hx=(0,math.pi/2,0); wd=K.wood('base',(.36,.20,.09),(.58,.37,.19),axis=0,rough=.5); wz=K.wood('postw',(.36,.20,.09),(.58,.37,.19),axis=2,rough=.5); br=K.mat('brass',(.80,.56,.20),rough=.2,metal=1); re=K.mat('bead',(.85,.03,.03),rough=.25,coat=.5); cr=K.mat('cream',(.86,.80,.66),rough=.5); wa=K.mat('water',(.80,.93,1.),rough=0,trans=1,ior=1.333); oi=K.mat('oil',(1.,.90,.50),rough=0,trans=1,ior=1.47)
    K.box('tray',(4.1,1.9,.10),(0,0,.05),wd,.03)
    for s in(-1,1): K.box(f'post{s}',(.14,.16,4.75),(s*2.12,.55,2.40),wz,.02); K.box(f'pf{s}',(.44,.7,.12),(s*2.12,.55,.16),wd,.02)
    K.box('beam',(4.6,.20,.18),(0,.55,4.80),wd,.03)
    for i,(x,m) in enumerate(((-XG,wa),(XG,oi))):
        glassware(K,f'glass{i}',(x,0,.10),R,H); wv=lambda f,r,a: .010*math.sin(9*r-.55*f)*math.exp(-1.2*r)*(sm(REL+20,REL+34,f)*(1-sm(REL+84,REL+130,f))+sm(352,364,f)*(1-sm(420,460,f))+sm(474,486,f)); liquid(K,f'liq{i}',(x,0,.10),R,H,lvl,m,wave=wv)
        # rod: outside the liquid it is glass in air; under the surface only the difference to the liquid counts
        g=K.mat(f'rodg{i}',(.97,.99,1.),rough=0,trans=1,ior=1.47); t=g.node_tree; nn=t.nodes.new; p=next(q for q in t.nodes if q.type=='BSDF_PRINCIPLED'); geo=nn('ShaderNodeNewGeometry'); sp=nn('ShaderNodeSeparateXYZ'); t.links.new(geo.outputs['Position'],sp.inputs[0]); lt=nn('ShaderNodeMath'); lt.operation='LESS_THAN'; t.links.new(sp.outputs['Z'],lt.inputs[0]); mx=nn('ShaderNodeMath'); mx.operation='MULTIPLY_ADD'; t.links.new(lt.outputs[0],mx.inputs[0]); mx.inputs[1].default_value=(1.47/1.333 if i==0 else 1.002)-1.47; mx.inputs[2].default_value=1.47; t.links.new(mx.outputs[0],p.inputs['IOR'])
        for f in TT: lt.inputs[1].default_value=.10+.135+lvl(f)-.022; lt.inputs[1].keyframe_insert('default_value',frame=f)
        o=K.lathe(f'rod{i}',tight([(0,.02),(RR*.55,.03),(RR*.9,.09),(RR,.17),(RR,HR-.06),(RR-.04,HR),(0,HR)]),g,(0,0,0),72); o.visible_shadow=False; K.key(o,lambda f,x=x:((x,0,zb(f)),(0,0,0)))
        o=K.lathe(f'bead{i}',[(.115*math.sin(math.pi*q/16),.115*(1-math.cos(math.pi*q/16))-.115) for q in range(17)],re,(0,0,0),40); K.key(o,lambda f,x=x:((x,0,zb(f)-.085),(0,0,0)))
        o=K.lathe(f'cap{i}',[(0,-.16),(RR+.012,-.16),(RR+.05,-.14),(RR+.05,.05),(RR,.09),(.05,.10),(0,.10)],br,(0,0,0),48); K.key(o,lambda f,x=x:((x,0,zb(f)+HR+.02),(0,0,0)))
    bar=K.box('bar',(2.9,.13,.12),(0,0,0),wd,.02); K.key(bar,lambda f:((0,0,zb(f)+HR+.16),(0,0,0)))
    for s in(-1,1):
        K.lathe(f'pul{s}',[(.03,-.05),(.13,-.05),(.15,-.03),(.11,0),(.15,.03),(.13,.05),(.03,.05),(.03,-.05)],br,(s*.62,0,4.80),36,(math.pi/2,0,0)); K.box(f'ph{s}',(.07,.50,.07),(s*.62,.23,4.80),br,.01); V=[]
        for f in TT:
            V.append([(s*.75+.013*math.cos(t),.013*math.sin(t),z) for z in(zb(f)+HR+.20,4.80) for t in(.8,2.4,4.0,5.5)])
        o=K.mesh(f'str{s}',V[0],[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)],cr); K.anim(o,V)
def faces(G,shot): watch(G,REL+60,True)
if __name__=='__main__': print([(f,round(zb(f),2),round(lvl(f),3)) for f in range(100,540,20)])
