def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep105/wT.blend',N=322,lock=(1,322))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.29,-10.87,6.11),(0.10,-0.50,0.85),31,(0,-.8,1.2),2.8)),
 W=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((-1.99,-10.24,5.90),(-0.45,-0.50,0.85),33,(-.3,-.7,1.2),2.6)),
 X=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((1.14,-6.13,3.77),(0.75,-0.10,0.75),36,(.7,-.2,.9),2.4)),
 C=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((1.61,-10.17,5.31),(0.20,-0.50,0.85),34,(.2,-.6,1.1),2.4)))
