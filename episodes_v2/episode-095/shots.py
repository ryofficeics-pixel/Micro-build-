def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep095/wT.blend',N=278,lock=(1,278))
SHOTS=dict(
 A=dict(k,zoom=(1.,1.012,1.000,.45),cam=lambda f,u:((-0.36,-10.12,4.36),(0.00,0.90,1.55),32,(0,.2,1.5),2.8)),
 W=dict(k,cam=lambda f,u:((-4.14,-8.12,3.67),(0.00,1.20,1.60),31,(-.3,.8,1.6),2.6)),
 X=dict(k,cam=lambda f,u:((0.37,-7.10,3.69),(0.00,0.60,1.35),34,(0,.2,1.4),2.4)),
 C=dict(k,zoom=(1.,1.07,1.000,.45),tweak=no(('Bob',)),cam=lambda f,u:((2.30,-8.61,2.43),(0.10,0.20,1.15),31.4,(0,-.3,1.2),2.4)))
