def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep138/wT.blend',N=470,lock_objs=('stick*','clamp*','crumb*'),lock=(1,470))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-12.8,3.6),(0,0,2.05),28,(0,0,2.0),2.8)),
 W=dict(k,cam=lambda f,u:((2.0,-12.6,3.5),(0,0,2.0),28,(0,0,2.0),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.2,-6.2,3.3),(.0,0,2.75),34,(0,0,3.),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-9.2,2.9),(0,0,2.15),30,(0,0,2.4),2.8)))
