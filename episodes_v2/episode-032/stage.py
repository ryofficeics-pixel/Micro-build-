"""Ep 32: steel and cork on threads of the same length swing together; a thread a quarter as long swings twice as fast. Both solved with air drag, shown SLOW times slower. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); import props; from props import Kit,smooth as sm
BOOKS=[]; DESK_Z=0.; TOP=0.; HR=2.75; XP=1.12; RB=.20; LL=2.0; SLOW=4.; A0=.46; START=12
who=dict(Bob=('ep005:K',(-2.05,-1.35,0,-55),0),Luna=('ep009:U',(2.05,-1.30,0,-140),0)); bn=((-1.2,-6.6,4.2),(0,-.2,1.2),300)
SHOTS={s:dict(N=n,who=['Bob','Luna'],cast=who,bounce=bn) for s,n in(('H',160),('T',150))}
MASS=dict(steel=7850,cork=200)
def swing(L,rho,f0=START,n=240):
    """pendulum with quadratic air drag on the ball; L in units. angle'' = -g/L sin - drag/m"""
    l=L*.04; r=RB*.04; m=rho*4/3*math.pi*r**3; k=.5*1.2*.47*math.pi*r*r/m; q,w=-A0,0.; dt=1/30/SLOW/40; out=[]
    for f in range(-39,n-39):
        out.append(q)
        if f<f0: continue
        for _ in range(40): w+=(-9.81/l*math.sin(q)-k*l*w*abs(w))*dt; q+=w*dt
    return np.array(out)
def set_(G):
    K=Kit(G); bpy=K.bpy; shot=G['shot']; K.park(); wd=K.wood('beech',(.50,.30,.14),(.76,.55,.32),axis=2,rough=.5,scale=1.); wx=K.wood('beechx',(.50,.30,.14),(.76,.55,.32),axis=0,rough=.5,scale=1.); st=K.mat('steelball',(.72,.73,.75),rough=.10,metal=1); th=K.mat('thread',(.80,.76,.66),rough=.9); br=K.mat('brass',(.80,.58,.24),rough=.25,metal=1)
    m,t,p=K.nt('corkball'); n=t.nodes.new; k=t.links.new; tc=n('ShaderNodeTexCoord'); vo=n('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=9; k(tc.outputs['Object'],vo.inputs['Vector']); r=n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=(.26,.13,.05,1); e[0].position=.05; e[1].color=(.62,.40,.20,1); e[1].position=.45; k(vo.outputs[0],r.inputs[0]); k(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.85
    K.cyl('rail',.10,5.1,(0,0,HR+.06),wx,(0,math.pi/2,0),bev=.03)
    for x in(-2.35,2.35): K.cyl(f'post{x:.0f}',.11,HR,(x,0,HR/2),wd,bev=.02); K.box(f'foot{x:.0f}',(.42,1.7,.12),(x,0,.06),wx,.03)
    ball=[(0,-RB)]+[(RB*math.cos(u),RB*math.sin(u)) for u in np.linspace(-1.5,1.5,34)]+[(0,RB)]
    S=[('steel',-XP,LL,st,'steel')]+([('cork',XP,LL,m,'cork')] if shot=='H' else [('short',XP,LL/4,st,'steel')])
    for nm,x,L,mt,rho in S:
        q=swing(L,MASS[rho]); zp=HR-.05
        b=K.lathe('ball'+nm,[(a,z-L) for a,z in ball],mt,(x,0,zp),64); c=K.lathe('line'+nm,[(.011,-L+RB+.03),(.011,-L*.5),(.011,0)],th,(x,0,zp),10); h=K.lathe('eye'+nm,[(0,-L+RB-.02),(.05,-L+RB-.02),(.05,-L+RB+.05),(.02,-L+RB+.07),(0,-L+RB+.07)],br,(x,0,zp),24); K.cyl('knot'+nm,.115,.07,(x,0,HR+.06),th,(0,math.pi/2,0),bev=.02)
        for o in(b,c,h):
            o.rotation_mode='XYZ'
            for i in range(K.T): o.rotation_euler=(0,-q[min(i,len(q)-1)],0); o.keyframe_insert('rotation_euler',frame=K.F0+i)
def faces(G,shot):
    face,eyes,blink=G['face'],G['eyes'],G['blink']; w=lambda *a:list(a); T=shot=='T'
    face('Bob',dict(browInnerUp=w((1,.4),(40,.7),(108,.5)),eyeWide=w((1,.1),(40,.5),(108,.3)),jawOpen=w((1,.02),(50,.18),(100,.05)),mouthSmile=w((1,.3),(54,.15),(120,.5)),eyeBlink=blink([10,74,108,138])))
    face('Luna',dict(browInnerUp=w((1,.2),(46,.4),(108,.3)),mouthSmile=w((1,.3),(50,.6),(100,1.)),eyeBlink=blink([12,62,98,133])))
if __name__=='__main__':
    for L,m in((LL,'steel'),(LL,'cork'),(LL/4,'steel')):
        q=swing(L,MASS[m],0,1200)[39:]; z=np.where((q[:-1]<0)&(q[1:]>=0))[0]; print(L*4,'cm',m,'period real s',round((z[1]-z[0])/30/SLOW,3),'swing after 5 s shown',round(np.abs(q[130:170]).max(),3))
