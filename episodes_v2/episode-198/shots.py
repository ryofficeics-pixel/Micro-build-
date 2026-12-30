import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.50,.20,.75); o=bpy.data.objects['bounce']; o.visible_glossy=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep198/wT.blend',N=600,lock=(1,600),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.3,-13.6,3.9),(0,-.2,1.95),33,(0,0,1.8),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-2.4,-11.3,3.7),(0,0,1.95),32,(0,0,1.8),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-2.6,-10.3,3.2),(0,0,1.90),32,(0,0,1.8),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-3.9,-9.9,3.4),(0,0,1.90),32,(0,0,1.8),2.8)))
