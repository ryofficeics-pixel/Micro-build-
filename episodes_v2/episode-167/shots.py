import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.36,.10,.7); o=bpy.data.objects['bounce']; o.visible_glossy=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep167/wT.blend',N=570,lock=(1,570),full=True,every=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.4,-13.2,3.9),(-.05,-.2,1.75),33,(0,0,1.8),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-10.4,3.2),(-.2,0,1.72),32,(0,0,1.8),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.6,-8.0,2.5),(-.1,0,1.62),32,(0,0,1.8),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.5,-7.2,2.9),(-.05,0,1.66),32,(0,0,1.8),2.8)))
