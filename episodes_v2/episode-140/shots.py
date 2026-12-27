def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep140/wT.blend',N=420,lock_objs=('beam','weight*','hang*','ball','sling*','catch','towertop'),lock=(1,420))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.2,-12.0,3.6),(-.25,0,2.25),30,(-.2,-.2,2.0),2.8)),
 W=dict(k,cam=lambda f,u:((1.9,-11.8,3.4),(-.25,0,2.2),30,(-.2,-.2,2.0),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-2.3,-7.6,2.6),(-1.55,0,2.0),29,(-1.4,-.1,1.8),2.6)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.3,-6.4,2.2),(1.60,0,1.40),33,(1.8,0,1.4),2.6)))
