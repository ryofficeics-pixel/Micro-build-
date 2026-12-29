def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep073/wT.blend',N=326,lock=(1,326),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.28,-9.98,3.27),(0.10,0.00,1.95),30,(0,-.8,1.9),2.8)),
 W=dict(k,zoom=(1,1,0,0.45),cam=lambda f,u:((1.09,-9.35,3.16),(0.10,0.00,1.90),29.4,(0,-.8,1.9),2.6)),
 X=dict(k,tweak=no('Bob'),cam=lambda f,u:((-1.2,-5.6,2.9),(-.45,0,2.15),36,(-.5,0,2.2),2.4)),
 C=dict(k,cam=lambda f,u:((1.9,-6.2,3.1),(1.25,0,2.2),35,(1.2,0,2.4),2.4)))
