def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep117/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,zoom=(1.,1.07,0.495,.45),cam=lambda f,u:((0.24,-12.51,3.48),(0.32,-0.10,1.62),31,(.2,-.7,1.5),2.8)),
 W=dict(k,cam=lambda f,u:((-1.63,-12.64,3.27),(-0.85,-0.10,1.35),33,(-.9,-.6,1.3),2.6)),
 X=dict(k,zoom=(1.,1.07,0.541,.45),cam=lambda f,u:((1.38,-7.84,2.64),(1.65,0.00,1.35),35,(1.7,-.5,1.2),2.4)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((0.62,-10.60,2.03),(0.35,0.10,1.05),34,(.3,-.4,1.0),2.6)))
