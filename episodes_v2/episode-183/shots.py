import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.60,.22,.9); c=bpy.context.scene.cycles; c.max_bounces=18; c.transmission_bounces=18; o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep183/wT.blend',N=580,lock=(1,580),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.2,-13.6,4.2),(-.45,-.2,1.95),33,(0,0,2.),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.8,-10.6,3.6),(-.25,0,1.95),32,(0,0,2.),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.5,-7.8,3.2),(0,0,1.80),32,(0,0,2.),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-6.4,3.6),(0,0,1.95),32,(0,0,2.),2.8)))
