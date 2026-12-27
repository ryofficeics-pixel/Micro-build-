def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep078/wT.blend',N=270,lock_objs=('mag*','mark*','tw*jaw*','glass*','ring*'),lock=(1,270),grow=16)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.28,-10.34,3.88),(0.05,0.00,2.75),31,(0,-.6,2.6),2.8)),
 W=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((1.22,-9.71,3.39),(0.0,0.00,2.75),29,(.3,-.6,2.6),2.6)),
 X=dict(k,cam=lambda f,u:((.2,-6.4,3.2),(.62,0,3.05),34,(1.0,-.2,3.0),2.4)),
 C=dict(k,cam=lambda f,u:((-.8,-7.4,2.3),(.05,-.3,1.10),35,(.2,-.8,1.0),2.4)))
