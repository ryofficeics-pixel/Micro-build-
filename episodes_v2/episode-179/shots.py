def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]; c=bpy.context.scene.cycles; c.max_bounces=16; c.transmission_bounces=16
    return g
k=dict(blend='v4/ep179/wT.blend',N=580,lock=(1,580),tweak=no(('zzz',)))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.4,-13.4,4.0),(0,-.2,2.05),33,(0,0,1.4),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-11.6,3.8),(0,0,2.35),32,(0,0,1.6),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.7,-8.4,3.8),(0,0,1.75),32,(0,0,1.6),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-9.2,3.4),(0,0,1.90),32,(0,0,1.6),2.8)))
