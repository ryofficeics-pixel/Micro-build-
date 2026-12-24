"""Ep 3: Bob on a craft stick over the edge of a book, a 45 g battery on the short end. Units: 1 = 4 cm; masses in grams."""
import math,os,numpy as np
TH=.045; DROP=1.0; IN,OUT_=-.75,4.25; BAT=-.40      # stick 20 cm x 2.5 cm x 1.8 mm, pivot = book edge at x 0
BOOK='book_hardcover_01_cover42'
def tip(com):
    """rigid-body tipping about the book edge, driven by where Bob really is; returns floor(f,x,y)"""
    x=com[:,0]; g=9.81; ms,mb,mp=5.4,45.,4.5; cs=(IN+OUT_)/2; tmax=math.asin(DROP/OUT_); th=w=0.; H=[]; sub=40; dt=1/30/sub
    I=ms*((OUT_-IN)**2/12+cs**2)+mb*(BAT**2+.6**2+.12)
    for f in range(len(x)):
        for _ in range(sub):
            c,s=math.cos(th),math.sin(th); tq=g*(mp*x[f]+ms*cs*c+mb*(BAT*c+.62*s)); w+=dt*(tq/(I+mp*x[f]**2)-1.2*w); th+=dt*w
            if th<0: th=0.; w=max(w,0)
            if th>tmax: th=tmax; w=-.10*w if w>.15 else 0.
        H.append(th)
    H=np.array(H); k=int(np.argmax(H>.002)); print('TIP starts frame',k+1,'at x cm',round(float(x[k])*4,1),'lands',int(np.argmax(H>=tmax-1e-4))+1,'max deg',round(math.degrees(H.max()),1),'final x cm',round(float(x[-1])*4,1))
    def fl(f,px,py):
        t=H[min(max(f-1,0),len(H)-1)]; return -TH+TH/math.cos(t)-max(px,0)*math.tan(t)+(-min(px,0))*math.tan(t),np.array([math.sin(t),0,math.cos(t)])
    fl.state=H; return fl
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
TAKES=dict(P=dict(N=288,cast=dict(
  Bob=dict(clip='b10',start=100,x=.30,y=0.,world=tip,keys=lambda f:(0,-2+8*sm(70,90,f)*(1-sm(150,180,f)),0)),
  Luna=dict(clip='Neutral_ID',start=60,x=-1.05,y=-.62,heading=math.radians(42+180+18),face=(1,0,0),wide=9,floor=lambda f,x,y:(-TH,np.array([0,0,1.])),keys=lambda f:(8-20*sm(95,120,f)*(1-sm(150,175,f)),6*sm(95,120,f),0)))))
TOP=-TH; BOOKS=[([BOOK],0.,-1,0.)]
SHOTS=dict(P=dict(N=288,who=['Bob','Luna'],bounce=((2.8,-4.6,2.4),(.6,0,.6),300)),
           B=dict(N=60,who=['Luna'],src='v3',close=1,top=-.004,bounce=((.3,-3.2,2.0),(2.7,.1,1.35),165)))
def label():
    from PIL import Image,ImageDraw,ImageFont
    import glob
    w,h=2200,1240; im=Image.new('RGB',(w,h),(18,58,120)); d=ImageDraw.Draw(im); d.rectangle((0,0,w,250),fill=(214,210,200)); d.rectangle((0,250,w,276),fill=(226,120,28))
    fp=[p for p in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/*.otf',recursive=True) if 'Bold' in p]; fp=sorted(fp,key=lambda p:('Inter' not in p,'Italic' in p,len(p)))[0]; F=lambda s:ImageFont.truetype(fp,s)
    per=2*(.66+.44); 
    for c,wd in((.33/per,.66),((.66+.22)/per,.44),((.66+.44+.33)/per,.66),((2*.66+.44+.22)/per,.44)):
        x=c*w; d.text((x,640),'9V',font=F(400 if wd>.5 else 250),fill=(245,242,232),anchor='mm'); d.text((x,960),'ALKALINE' if wd>.5 else '6LR61',font=F(88 if wd>.5 else 78),fill=(245,242,232),anchor='mm'); d.text((x-wd/per*w*.28,130),'+',font=F(170),fill=(30,30,34),anchor='mm'); d.text((x+wd/per*w*.28,130),'\u2013',font=F(170),fill=(30,30,34),anchor='mm')
    p=os.environ['MB_V2_WORK']+'/v4/ep003/label.png'; im.save(p); return p
def set_(G):
    bpy,Vector,Matrix,col,nt,setmat,place,st,shot,F0,PF=(G[k] for k in('bpy','Vector','Matrix','col','nt','setmat','place','st','shot','F0','PF'))
    def obj(name,V,F,m,smooth=True):
        me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in V],[],F); o=bpy.data.objects.new(name,me); col.objects.link(o); me.polygons.foreach_set('use_smooth',[smooth]*len(F)); m and setmat(o,m); return o
    if shot!='B': place(st['eraser'],2.4,2.0,rz=.6)
    piv=bpy.data.objects.new('pivot',None); col.objects.link(piv); piv.location=(0,0,-TH)
    # craft stick
    hw=.3125; xs=[]; n=24; P=[(OUT_-hw+hw*math.cos(a),hw*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,n)]+[(IN+hw+hw*math.cos(a),hw*math.sin(a)) for a in np.linspace(math.pi/2,1.5*math.pi,n)]
    V=[(x,y,z) for z in(0,TH) for x,y in P]; k=len(P); F=[tuple(range(k,2*k)),tuple(range(k-1,-1,-1))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]
    m,t,p=nt('birch'); N_=t.nodes.new; L=t.links.new; tc=N_('ShaderNodeTexCoord'); mp=N_('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.55,9,9); L(tc.outputs['Object'],mp.inputs[0]); a=N_('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=2.2; a.inputs['Detail'].default_value=10; a.inputs['Roughness'].default_value=.66; a.inputs['Distortion'].default_value=.6; L(mp.outputs[0],a.inputs['Vector'])
    r=N_('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.30; e[0].color=(.46,.27,.13,1); e[1].position=.62; e[1].color=(.74,.54,.33,1); L(a.outputs[0],r.inputs[0]); L(r.outputs[0],p.inputs['Base Color']); b=N_('ShaderNodeTexNoise'); mp2=N_('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(2,60,60); L(tc.outputs['Object'],mp2.inputs[0]); L(mp2.outputs[0],b.inputs['Vector']); b.inputs['Scale'].default_value=1.5; b.inputs['Detail'].default_value=6; bu=N_('ShaderNodeBump'); bu.inputs['Strength'].default_value=.35; bu.inputs['Distance'].default_value=.006; L(b.outputs[0],bu.inputs['Height']); L(bu.outputs[0],p.inputs['Normal']); p.inputs['Roughness'].default_value=.62
    stick=obj('stick',V,F,m,False); bv=stick.modifiers.new('b','BEVEL'); bv.width=.010; bv.segments=3; stick.parent=piv
    # 9 V block battery, 26.5 x 17.5 x 48.5 mm
    W_,D_,H_,R_=.66,.44,1.11,.075; pr=[]
    for cx,cy,a0 in((W_/2-R_,-D_/2+R_,-90),(W_/2-R_,D_/2-R_,0),(-W_/2+R_,D_/2-R_,90),(-W_/2+R_,-D_/2+R_,180)): pr+=[(cx+R_*math.cos(math.radians(a0+q)),cy+R_*math.sin(math.radians(a0+q))) for q in np.linspace(0,90,9)]
    pr=[pr[-1]]+pr[:-1]; pr=pr[1:]+pr[:1]; k=len(pr); pr=[(-y,x) for x,y in pr]     # wide face looks along x
    ins=lambda s_:[(x*(1-s_/abs(.33)),y*(1-s_/.33)) for x,y in pr]
    ring=[(pr,.035),(pr,H_-.035)]; V=[(x,y,z) for q,z in ring for x,y in q]; F=[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]
    d=np.r_[0,np.cumsum([math.dist(pr[i],pr[(i+1)%k]) for i in range(k)])]; d/=d[-1]
    m,t,p=nt('label'); im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(label()); t.links.new(im.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.30; p.inputs['Coat Weight'].default_value=.35; p.inputs['Metallic'].default_value=.25
    lab=obj('battery',V,F,m); uv=lab.data.uv_layers.new(name='uv')
    c0=np.array(pr); i0=int(np.argmin(np.where((c0[:,0]>0)&(c0[:,1]<0),c0[:,1],9))); off=d[i0]    # u=0 at the start of a wide face
    for i,f_ in enumerate(lab.data.polygons):
        for li,(u,v) in zip(f_.loop_indices,((d[i],0),(d[i+1],0),(d[i+1],1),(d[i],1))): uv.data[li].uv=(u-off,v)
    m2,t,p=nt('tin'); p.inputs['Metallic'].default_value=1; p.inputs['Base Color'].default_value=(.60,.59,.56,1); p.inputs['Roughness'].default_value=.30; m3,t,p=nt('blackplastic'); p.inputs['Base Color'].default_value=(.02,.02,.022,1); p.inputs['Roughness'].default_value=.45
    parts=[lab]
    for (z0,z1,z2) in((.035,.004,0),(H_-.035,H_-.006,H_)):
        V=[(*q,z0) for q in pr]+[(x*.985,y*.98,z1) for x,y in pr]+[(x*.95,y*.93,z2) for x,y in pr]; F=[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+[(k+i,k+(i+1)%k,2*k+(i+1)%k,2*k+i) for i in range(k)]+[tuple(range(2*k,3*k))]; parts.append(obj('cap',V,F,m2,False))
    def cyl(r0,r1,z0,z1,y,m_,seg=40,name='snap'):
        V=[(r*math.cos(a),y+r*math.sin(a),z) for r,z in((r0,z0),(r1,z1)) for a in np.linspace(0,2*math.pi,seg,endpoint=False)]; F=[(i,(i+1)%seg,seg+(i+1)%seg,seg+i) for i in range(seg)]+[tuple(range(seg,2*seg))]; o=obj(name,V,F,m_,False); b=o.modifiers.new('b','BEVEL'); b.width=.008; b.segments=2; parts.append(o)
    cyl(.10,.10,H_,H_+.012,-.16,m3); cyl(.072,.078,H_+.012,H_+.082,-.16,m2); cyl(.115,.115,H_,H_+.012,.16,m3); cyl(.10,.108,H_+.012,H_+.075,.16,m2,8); cyl(.065,.065,H_+.0752,H_+.0757,.16,m3,8)
    for o in parts: o.parent=piv; o.location=(BAT,0,TH)
    for i,h in enumerate(PF['Bob_world']) if 'Bob_world' in PF.files else (): piv.rotation_euler=(0,float(h),0); piv.keyframe_insert('rotation_euler',frame=i+1)
    if shot=='B':   # her close-up was captured further along x: slide the whole set under her
        keep={o.name for o in bpy.data.objects if o.name.startswith('Luna')}; T=Matrix.Translation((4.15,0,.0)); bpy.context.view_layer.update()
        for o in bpy.data.objects:
            if o.parent is None and o.name not in keep: o.matrix_world=T@o.matrix_world
        piv.location.z+=TH-.004
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a)
    if shot=='B':
        face('Luna',dict(browOuterUpLeft=w((1,0),(8,.2),(16,.9),(60,.8)),browDownRight=w((1,.1),(16,.5),(60,.4)),mouthSmileLeft=w((1,.05),(34,.15),(46,.75),(60,.8)),mouthSmileRight=w((1,.05),(34,.05),(46,.3),(60,.35)),mouthPress=w((1,.15),(16,.5),(34,.4),(46,.1)),cheekSquintLeft=w((1,0),(36,.1),(48,.5)),eyeSquint=w((1,.1),(16,.3),(48,.35)),eyeBlink=blink([10,37])))
        eyes('Luna',dict(gx=w((1,.0),(60,.0)),gy=w((1,.25),(30,.3),(44,.0),(60,0)))); return
    face('Bob',dict(browInnerUp=w((1,.5),(92,.5),(100,1),(150,.5),(200,.2)),eyeWide=w((1,.25),(94,.3),(102,.9),(150,.3)),mouthStretch=w((1,.1),(94,.1),(102,.6),(140,.1)),jawOpen=w((1,.03),(95,.05),(103,.3),(145,.08),(190,.2)),mouthSmile=w((1,0),(150,.1),(185,.8),(288,.9)),eyeBlink=blink([14,60,130,175,230])))
    eyes('Bob',dict(gx=w((1,0),(288,0)),gy=w((1,.5),(94,.6),(104,1.),(150,.5),(200,.1))))
    face('Luna',dict(browInnerUp=w((1,.1),(98,.1),(110,.8),(170,.4)),mouthSmile=w((1,.15),(105,.15),(135,.8),(288,.8)),jawOpen=w((1,0),(100,0),(112,.25),(150,.05)),eyeBlink=blink([25,88,160,240])))
