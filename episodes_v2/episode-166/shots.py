def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(blend='v4/ep166/wT.blend',N=600,lock=(1,600),every=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.4,-13.4,4.0),(0,-.2,2.15),33,(0,0,1.6),4.)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-12.0,3.6),(0,0,2.45),32,(0,0,2.),4.)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.5,-8.0,2.4),(0,0,1.40),32,(0,0,1.5),4.)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.8,-8.2,2.7),(0,0,1.42),32,(0,0,1.5),4.)))
