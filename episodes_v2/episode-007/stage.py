"""Ep 7: a wooden block about 32 times Bob's weight, stuck on the desk, then rolling on round pencils. Units: 1 = 4 cm; z 0 = desk."""
import math,os,numpy as np
BOOKS=[]; DESK_Z=0.; TOP=0.
L,WD,HT,RP=1.9,1.4,1.3,.094             # block 7.6 x 5.6 x 5.2 cm of soft beech (0.65 g/cm3: 144 g); round pencils 7.5 mm thick
X0=-1.45; HZ=.92; LY=0.                  # where his palms (= the back of the block) start, and how high
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
deck=lambda z:(lambda f,x,y:(z,np.array([0,0,1.])))
TAKES=dict(
 S=dict(N=72,cast=dict(Bob=dict(clip='push4',start=94,speed=.17,x=0,y=0,aim=0,lift=27,push=dict(x=X0,z=1.03,gap=.17,stuck=1,bend=.0,heave=lambda f:(.035*math.sin(f*.21)+.012*math.sin(f*.9),0,-.02*math.sin(f*.21+.6))),curl=(8,10,6),keys=lambda f:(-30,58,0)),
                       Luna=dict(clip='Neutral_ID',start=60,x=1.25,y=.35,stand=(1.25,.35),aim=-140,wide=9,keys=lambda f:(0,8,0)))),
 R=dict(N=150,cast=dict(Bob=dict(clip='push1',start=61,x=0,y=0,bob=.15,lift=lambda f:36-20*sm(45,95,f),push=dict(x=X0,z=HZ,bend=.0),curl=(8,10,6),keys=lambda f:(-24,14+14*sm(45,95,f),0)),
                        Luna=dict(clip='Neutral_ID',start=250,x=X0+1.05,y=0,stand=(X0+1.05,0),aim=-55,wide=10,ride=1,floor=deck(HT+2*RP),keys=lambda f:(-20*sm(70,100,f),4+8*sm(70,100,f),0)))))
bn=((1.8,-4.8,2.6),(0,0,.9),300)
SHOTS=dict(S=dict(N=72,who=['Bob','Luna'],bounce=bn),R=dict(N=150,who=['Bob','Luna'],bounce=bn),B=dict(N=60,who=['Luna'],src='v3',close=1,bounce=((.3,-3.2,2.0),(2.7,.1,1.35),165)))
ROLL=[.86,1.27,1.68]+[2.12+.42*i for i in range(5)]      # pencils, measured from the back of the block at the start
COL=[(.75,.06,.04),(.03,.20,.50),(.86,.52,.04),(.05,.33,.14),(.70,.10,.22),(.04,.36,.42),(.80,.30,.03),(.25,.10,.40)]
def rollers(px):
    """no slip: a pencil under the block moves half as far as the block; free ones lie still"""
    x=np.array(ROLL)+px[0]; out=[x.copy()]
    for a,b in zip(px[:-1],px[1:]): on=(x>=a)&(x<=a+L); x=x+on*(b-a)/2; out.append(x.copy())
    return np.array(out)
def set_(G):
    bpy,Vector,Matrix,col_,nt,place,st,shot,F0,ts,T_,PF,lin,img,PH=(G[k] for k in('bpy','Vector','Matrix','col','nt','place','st','shot','F0','ts','T','PF','lin','img','PH')); import bmesh
    def obj(name,bm,m,smooth=True):
        me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); col_.objects.link(o); me.polygons.foreach_set('use_smooth',[smooth]*len(me.polygons)); me.materials.append(m) if m else None; return o
    if shot=='B':
        T=Matrix.Translation((4.3,0,0)); bpy.context.view_layer.update()
        for o in bpy.data.objects:
            if o.parent is None and not o.name.startswith('Luna'): o.matrix_world=T@o.matrix_world
        return
    place(st['eraser'],3.9,-2.9,rz=.5); place(st['pencil_new_a'],-7.4,3.6,rz=1.3); place(st['pencil_used'],7.8,3.2,rz=1.1); place(st['pen_fancy'],-5.9,4.6,rz=1.2)
    for k in('saucer_circular_03','cup_small_01'): place(ts[k],7.0,6.4,rz=-.6,z=None if k[0]=='s' else .22)
    bpy.data.objects['tea'].location=(2.0,12.0,0)
    # beech block: worn edges, real grain, printed letter on the side
    m,t,p=nt('beech'); n=t.nodes.new; K=t.links.new; tc=n('ShaderNodeTexCoord'); mp=n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.5,5.5,5.5); K(tc.outputs['Object'],mp.inputs[0]); w=n('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=2.2; w.inputs['Detail'].default_value=9; w.inputs['Roughness'].default_value=.62; w.inputs['Distortion'].default_value=.5; K(mp.outputs[0],w.inputs[0])
    r=n('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[0].color=(.40,.215,.09,1); r.color_ramp.elements[1].position=.68; r.color_ramp.elements[1].color=(.70,.46,.245,1); K(w.outputs[0],r.inputs[0])
    m2=n('ShaderNodeMapping'); m2.inputs['Scale'].default_value=(2.,34,34); K(tc.outputs['Object'],m2.inputs[0]); fl=n('ShaderNodeTexNoise'); fl.inputs['Scale'].default_value=1.6; fl.inputs['Detail'].default_value=4; K(m2.outputs[0],fl.inputs[0]); fr=n('ShaderNodeValToRGB'); fr.color_ramp.elements[0].position=.30; fr.color_ramp.elements[0].color=(.55,.48,.42,1); fr.color_ramp.elements[1].position=.46; fr.color_ramp.elements[1].color=(1,1,1,1); K(fl.outputs[0],fr.inputs[0])
    mx=n('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; ci=[q for q in mx.inputs if q.type=='RGBA']; K(r.outputs[0],ci[0]); K(fr.outputs[0],ci[1]); K(next(q for q in mx.outputs if q.type=='RGBA'),p.inputs['Base Color']); p.inputs['Roughness'].default_value=.52; b=n('ShaderNodeBump'); b.inputs['Strength'].default_value=.18; b.inputs['Distance'].default_value=.01; K(fl.outputs[0],b.inputs['Height']); K(b.outputs[0],p.inputs['Normal'])
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,verts=bm.verts,vec=(L,WD,HT)); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.05,segments=5,affect='EDGES',profile=.5); block=obj('block',bm,m); mod=block.modifiers.new('n','WEIGHTED_NORMAL')
    px=np.asarray(PF['push_x'],float); up=2*RP if shot=='R' else 0.; f_=lambda f:int(min(max(f-1,0),len(px)-1))
    for f in range(F0,F0+T_):
        block.location=(px[f_(f)]+L/2,LY,HT/2+up); block.keyframe_insert('location',frame=f)
    # round pencils: lacquer, bare wood cone, lead
    x=rollers(px) if shot=='R' else None; R=np.random.default_rng(5)
    def mat_(name,c,rough,coat=0):
        m,t,p=nt(name); p.inputs['Base Color'].default_value=(*c,1); p.inputs['Roughness'].default_value=rough; p.inputs['Coat Weight'].default_value=coat; p.inputs['Coat Roughness'].default_value=.12; return m
    wood=mat_('cone',(.62,.40,.20),.7); lead=mat_('lead',(.03,.03,.033),.35)
    for i,c in enumerate(COL):
        ln=R.uniform(3.0,3.7); pr=[(-ln/2,0,1),(-ln/2,RP*.24,1),(-ln/2,RP*.25,2),(-ln/2,RP*.93,2),(-ln/2+.012,RP,0),(ln/2-.42,RP,0),(ln/2-.42+.004,RP*.985,2),(ln/2-.09,RP*.24,2),(ln/2-.085,RP*.23,1),(ln/2,.006,1)]
        bm=bmesh.new(); rg=[[bm.verts.new((r_*math.cos(a),y,r_*math.sin(a))) for a in np.linspace(0,2*math.pi,40,endpoint=False)] for y,r_,_ in pr]
        for a_,b_,q in zip(rg[:-1],rg[1:],pr[1:]):
            for j in range(40): fc=bm.faces.new((a_[j],b_[j],b_[(j+1)%40],a_[(j+1)%40])); fc.material_index=q[2]
        o=obj('pencil%d'%i,bm,mat_('lac%d'%i,c,.35,.7)); o.data.materials.append(lead); o.data.materials.append(wood); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); y0=R.uniform(-.12,.12); flip=math.pi*(i%3==1)
        if shot=='R':
            for f in range(F0,F0+T_):
                k=f_(f); o.location=(x[k,i],LY+y0,RP); o.rotation_euler=(0,(x[k,i]-x[0,i])/RP+i,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
            if flip: o.scale=(1,-1,1)
        else:      # waiting in a loose heap at the side
            o.location=(3.3+.23*(i%5)+(.11 if i>4 else 0),1.5+y0*2,RP+(.165 if i>4 else 0)); o.rotation_euler=(0,i,0 if i>4 else 0)
    if shot=='R':
        k_=[(x[k]>=px[k])&(x[k]<=px[k]+L) for k in range(len(px))]; c=[px[k]+L/2 for k in range(len(px))]; print('ROLLERS under',[int(q.sum()) for q in k_][::15],'behind centre',min(int((x[k][k_[k]]<c[k]).sum()) for k in range(len(px))),'ahead',min(int((x[k][k_[k]]>c[k]).sum()) for k in range(len(px))),'left behind',int((x[-1]<px[-1]).sum()),'travel',round(px[-1]-px[0],2))
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    if shot=='B':
        face('Luna',dict(browInnerUp=w((1,.1),(12,.3),(40,.7),(60,.5)),browOuterUpLeft=w((1,.1),(30,.6),(60,.5)),mouthPress=w((1,.3),(18,.5),(40,.1)),mouthSmileLeft=w((1,.1),(34,.3),(60,.8)),mouthSmileRight=w((1,.0),(40,.2),(60,.5)),eyeSquint=w((1,.2),(48,.3)),eyeBlink=blink([14,38])))
        eyes('Luna',dict(gx=w((1,.0),(60,.0)),gy=w((1,.1),(20,.3),(44,.0),(60,.0)))); return
    strain=1. if shot=='S' else .45
    face('Bob',dict(browDownLeft=w((1,.7*strain),(150,.6*strain)),browDownRight=w((1,.7*strain),(150,.6*strain)),eyeSquint=w((1,.6*strain),(150,.4*strain)),mouthPress=w((1,.6*strain),(60,.8*strain),(150,.2)),cheekPuff=w((1,.3*strain),(40,.7*strain),(72,.4*strain)),mouthSmile=w((1,0),(60,0 if shot=='S' else .5),(150,0 if shot=='S' else .8)),eyeBlink=blink([30,75,118])))
    face('Luna',dict(mouthSmile=w((1,.1),(60,.15 if shot=='S' else .7),(150,.8)),browInnerUp=w((1,.4),(60,.6),(150,.3)),eyeBlink=blink([24,66,110,142])))
def peek(bpy,D,take):
    px=D['push_x']; up=2*RP if take=='R' else 0; bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(L,WD,HT)
    for f in range(1,len(px)+1): o.location=(px[f-1]+L/2,LY,HT/2+up); o.keyframe_insert('location',frame=f)
