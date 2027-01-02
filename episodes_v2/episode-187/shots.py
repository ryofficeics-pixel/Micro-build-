import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.55,.22,.8); o=bpy.data.objects['bounce']; o.visible_glossy=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep187/wT.blend',N=610,lock=(1,610),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.3,-13.4,3.9),(.25,-.2,2.05),33,(.6,0,1.9),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-11.4,3.6),(.35,0,2.45),32,(.6,0,2.),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.4,-8.2,3.0),(.70,0,2.0),32,(.8,0,2.),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-8.4,3.1),(.65,0,2.0),32,(.8,0,2.),2.8)))
