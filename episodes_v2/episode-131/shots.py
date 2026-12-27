def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep131/wT.blend',N=450,lock_objs=('beads*','link','bowl'),lock=(1,450))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-13.0,4.2),(.2,0,3.2),29,(.4,0,3.6),2.8)),
 W=dict(k,cam=lambda f,u:((2.2,-12.6,3.8),(.25,0,3.2),29,(.4,0,3.6),2.6)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.2,-8.8,4.0),(.45,0,3.9),30,(.7,0,4.0),2.4)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.8,-5.0,6.2),(.45,0,5.4),37,(.6,0,5.2),2.6)))
