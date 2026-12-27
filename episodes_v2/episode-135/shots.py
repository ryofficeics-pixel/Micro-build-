def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep135/wT.blend',N=480,lock_objs=('road*','line*','cable*','hang*','truck*'),lock=(1,480))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-12.2,4.3),(0,-.2,1.45),30,(0,-.4,1.5),2.8)),
 W=dict(k,cam=lambda f,u:((2.2,-11.8,5.2),(0,-.1,1.40),30,(0,-.2,1.4),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.5,-8.0,3.7),(-.05,.55,1.35),29,(0,.4,1.2),3.0)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.0,-6.6,2.6),(0,1.35,1.65),30,(0,1.0,1.4),2.6)))
