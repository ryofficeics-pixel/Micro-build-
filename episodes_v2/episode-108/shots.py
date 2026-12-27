def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep108/wT.blend',N=350,lock=(1,350))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.32,-10.48,4.98),(0.00,-0.30,1.65),31,(0,-.6,1.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.54,-10.11,4.85),(0.05,-0.30,1.65),32,(0,-.6,1.8),2.6)),
 X=dict(k,cam=lambda f,u:((-1.5,-6.8,4.4),(-.70,-.1,1.75),37,(-.9,-.3,1.8),2.4)),
 C=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((.6,-7.2,6.8),(.0,-.15,1.50),38,(0,-.2,1.5),2.4)))
