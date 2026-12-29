def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep070/wT.blend',N=310,lock=(1,310),full=True)
SHOTS=dict(
 A=dict(k,zoom=(1,1.05,0.25,0.45),cam=lambda f,u:((-0.31,-9.37,3.49),(0.00,0.00,2.05),30,(0,-.8,2.0),2.8)),
 W=dict(k,tweak=no(('Bob',)),zoom=(1,1.07,0.7,0.45),cam=lambda f,u:((1.23,-8.40,3.13),(0.00,0.00,1.95),31,(0,-.7,2.0),2.6)),
 X=dict(k,cam=lambda f,u:((-2.6,-6.2,2.7),(-.85,-.2,1.7),33,(-1.0,-.2,1.7),2.4)),
 C=dict(k,cam=lambda f,u:((.6,-6.6,3.5),(0,0,2.3),36,(0,0,2.4),2.6)))
