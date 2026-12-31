def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
def no(*who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
def S(sc,N,cam,mv=(),**k): return dict(dict(tweak=soft,blend=f'v4/ep147/w{sc}.blend',N=N,lock=(1,N),lock_objs=('stream','bottle*','sheet','drops','drip*','shelf','clamp','eye','bar','pulley*')+tuple(mv),cam=lambda f,u:cam),**k)
SHOTS=dict(
 X=S('R',170,((-1.3,-8.6,1.5),(.15,-.2,2.30),43,(.2,-.9,1.4),3.2)),                 # hook: the bottle above him, water raining down, he ducks
 N=S('R',170,((.9,-5.2,3.95),(.02,0,3.42),62,(0,-.1,3.7),2.6),tweak=no('Bob','Luna')),   # the neck: too narrow for the stream
 F=S('C',130,((.55,-5.1,1.42),(1.02,-1.7,1.30),66,(1.02,-1.85,1.5),2.0),tweak=no('Luna')),   # soaked
 L=S('C',130,((-3.1,-6.6,1.25),(-1.05,-.7,1.95),46,(-1.75,-1.2,1.4),3.0),tweak=no('Bob')),    # Luna: down!
 A=S('H',185,((-3.0,-7.6,1.35),(1.55,0,2.02),33,(2.6,0,1.2),3.2),tweak=no('Luna')),  # he lets the rope out, the bottle comes down
 D=S('H',185,((.9,-6.0,3.2),(.05,0,2.95),52,(0,-.1,2.9),2.8),tweak=no('Bob.','Luna')),   # the spray gets smaller and stops
 C=S('P',150,((.8,-5.0,2.35),(.03,0,1.55),58,(0,-.1,1.7),2.6),tweak=no('Bob','Luna')),    # every drop goes in
 P=S('P',150,((-.25,-8.3,1.7),(.10,-.4,1.95),34,(0,-.9,1.3),3.2)))                   # both laugh beside the full bottle
