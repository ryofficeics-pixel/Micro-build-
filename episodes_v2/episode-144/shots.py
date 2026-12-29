def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep144/wT.blend',N=470,lock_objs=('col*','float*','bead*','lever','pool','stream'),lock=(1,470))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-12.2,3.9),(.02,-.2,1.85),31,(0,-.5,1.7),2.8)),
 W=dict(k,cam=lambda f,u:((-2.0,-12.0,3.5),(.02,-.2,1.85),31,(0,-.5,1.7),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.9,-8.2,3.2),(-.15,0,2.05),32,(0,-.1,2.0),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.1,-6.0,2.5),(0,0,1.65),34,(0,-.2,1.4),2.8)))
