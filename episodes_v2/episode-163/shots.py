import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.34,.18,.45); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.max_bounces=40; c.glossy_bounces=40; c.transparent_max_bounces=40      # light goes back and forth many times
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep163/wT.blend',N=540,lock=(1,540),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.5,-13.0,3.6),(0,-.2,1.75),33,(0,0,1.9),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.4,-10.6,3.2),(-.15,0,1.85),32,(0,0,1.9),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.75,-7.0,2.7),(0,0,1.80),33,(0,0,1.9),4.0)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((6.6,-4.2,3.0),(0,.05,1.75),33,(.6,0,1.9),2.8)))
