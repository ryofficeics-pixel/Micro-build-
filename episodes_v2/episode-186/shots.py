import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.60,.26,.85); o=bpy.data.objects['bounce']; o.visible_glossy=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep186/wT.blend',N=590,lock=(1,590),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.3,-13.2,3.9),(0,-.2,1.75),33,(0,0,1.6),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.8,-10.8,3.5),(.05,0,1.80),32,(0,0,1.6),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.4,-9.6,2.9),(.10,0,1.65),32,(0,0,1.6),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.3,-9.6,3.2),(.10,0,1.65),32,(0,0,1.6),2.8)))
