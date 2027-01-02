def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(blend='v4/ep189/wT.blend',N=590,lock=(1,590))
SHOTS=dict(
 A=dict(k,every=True,cam=lambda f,u:((.3,-13.2,4.0),(0,-.2,1.95),33,(-.3,0,1.6),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.8,-10.8,3.8),(0,0,1.95),32,(-.3,0,1.6),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.4,-8.6,3.4),(.05,0,1.95),32,(-.3,0,1.9),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-7.8,3.9),(-.05,0,1.70),32,(-.3,0,1.6),2.8)))
