def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep086/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.26,-11.76,3.91),(0.05,0.00,1.85),31,(0,-.7,1.7),2.8)),
 W=dict(k,cam=lambda f,u:((-2.01,-10.13,3.51),(-0.25,0.00,1.75),32,(-.3,-.6,1.6),2.6)),
 X=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((-1.3,-5.8,2.9),(-.55,0,1.45),36,(-.4,-.2,1.5),2.4)),
 C=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((2.4,-6.4,3.0),(1.40,0,1.70),36,(1.4,-.4,1.6),2.4)))
