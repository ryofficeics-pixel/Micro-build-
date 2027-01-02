"""Ep 17: a cork with two forks stands on a pencil tip by one pin; Luna stands on the cork. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm,strip,rot,ride
BOOKS=[]; DESK_Z=0.; TOP=0.; ZP=4.45; P0=np.array([0,0,ZP]); DROP=math.radians(38); SPL=math.radians(16); LF=4.75; CB,CT=ZP+.09,ZP+.95; SLOW=2.5
# masses (g) and heights (cm) relative to the tip: fork centre of mass 2.45 units from the tine tips
FK=45.; out=2.45-.35; zf=(.52-out*math.sin(DROP))*4; rf=(out*math.cos(DROP)+.1)*4; M=2*FK+4.2+3.9; ZC=(2*FK*zf+4.2*2.1+3.9*((.95+.85)*4))/M; I=2*FK*(zf**2+rf**2+(LF*4)**2/12)+4.2*5+3.9*(7.4**2); W=math.sqrt(-M*981*ZC/I)/30/SLOW
def sway(shot):
    A={'H':.030,'N':.15,'E':.03}[shot]
    def f(q):
        a=A*math.sin(W*(q-4)) if shot!='N' else (.02*math.sin(W*q) if q<16 else .02*math.sin(W*16)*0+A*math.exp(-(q-16)/170)*math.sin(W*(q-16))*sm(16,22,q)+.02*math.sin(W*16)*(1-sm(16,40,q)))
        return rot(P0,(0,0,1),.10*math.sin(q*.017))@rot(P0,(0,1,0),a)@rot(P0,(1,0,0),.35*A*math.sin(W*1.13*q+1))
    return f
bn=((-1.6,-6.0,4.6),(0,0,4.6),320); lu=('ep009:U',(0,0,CT,-70),0)
SHOTS=dict(H=dict(N=130,who=['Bob','Luna'],cast=dict(Luna=lu,Bob=('ep005:K',(1.9,-1.35,0,150),0)),carry=dict(Luna=sway('H')),bounce=bn),
 N=dict(N=130,who=['Bob','Luna'],cast=dict(Luna=lu,Bob=('ep005:K',(1.9,-1.35,0,150),0)),carry=dict(Luna=sway('N')),bounce=bn))
def fork(K,sg,m):
    """dinner fork built along +u from the tine tips; stuck .35 deep in the cork, handle out and down"""
    u=np.array([sg*math.cos(DROP)*math.cos(SPL),-math.cos(DROP)*math.sin(SPL),-math.sin(DROP)]); s=np.cross([0,0,1.],u); s/=np.linalg.norm(s); v=np.cross(u,s); O=np.array([sg*.10,-.02,CB+.52])-u*.30; at=lambda x,y,z:O+u*x+s*y+v*z; L=[]
    cz=lambda x:.11*math.sin(min(1,x/1.5)*math.pi)-.10*sm(1.4,2.0,x)+.16*sm(2.0,4.4,x)*math.sin((x-2.0)/2.75*math.pi) if x<4.75 else 0
    for k in range(4):
        y=(k-1.5)*.145; X_=np.linspace(0,1.15,18); L.append(strip(K,f'fork_t{k}{sg}',[at(x,y*(1-.05*(1-x)),cz(x)) for x in X_],.035+.05*np.minimum(1,X_/.35),.030+.025*np.minimum(1,X_/.3),m,v,8,.7))
    X_=np.concatenate([np.linspace(1.05,2.0,16),np.linspace(2.06,LF,30)]); wd=np.interp(X_,[1.05,1.2,1.4,1.7,1.95,2.3,3.4,4.3,4.6,4.75],[.50,.52,.46,.25,.13,.115,.16,.27,.24,.05]); th=np.interp(X_,[1.05,1.6,2.0,2.6,4.3,4.75],[.045,.07,.095,.085,.06,.03]); L.append(strip(K,f'fork_h{sg}',[at(x,0,cz(x)) for x in X_],wd,th,m,v,12,.8)); return L
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); mv=sway(shot); st=K.mat('silverware',(.72,.71,.69),rough=.16,metal=1,bump=(14,.02)); L=fork(K,1,st)+fork(K,-1,st)
    # cork: speckled, slightly tapered, with pits
    m,t,p=K.nt('cork'); n=t.nodes.new; k=t.links.new; tc=n('ShaderNodeTexCoord'); vo=n('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=9; no=n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=22; k(tc.outputs['Object'],vo.inputs['Vector']); k(tc.outputs['Object'],no.inputs['Vector']); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.32; e[0].color=(.22,.10,.04,1); e[1].position=.55; e[1].color=(.62,.40,.21,1); k(no.outputs[0],r.inputs[0]); k(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.85; b=n('ShaderNodeBump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.02; k(no.outputs[0],b.inputs['Height']); k(b.outputs[0],p.inputs['Normal'])
    h=CT-CB; c=K.lathe('cork',[(0,0),(.262,0),(.275,.02),(.29,h*.5),(.285,h-.02),(.27,h),(0,h)],m); c.data.transform(K.M.Translation((0,0,CB))); pin=K.cyl('pin',.014,.30,(0,0,ZP+.15),st,bev=0,n=12); L+= [c,pin]; ride(K,L,mv)
    # pencil standing in a wooden block
    wd=K.wood('lime',(.62,.42,.22),(.82,.64,.40),2,rough=.5); pt=K.mat('pencilpaint',(.02,.16,.30),rough=.25,coat=.8); gr=K.mat('graphite',(.05,.05,.055),rough=.35,metal=.4); K.box('block',(1.5,1.5,.62),(0,0,.31),K.wood('blockw',(.33,.18,.08),(.55,.33,.16),0),.05)
    a=[(math.cos(i*math.pi/3),math.sin(i*math.pi/3)) for i in range(6)]; V=[(x*.10*1.0,y*.10,z) for z in(.3,ZP-.62) for x,y in a]; K.mesh('pencil_body',V,[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)],pt,smooth=False) if 'smooth' in K.mesh.__code__.co_varnames else K.mesh('pencil_body',V,[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)],pt)
    K.lathe('pencil_cone',[(.098,ZP-.64),(.028,ZP-.15)],wd); K.lathe('pencil_lead',[(.029,ZP-.155),(.010,ZP-.004),(0,ZP)],gr)
    print('COM cm below tip',round(-ZC,2),'mass',M,'sway period s real',round(2*math.pi/(W*30*SLOW),2),'frames',round(2*math.pi/W))
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); n=shot=='N'
    face('Bob',dict(browInnerUp=w((1,.4),(50,.8),(108,.6)),eyeWide=w((1,.2),(50,.6),(108,.3)),jawOpen=w((1,.02),(40,.20 if n else .08),(108,.05)),mouthSmile=w((1,.2),(70,.3),(108,.8)),eyeBlink=blink([22,64,98])))
    face('Luna',dict(browInnerUp=w((1,.2),(40,.8 if n else .4),(108,.3)),eyeWide=w((1,.1),(34,.7 if n else .2),(80,.2)),jawOpen=w((1,0),(36,.18 if n else .02),(70,.03)),mouthSmile=w((1,.4),(40,.2 if n else .5),(90,.8)),eyeBlink=blink([12,58,96])))
