import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.42,.16,.70); bpy.data.objects['bounce'].visible_glossy=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep190/wT.blend',N=600,lock=(1,600),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.1,-13.0,3.7),(-.30,-.2,1.45),33,(0,0,1.3),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.1,-10.2,3.4),(-.25,0,1.50),32,(-.4,0,1.2),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.5,-9.0,2.9),(-.20,0,1.45),32,(0,0,1.3),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.3,-9.0,2.7),(-.20,0,1.45),32,(0,0,1.3),2.8)))
