def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep110/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.28,-10.64,3.93),(0.05,-0.10,2.05),31,(0,-.8,2.1),2.8)),
 W=dict(k,cam=lambda f,u:((1.49,-10.29,3.79),(0.15,-0.10,2.00),32,(0,-.7,2.0),2.6)),
 X=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((-.5,-7.0,2.9),(0,0,1.95),35,(0,-.4,1.9),2.4)),
 C=dict(k,zoom=(1.,1.07,0.458,.45),tweak=no(('Luna',)),cam=lambda f,u:((-1.8,-9.6,2.2),(-.05,-.1,1.95),34,(0,-.4,1.9),2.4)))
