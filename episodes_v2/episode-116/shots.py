def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep116/wT.blend',N=360,lock=(1,360))
SHOTS=dict(
 A=dict(k,zoom=(1.,1.054,0.633,.45),cam=lambda f,u:((-0.19,-9.19,3.23),(0.00,-0.10,1.90),31,(0,-.7,1.8),2.8)),
 W=dict(k,zoom=(1.,1.053,0.000,.45),cam=lambda f,u:((1.18,-8.65,3.59),(0.05,-0.10,1.85),32.3,(0,-.6,1.8),2.6)),
 X=dict(k,cam=lambda f,u:((0.59,-6.45,3.01),(0.00,0.00,1.95),35,(0,-.6,1.8),2.4)),
 C=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((-0.73,-5.82,4.11),(0.00,0.00,2.05),35,(0,-.5,2.0),2.4)))
