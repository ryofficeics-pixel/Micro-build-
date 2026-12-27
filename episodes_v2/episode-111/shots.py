def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep111/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((0.01,-11.00,4.12),(0.35,-0.10,2.55),31,(.2,-.7,2.3),2.8)),
 W=dict(k,cam=lambda f,u:((1.39,-11.37,3.87),(0.30,-0.10,2.45),33,(.2,-.7,2.3),2.6)),
 X=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((0.48,-7.62,4.54),(-1.10,0.00,3.75),36,(-1.0,-.1,3.7),2.4)),
 C=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((2.92,-9.31,2.55),(1.45,-0.10,1.55),38,(1.2,-.4,1.2),2.4)))
