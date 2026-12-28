def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep137/wT.blend',N=470,lock_objs=('drop','bits','hh*','blade*'),lock=(1,470))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-10.4,3.3),(0,-.3,1.25),31,(-.3,-.4,1.1),2.8)),
 W=dict(k,cam=lambda f,u:((2.0,-10.2,3.3),(0,-.3,1.25),31,(0,-.4,1.1),2.6)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.7,-5.2,2.2),(-.35,0,1.25),34,(-.6,-.2,1.15),2.6)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.6,-8.0,2.7),(1.3,0,1.2),32,(1.2,-.1,1.35),2.8)))
