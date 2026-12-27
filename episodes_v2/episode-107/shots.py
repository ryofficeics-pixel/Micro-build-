def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep107/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.32,-14.24,4.80),(0.00,-0.20,2.55),30,(0,-.8,2.3),2.8)),
 W=dict(k,cam=lambda f,u:((-1.01,-12.74,3.26),(-0.75,-0.10,1.95),33,(-1.0,-.7,1.9),2.6)),
 X=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((2.2,-7.6,2.9),(1.42,0,1.75),36,(1.42,-.8,1.6),2.4)),
 C=dict(k,cam=lambda f,u:((1.66,-13.37,2.91),(0.10,-0.20,2.35),32,(.1,-.8,2.2),2.4)))
