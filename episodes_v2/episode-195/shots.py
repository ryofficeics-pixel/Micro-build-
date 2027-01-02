def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(blend='v4/ep195/wT.blend',N=590,lock=(1,590))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.3,-12.6,6.2),(0,-.2,.95),33,(0,0,.8),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.8,-9.0,6.4),(0,.05,.75),32,(0,0,.7),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.5,-7.6,6.2),(0,.05,.80),32,(0,0,.7),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-7.0,6.6),(0,.05,.72),32,(0,0,.7),2.8)))
