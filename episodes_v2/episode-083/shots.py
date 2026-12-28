def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep083/wT.blend',N=290,lock=(1,290))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.29,-10.96,4.01),(0.05,0.00,2.85),31,(0,-.5,2.6),2.8)),
 W=dict(k,cam=lambda f,u:((1.15,-10.03,3.56),(0.10,0.00,2.85),32,(0,-.5,2.6),2.6)),
 X=dict(k,cam=lambda f,u:((-.7,-6.2,3.5),(.12,0,3.15),35,(-.1,0,3.1),2.4)),
 C=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((-.9,-7.6,3.2),(-.10,-.1,1.55),35,(-.1,-.3,1.5),2.4)))
