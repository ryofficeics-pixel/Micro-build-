"""Ep 61: a cloud in a jar. A rubber skin closes a jar of damp air. When the skin is pulled up the air spreads out, cools, and its water turns to fog; when it is let go the fog is gone. Units: 1 = 4 cm; z 0 = desk."""
import sys,math,os,numpy as np; sys.path.insert(0,'pipeline/v4'); from props import Kit,watch,glassware,liquid
BOOKS=[]; DESK_Z=0.; TOP=0.; RG,HG=1.55,4.1; FLR=.14; N=250; HP=1.9; LW=.35
who=dict(Bob=('ep005:K',(-2.45,-1.35,0,-50),0),Luna=('ep009:U',(2.55,-1.35,0,-145),0)); bn=((-1.2,-6.4,4.2),(0,-.2,2.),300)
SHOTS=dict(T=dict(N=N,who=['Bob','Luna'],cast=who,bounce=bn))
sn=lambda f,t,l:(lambda u:u*u*(3-2*u))(min(1,max(0,(f-t)/l)))
def pull(f):
    """how far the middle of the skin is lifted; when let go it snaps back and shivers"""
    b=lambda t:0 if f<t else math.exp(-(f-t)/6)*math.cos((f-t)*.75); return HP*(sn(f,26,30)*(1 if f<122 else 0)+b(122)+sn(f,166,30))
VJ=math.pi*(RG-.05)**2*(HG-FLR-LW); tent=lambda h:2*math.pi*h*RG**2/(2.4*3.4)      # volume below a skin shaped h*(1-r/R)**1.4
def solve():
    """air at 24 C, full of water vapour. Quick change: no heat from the glass. Vapour above the limit turns to droplets and gives its heat back"""
    es=lambda T:611.2*math.exp(17.67*(T-273.15)/(T-29.65)); T,P,V=297.,101325.,1.; q=.622*es(T)/(P-es(T)); q0=q; w=0.; O=[]; Vp=1.
    for f in range(-39,N+6):
        V=1+tent(pull(f))/VJ; n=40
        for i in range(n):
            v=Vp+(V-Vp)*(i+1)/n; u=Vp+(V-Vp)*i/n; T*=(u/v)**.4; P=101325*(T/297.)/v; qs=.622*es(T)/(P-es(T)); d=(q-qs)*.25/(1+2.5e6**2*qs/(461*T*T*1005)); d=max(d,-w)      # condense / dry up
            q-=d; w+=d; T+=2.5e6*d/1005
        Vp=V; O.append((V,T-273.15,w*1e3))
    return np.array(O)
SO=solve(); FOG=SO[:,2]/SO[:,2].max()
def set_(G):
    K=Kit(G); K.park(); bpy=K.bpy; TT=range(K.F0,K.F0+K.T); g=lambda f:FOG[min(max(0,f+39),len(FOG)-1)]
    glassware(K,'glass',(0,0,0),RG,HG); liquid(K,'water',(0,0,0),RG,HG,lambda f:LW,K.mat('water',(.80,.94,.98),rough=0,trans=1,ior=1.333))
    # fog: a cloud of tiny drops that scatters light
    ra=RG-.085; o=K.lathe('fog',[(0,FLR+LW+.03),(ra-.05,FLR+LW+.03),(ra,FLR+LW+.09),(ra,HG-.10),(ra-.05,HG-.05),(0,HG-.05)],None,(0,0,0),64); m=bpy.data.materials.new('fog'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); vs=t.nodes.new('ShaderNodeVolumeScatter'); ou=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(vs.outputs[0],ou.inputs['Volume']); vs.inputs['Color'].default_value=(.97,.98,1,1); vs.inputs['Anisotropy'].default_value=.45; o.data.materials.clear(); o.data.materials.append(m); o.visible_shadow=False
    N_=t.nodes.new; tc=N_('ShaderNodeTexCoord'); no=N_('ShaderNodeTexNoise'); no.noise_dimensions='4D'; no.inputs['Scale'].default_value=.95; no.inputs['Detail'].default_value=2.5; no.inputs['Distortion'].default_value=.6; rg=N_('ShaderNodeMapRange'); rg.inputs[1].default_value=.36; rg.inputs[2].default_value=.66; rg.inputs[3].default_value=.22; rg.inputs[4].default_value=1.; mu=N_('ShaderNodeMath'); mu.operation='MULTIPLY'; L_=t.links.new; L_(tc.outputs['Object'],no.inputs['Vector']); L_(no.outputs[0],rg.inputs[0]); L_(rg.outputs[0],mu.inputs[0]); L_(mu.outputs[0],vs.inputs['Density'])      # uneven, slowly rolling
    for f in TT:
        mu.inputs[1].default_value=max(0,.62*g(f)); mu.inputs[1].keyframe_insert('default_value',frame=f); no.inputs['W'].default_value=f*.006; no.inputs['W'].keyframe_insert('default_value',frame=f)
    # skin with a rolled edge and a band
    ru=K.mat('rubber',(.80,.09,.07),rough=.42,sss=.12,sssr=(.2,.05,.03)); r_=np.linspace(0,1,34); a=np.linspace(0,2*math.pi,72,endpoint=False); fr=[]
    for f in TT:
        h=pull(f); L=[np.c_[(RG+.03)*r*np.cos(a),(RG+.03)*r*np.sin(a),np.full(72,HG+.035+h*(1-r)**1.4*(1 if h>0 else .5))] for r in np.r_[.012,r_[1:]]]; L+=[np.c_[(RG+.055)*np.cos(a),(RG+.055)*np.sin(a),np.full(72,HG-z)] for z in(.0,.18,.40)]; fr.append(np.concatenate(L))
    k=len(fr[0])//72; o=K.mesh('skin',fr[0],[(i*72+j,i*72+(j+1)%72,(i+1)*72+(j+1)%72,(i+1)*72+j) for i in range(k-1) for j in range(72)],ru); K.anim(o,fr)
    K.lathe('band',[(RG+.05,HG-.30),(RG+.11,HG-.29),(RG+.11,HG-.19),(RG+.05,HG-.18)],K.mat('band',(.09,.30,.55),rough=.5),(0,0,0),72)
    # wooden knob on a rod that slides through a beam
    wd=K.wood('knobw',(.45,.27,.13),(.70,.48,.27),axis=2,rough=.45); rod=K.cyl('rod',.055,3.9,(0,0,0),K.mat('rod',(.72,.72,.74),rough=.2,metal=1)); kn=K.lathe('knob',[(0,-.10),(.15,-.10),(.20,-.02),(.20,.06),(.10,.16),(0,.18)],wd,(0,0,0),48); kt=K.lathe('knobt',[(0,-.12),(.22,-.10),(.26,0),(.22,.10),(0,.12)],wd,(0,0,0),48)
    for f in TT:
        z=HG+.10+pull(f)*(1 if pull(f)>0 else .5)
        for q,d in((rod,2.05),(kn,.02),(kt,4.0)): q.location=(0,0,z+d); q.keyframe_insert('location',frame=f)
    wx=K.wood('beam',(.45,.27,.13),(.70,.48,.27),axis=0,rough=.5); zb=HG+2.75
    for y in(-.16,.16): K.box('beam%d'%(y>0),(4.9,.20,.26),(.85,y,zb),wx,.02)
    K.box('post',(.30,.52,zb+.13),(3.15,0,(zb+.13)/2),wd,.02); K.box('foot',(1.3,1.9,.16),(3.15,0,.08),wx,.03)
def faces(G,shot): watch(G,52,True)
if __name__=='__main__':
    for f in range(0,250,12): print(f,'lift',round(pull(f),2),'volume',round(SO[f+39,0],3),'air C',round(SO[f+39,1],1),'fog g/kg',round(SO[f+39,2],2))
