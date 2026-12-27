def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep147/wT.blend',N=460,lock_objs=('stream','bead*','ring*','bowl*','knob*'),lock=(1,460))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-12.2,4.0),(.1,0,2.75),30,(.1,-.2,2.6),2.8)),
 W=dict(k,cam=lambda f,u:((2.2,-11.8,3.7),(.1,0,2.75),30,(0,-.2,2.6),2.6)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.6,-7.6,3.0),(.25,0,2.75),31,(.2,-.1,2.7),2.6)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.7,-4.6,2.9),(.15,0,2.25),32,(0,-.1,2.3),2.8)))
