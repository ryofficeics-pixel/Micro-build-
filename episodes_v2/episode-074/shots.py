def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep074/wT.blend',N=370,lock_objs=('lid','lidmark','wrap','line','weight','weighthook','wdot*','dryerlamp'),lock=(1,370))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.22,-11.12,3.65),(0.15,0.00,1.95),30,(0,-.8,2.0),2.8)),
 W=dict(k,tweak=no('Bob'),cam=lambda f,u:((2.02,-8.90,3.50),(0.55,0.00,1.85),32,(.3,-.9,2.0),2.6)),
 X=dict(k,tweak=no('Luna'),cam=lambda f,u:((-.6,-5.6,4.4),(.05,0,2.35),35,(0,-.8,2.4),2.4)),
 C=dict(k,cam=lambda f,u:((2.0,-6.6,3.0),(1.35,-.4,1.65),35,(1.8,-.9,1.7),2.4)))
