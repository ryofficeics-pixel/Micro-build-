def soft(bpy): bpy.data.objects['bounce'].visible_glossy=False
def no(*who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
def S(sc,N,cam,mv=(),**k): return dict(dict(tweak=soft,blend=f'v4/ep034/w{sc}.blend',N=N,lock=(1,N),lock_objs=('egg*','stand*','ring*')+tuple(mv),cam=lambda f,u:cam),**k)
SHOTS=dict(
 X=S('A',130,((0,-6.3,1.75),(0,.1,1.02),48,(0,.3,1.3),2.6)),              # hook: Bob looks from one egg to the other
 S=S('S',170,((0,-7.0,1.8),(0,.1,1.02),44,(0,.3,1.2),3.0)),               # the same push for both
 E=S('S',170,((0,-5.4,2.35),(0,0,.82),50,(0,-.1,.9),2.8),tweak=no('Bob','Luna')),   # one spins, one drags
 T=S('T',215,((-.5,-7.0,1.75),(0,.1,1.02),44,(0,.3,1.2),3.0)),            # stop both, let go
 R=S('T',215,((.55,-4.7,1.6),(.86,.1,1.05),48,(.86,.35,1.2),2.2),tweak=no('Luna')))   # it starts again under his nose
