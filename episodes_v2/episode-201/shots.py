def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(blend='v4/ep201/wT.blend',N=600,lock=(1,600))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.2,-13.2,3.9),(0,-.2,1.75),33,(0,0,1.9),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.4,-10.8,3.6),(0,0,2.0),32,(0,0,2.1),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.7,-9.0,3.3),(.05,0,2.0),32,(.3,0,2.0),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.9,-9.0,3.1),(.05,0,2.0),32,(.3,0,2.0),2.8)))
