def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep103/wT.blend',N=354,lock=(1,354))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.38,-13.39,4.34),(0.00,0.00,2.95),31,(0,-.8,2.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.48,-12.18,4.06),(0.00,0.00,2.85),32,(0,-.7,2.7),2.6)),
 X=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((0.88,-8.92,4.51),(0.65,0.00,3.30),38,(.6,-.2,3.2),2.4)),
 C=dict(k,cam=lambda f,u:((-1.76,-12.77,2.43),(-0.05,-0.10,2.85),35,(0,-.7,2.8),2.4)))
