def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep097/wT.blend',N=330,lock=(1,330))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.27,-11.21,3.91),(0.00,0.00,2.85),30,(0,-.7,3.0),2.8)),
 W=dict(k,cam=lambda f,u:((1.31,-10.60,3.66),(0.00,0.00,2.75),31,(0,-.7,2.8),2.6)),
 X=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((-0.53,-8.35,4.52),(0.00,0.00,3.85),34,(0,-.2,3.9),2.4)),
 C=dict(k,cam=lambda f,u:((-1.66,-11.03,2.36),(0.00,-0.10,2.75),32,(0,-.6,2.8),2.4)))
