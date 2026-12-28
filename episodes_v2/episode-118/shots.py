def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep118/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.19,-9.47,3.79),(0.00,-0.10,2.30),31,(0,-.7,2.0),2.8)),
 W=dict(k,zoom=(1.,1.07,0.471,.45),cam=lambda f,u:((1.08,-8.68,3.72),(0.05,-0.10,2.05),33,(0,-.6,1.8),2.6)),
 X=dict(k,cam=lambda f,u:((.4,-5.0,2.9),(0,0,1.22),36,(0,-.2,1.1),2.4)),
 C=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((-.7,-6.4,3.0),(0,0,1.50),36,(0,-.2,1.3),2.4)))
