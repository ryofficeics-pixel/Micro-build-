def lt(bpy): c=bpy.context.scene.cycles; c.max_bounces=18; c.transmission_bounces=18
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): lt(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=lt,blend='v4/ep203/wT.blend',N=600,lock=(1,600))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.3,-13.2,3.9),(.1,-.2,1.75),33,(0,0,1.3),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-10.6,3.5),(.15,0,1.75),32,(0,0,1.4),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.4,-9.2,3.0),(.10,0,1.70),32,(0,0,1.4),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.2,-9.2,2.9),(.15,0,1.70),32,(0,0,1.4),2.8)))
