def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep106/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.46,-11.59,4.07),(0.15,-0.20,1.75),31,(0,-.7,1.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.48,-10.73,4.71),(0.30,-0.10,1.80),33,(.2,-.6,1.9),2.6)),
 X=dict(k,zoom=(1.,1.07,0.000,.45),cam=lambda f,u:((-1.6,-6.6,3.9),(-.70,0,1.65),33.1,(-.9,-.3,1.8),2.4)),
 C=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((-0.86,-8.40,5.06),(0.05,0.00,2.00),35,(-.2,-.2,2.2),2.4)))
