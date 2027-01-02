import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.34,.10,.7); c=bpy.context.scene.cycles; c.max_bounces=18; c.transmission_bounces=18; o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep169/wT.blend',N=610,lock=(1,610),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.4,-13.2,4.0),(0,-.2,1.85),33,(0,0,1.4),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-11.0,3.6),(0,0,2.05),32,(0,0,1.8),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.7,-7.8,2.8),(0,0,1.25),32,(0,0,1.2),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.9,-7.8,3.1),(0,0,1.25),32,(0,0,1.2),2.8)))
