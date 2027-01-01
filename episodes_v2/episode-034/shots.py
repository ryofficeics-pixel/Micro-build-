def soft(bpy): bpy.data.objects['bounce'].visible_glossy=False
def no(*who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
def S(sc,N,cam,mv=(),**k): return dict(dict(tweak=soft,blend=f'v4/ep034/w{sc}.blend',N=N,lock=(1,N),lock_objs=('egg*','stand*','ring*')+tuple(mv),cam=lambda f,u:cam),**k)
SHOTS=dict(
 X=S('A',130,((0,-6.3,2.0),(0,.1,.96),48,(0,.3,1.3),2.6)),              # hook: Bob looks from one egg to the other
 S=S('S',170,((0,-6.7,2.5),(0,.1,.92),44,(0,.3,1.2),3.0)),               # the same push for both
 E=S('S',170,((0,-5.4,2.2),(0,0,.66),50,(0,-.1,.9),2.8),tweak=no('Bob','Luna')),   # one spins, one drags
 T=S('T',215,((-.5,-6.7,2.4),(0,.1,.92),44,(0,.3,1.2),3.0)),            # stop both, let go
 R=S('T',215,((.55,-4.5,2.0),(.86,.1,1.0),48,(.86,.35,1.2),2.2),tweak=no('Luna')))   # it starts again under his nose
