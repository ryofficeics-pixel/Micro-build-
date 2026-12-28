def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep090/wT.blend',N=392,lock=(1,392))
SHOTS=dict(
 A=dict(k,zoom=(1.,1.053,1.000,.45),cam=lambda f,u:((-0.29,-10.90,4.09),(-0.05,0.00,2.95),30,(0,-.6,2.6),2.8)),
 W=dict(k,cam=lambda f,u:((-1.36,-10.30,3.95),(-0.30,0.00,2.85),31,(-.4,-.6,2.6),2.6)),
 X=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((1.29,-6.50,2.67),(1.25,0.00,1.75),35,(1.0,-.9,1.8),2.4)),
 C=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((0.51,-9.28,2.89),(-0.10,-0.20,2.15),33,(0,-.6,2.0),2.4)))
