def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; bpy.context.scene.cycles.transparent_max_bounces=32
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep150/wT.blend',N=540,lock_objs=('film','threads','water','drip','ed','cn','sl','string','knot','fo'),lock=(1,540))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.6,-14.2,4.6),(0,-.2,2.35),31,(0,0,2.4),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.3,-9.6,4.4),(0,0,1.75),31,(0,0,1.8),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.5,-5.4,3.75),(0,0,2.80),36,(0,-.2,3.0),4.0)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.4,-4.6,4.2),(0,0,2.86),38,(0,-.2,3.0),4.0)))
