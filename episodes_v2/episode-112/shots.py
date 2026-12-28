def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep112/wT.blend',N=362,lock=(1,362))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.22,-9.81,3.54),(0.00,-0.10,2.45),30,(0,-.8,2.3),2.8)),
 W=dict(k,zoom=(1.,1.07,0.312,.45),cam=lambda f,u:((1.03,-9.49,3.28),(0.05,-0.10,2.40),32,(0,-.7,2.3),2.6)),
 X=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((1.41,-6.19,3.20),(1.15,0.00,2.65),35,(1.15,-.4,2.6),2.4)),
 C=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((-1.48,-6.19,3.10),(-1.15,0.00,2.55),35,(-1.15,-.4,2.5),2.4)))
