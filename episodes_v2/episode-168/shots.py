import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.36,.10,.7); o=bpy.data.objects['bounce']; o.visible_glossy=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep168/wT.blend',N=600,lock=(1,600),full=True,every=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.4,-13.4,4.6),(0,-.2,1.75),33,(0,0,1.2),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-10.4,4.4),(0,0,1.50),32,(0,-.8,1.2),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.6,-8.0,3.3),(0,0,1.12),32,(0,-.8,1.1),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-7.6,3.7),(0,0,1.10),32,(0,-.8,1.1),2.8)))
