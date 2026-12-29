def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(blend='v4/ep176/wT.blend',N=600,lock=(1,600))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.4,-13.6,3.8),(.15,-.2,1.95),33,(0,0,1.4),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.2,-12.0,3.4),(0,0,2.10),32,(0,0,1.4),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.4,-11.4,2.7),(-.55,0,1.75),32,(0,0,1.1),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.6,-11.2,3.2),(-.55,0,1.75),32,(0,0,1.1),2.8)))
