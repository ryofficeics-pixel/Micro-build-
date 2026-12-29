def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep139/wT.blend',N=470,lock_objs=('whip','ring','arm','socket'),lock=(1,470))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.7,-12.9,4.2),(0,-.2,2.75),34,(0,-.3,3.0),2.8)),
 W=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((.9,-9.6,3.2),(-1.25,-.2,1.95),33,(-1.4,-.2,1.9),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.2,-10.9,4.5),(.3,0,3.75),35,(0,0,5.0),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-2.2,-9.8,4.9),(-.1,0,4.75),36,(-.1,0,5.6),2.8)))
