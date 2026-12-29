import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.42,.18,.8); c=bpy.context.scene.cycles; c.max_bounces=18; c.transmission_bounces=18; o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep171/wT.blend',N=540,lock=(1,540),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.4,-12.8,4.0),(0,-.2,1.65),33,(0,0,1.6),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-10.4,3.5),(0,0,1.55),32,(0,0,1.6),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.7,-7.6,2.6),(.05,0,1.30),32,(0,0,1.3),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.9,-7.4,3.0),(.30,0,1.35),32,(.5,0,1.3),2.8)))
