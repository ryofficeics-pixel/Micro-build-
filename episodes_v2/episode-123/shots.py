def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep123/wT.blend',N=536,every=True,lock_objs=('boat','wt?','fing?','ftip?'),lock=(1,536))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-12.0,5.6),(.05,-.3,.80),33,(0,-.6,.8),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.2,-8.8,5.6),(.25,0,.50),32,(0,0,.5),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.6,-7.4,3.6),(.15,0,.50),32,(0,-.4,.5),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.6,-7.0,5.2),(.15,0,.45),32,(0,-.3,.5),2.8)))
