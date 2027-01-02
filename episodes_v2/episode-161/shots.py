import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.36,.10,.7); o=bpy.data.objects['bounce']; o.visible_glossy=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep161/wT.blend',N=580,lock=(1,580),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.4,-13.4,4.0),(0,-.2,1.95),33,(0,0,1.4),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-11.4,3.9),(0,0,1.85),32,(0,0,1.2),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.8,-9.4,3.2),(.05,0,1.45),32,(0,0,1.2),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.2,-9.6,4.0),(.05,0,1.45),32,(0,0,1.2),2.8)))
