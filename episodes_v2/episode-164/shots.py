def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; bpy.context.scene.cycles.transparent_max_bounces=16
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep164/wT.blend',N=540,lock=(1,540),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-3.4,-13.4,3.9),(.15,-.2,1.95),33,(0,0,2.0),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-4.6,-9.6,3.9),(.15,0,1.95),32,(0,0,2.0),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.15,-2.95,4.35),(-.02,.15,2.62),37,(-.15,.0,2.8),4.0)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-4.4,-6.9,2.5),(.2,0,2.05),32,(.2,0,2.1),2.8)))
