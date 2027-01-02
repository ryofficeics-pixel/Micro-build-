def see(bpy): c=bpy.context.scene.cycles; c.max_bounces=18; c.transmission_bounces=18; o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): see(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=see,blend='v4/ep181/wT.blend',N=600,lock=(1,600),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.4,-13.6,4.0),(0,-.2,2.05),33,(0,0,1.8),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-11.4,3.7),(0,0,2.30),32,(0,0,2.),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.7,-9.6,3.3),(0,0,2.05),32,(0,0,2.),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.3,-9.6,3.0),(0,0,2.05),32,(0,0,2.),2.8)))
