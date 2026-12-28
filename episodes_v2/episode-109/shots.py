def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep109/wT.blend',N=357,lock=(1,357))
SHOTS=dict(
 A=dict(k,zoom=(1.,1.063,0.606,.45),cam=lambda f,u:((-0.32,-11.79,3.14),(0.00,-0.20,2.15),31,(0,-.8,2.1),2.8)),
 W=dict(k,zoom=(1.,1.07,0.000,.45),tweak=no(('Luna',)),cam=lambda f,u:((1.28,-11.41,2.57),(-0.15,-0.10,2.20),33,(-.2,-.6,2.2),2.6)),
 X=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((-2.0,-6.6,2.7),(-1.10,0,2.45),36,(-1.12,-.6,2.6),2.4)),
 C=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((-.6,-7.6,5.4),(-.55,.05,2.75),36,(-.7,-.4,3.2),2.4)))
