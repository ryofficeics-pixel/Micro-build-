def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep122/wT.blend',N=490,lock_objs=('top','string','handle'),lock=(1,490))
SHOTS=dict(
 A=dict(k,every=True,cam=lambda f,u:((-.3,-12.6,4.2),(0,-.2,1.25),33,(0,-.3,1.2),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.8,-9.6,4.0),(.35,0,1.15),32,(0,0,1.2),2.8)),
 X=dict(k,every=True,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.8,-7.6,3.4),(0,0,1.05),32,(0,-.4,1.1),2.8)),
 C=dict(k,every=True,tweak=no(('Bob','Luna')),cam=lambda f,u:((.9,-7.2,2.7),(0,0,1.15),32,(0,-.4,1.2),2.8)))
