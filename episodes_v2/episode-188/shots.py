def eve(bpy): bpy.context.scene.cycles.transparent_max_bounces=96        # many thin sheets of mist behind each other
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep188/wT.blend',N=600,lock=(1,600))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.3,-11.8,3.9),(0,-.2,1.75),33,(0,0,1.6),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-8.8,4.0),(0,0,1.95),32,(0,0,2.3),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.6,-7.4,3.5),(0,0,2.05),32,(0,0,2.4),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.9,-8.2,2.9),(0,0,2.0),32,(0,0,2.0),2.8)))
