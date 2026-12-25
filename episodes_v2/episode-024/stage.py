"""Ep 24: the cloth is whipped away under the tin that Bob stands on. Units: 1 = 4 cm; z 0 = desk. Friction solved, shown SLOW times slower."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,rot
BOOKS=[]; DESK_Z=0.; TOP=0.; SLOW=40.; DT=1/30/SLOW; T0=18; MU=.25; MD=.30; RT=.92; HT=1.0; XL,XR,YH=-2.6,2.9,1.75; AC=160.; VM=4.; TC=.022
def solve():
    """cm-free SI: cloth speeds up at AC m/s2 to VM; tin is dragged by friction while any cloth is under it, then brakes on the desk. Returns cloth and tin shift per frame (units), time of contact"""
    F=np.arange(-39,200); D=[];Q=[];d=v=x=w=0.; tc=0.; mx=0
    for f in F:
        D.append(d/.04); Q.append(x/.04)
        if f<T0: continue
        for s in range(20):
            h=DT/20; v=min(VM,v+AC*h); d+=v*h; on=(XL*.04+d)<x+RT*.04
            if on: w+=(MU*9.81*h if v>w else 0); tc+=h
            else: w=max(0,w-MD*9.81*h)
            x+=w*h
    return np.array(D),np.array(Q),tc
D_,Q_,TCON=solve(); ix=lambda f:int(min(max(f+39,0),len(D_)-1)); END=float(Q_[-1])
def shift(shot): return (lambda f:0.) if shot=='H' else ((lambda f:END) if shot=='E' else (lambda f:float(Q_[ix(f)])))
def drop(shot,f): return .03 if shot=='H' else (0. if shot=='E' else .03*(1-sm(0,.5,float(D_[ix(f)])+XL-(-RT)-.6)))
def mot(shot):
    s=shift(shot)
    def m(f):
        a=0.
        if shot=='T': t=f-T0; a=-.012*math.exp(-max(0,t)/60)*math.sin(max(0,t)*.11)
        q=np.eye(4); q[0,3]=s(f); q[2,3]=drop(shot,f); return rot((s(f),0,0),(0,1,0),a)@q
    return m
who=dict(Bob=('ep005:K',(0,.05,HT,-60),0),Luna=('ep009:U',(-1.72,-2.15,0,62),0)); bn=((-1.2,-6.,3.6),(0,-.2,1.6),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,carry=dict(Bob=mot(s)),bounce=bn) for s,n in(('H',130),('T',150),('E',108))}
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); mv=mot(shot)
    tin=K.mat('tinplate',(.66,.66,.67),rough=.24,metal=1,bump=(20,.04)); lab=K.mat('label',(.04,.22,.28),rough=.45,coat=.2); cr=K.mat('cream',(.84,.76,.58),rough=.5)
    P=[(0,.03),(RT-.06,.03),(RT-.05,0),(RT-.005,0),(RT,.02),(RT,.05),(RT-.025,.07),(RT-.025,HT-.07),(RT,HT-.05),(RT,HT-.02),(RT-.005,HT),(RT-.05,HT),(RT-.06,HT-.03),(RT*.62,HT-.03),(RT*.60,HT-.045),(0,HT-.045)]
    L=[K.lathe('tin',props.tight(P),tin),K.lathe('tinlabel',[(RT-.022,.10),(RT-.018,.11),(RT-.018,HT-.11),(RT-.022,HT-.10)],lab),K.lathe('tinband',[(RT-.017,.36),(RT-.014,.365),(RT-.014,.64),(RT-.017,.645)],cr)]; props.ride(K,L,mv)
    if shot=='E': return
    # cloth: gingham, hem, flat under the tin, trailing edge whips
    m,t,p=K.nt('gingham'); n=t.nodes.new; k=t.links.new; at=n('ShaderNodeAttribute'); at.attribute_name='uvw'; sx=n('ShaderNodeSeparateXYZ'); k(at.outputs['Vector'],sx.inputs[0]); H=[]
    for ax in(0,1): a=n('ShaderNodeMath'); a.operation='MULTIPLY'; a.inputs[1].default_value=2.2; k(sx.outputs[ax],a.inputs[0]); b=n('ShaderNodeMath'); b.operation='FRACT'; k(a.outputs[0],b.inputs[0]); c=n('ShaderNodeMath'); c.operation='GREATER_THAN'; c.inputs[1].default_value=.5; k(b.outputs[0],c.inputs[0]); H.append(c)
    s=n('ShaderNodeMath'); s.operation='ADD'; k(H[0].outputs[0],s.inputs[0]); k(H[1].outputs[0],s.inputs[1]); h=n('ShaderNodeMath'); h.operation='MULTIPLY'; h.inputs[1].default_value=.5; k(s.outputs[0],h.inputs[0]); r=n('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements; e[0].color=(.86,.82,.74,1); e[1].position=.9; e[1].color=(.50,.03,.03,1); q=e.new(.4); q.color=(.66,.27,.23,1); k(h.outputs[0],r.inputs[0]); k(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.9
    vo=n('ShaderNodeTexNoise'); vo.inputs['Scale'].default_value=260; k(at.outputs['Vector'],vo.inputs['Vector']); bb=n('ShaderNodeBump'); bb.inputs['Strength'].default_value=.25; bb.inputs['Distance'].default_value=.01; k(vo.outputs[0],bb.inputs['Height']); k(bb.outputs[0],p.inputs['Normal'])
    nx,ny=130,70; X_=np.linspace(XL,XR,nx); Y_=np.linspace(-YH,YH,ny); gx,gy=np.meshgrid(X_,Y_,indexing='ij'); fr=[]
    for f in range(K.F0,K.F0+K.T):
        d=float(D_[ix(f)]) if shot=='T' else 0.; x=gx+d; dist=gx-XL; t=max(0,f-T0) if shot=='T' else 0
        z=.014+.018*np.maximum(0,np.sin(gx*3.1+gy*1.3))*np.maximum(0,np.sin(gy*2.2-.6))*(1-sm(0,20,t))
        am=sm(2,34,t); z=z+am*(.42*np.exp(-dist/.75)*(.55+.45*np.sin(dist*5.2-t*.34+gy*.8))+.05*np.exp(-dist/2.2)*(1+np.sin(dist*8-t*.5+gy*1.7)))
        lead=am*.05*(1+np.sin(gy*6+t*.2))*sm(1.4,2.9,gx); z=z+lead; rr=np.sqrt((x-float(Q_[ix(f)])*(shot=='T'))**2+gy**2); z=np.where(rr<RT+.03,.014,.014+(z-.014)*sm(RT+.03,RT+.55,rr)); fr.append(np.stack([x,gy+am*.03*np.sin(dist*3-t*.2),z],-1).reshape(-1,3))
    o=K.mesh('cloth',fr[0],[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)],m); a=o.data.attributes.new('uvw','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.stack([gx,gy,gx*0],-1).reshape(-1).astype('f4')); K.anim(o,fr); sd=o.modifiers.new('s','SOLIDIFY'); sd.thickness=.022; sd.offset=0
    print('CONTACT real s',round(TCON,4),'total slip cm',round(END*4,2),'frames',round(TCON/DT))
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); T=shot=='T'
    face('Bob',dict(browInnerUp=w((1,.7),(T0,.8),(T0+20,1),(120,.5)),eyeWide=w((1,.3),(T0,.4),(T0+14,1 if T else .3),(110,.3)),jawOpen=w((1,.03),(T0+8,.05),(T0+26,.40 if T else .05),(110,.06)),mouthSmile=w((1,.0),(90,.2),(130,.9)) if shot!='E' else w((1,.8),(60,1.)),eyeBlink=blink([10,84,124])))
    face('Luna',dict(browInnerUp=w((1,.2),(46,.4),(108,.3)),eyeWide=w((1,.1),(46,.3),(90,.2)),mouthSmile=w((1,.6),(50,.7),(100,1.)),eyeBlink=blink([12,62,98])))
