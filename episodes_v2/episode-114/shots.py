def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep114/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.98,-12.06,4.31),(-0.75,-0.20,1.25),31,(0,-.7,1.2),2.8)),
 W=dict(k,cam=lambda f,u:((-2.41,-10.13,3.87),(-1.30,-0.10,1.25),33,(-.9,-.6,1.2),2.6)),
 X=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((1.47,-5.29,2.46),(0.70,0.00,1.05),35,(.7,-.3,1.0),2.4)),
 C=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((0.85,-9.02,3.45),(0.05,-0.10,1.15),36,(.1,-.4,1.1),2.4)))
