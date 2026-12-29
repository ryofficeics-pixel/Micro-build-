def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep146/wT.blend',N=500,lock_objs=('glider*','bar','tab*','pul*','spoke*'),lock=(1,500))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((1.2,-17.4,4.5),(-.25,-.2,2.75),33,(-.5,-.3,2.6),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.4,-9.8,3.9),(-3.75,-.1,1.75),34,(-3.4,0,1.9),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((2.8,-11.6,3.4),(1.3,0,2.7),33,(-.6,0,3.2),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.8,-9.8,4.4),(.1,.6,3.75),34,(-.9,1.0,4.3),2.8)))
