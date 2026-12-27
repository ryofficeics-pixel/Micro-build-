import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.30,.10,.45); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep162/wT.blend',N=340,lock=(1,340),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((0,-13.6,4.5),(0,-.6,1.7),35,(0,0,1.6),2.8)),
 W=dict(k,cam=lambda f,u:((1.6,-13.4,4.4),(.05,-.6,1.7),35,(0,0,1.6),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.3,-9.2,3.2),(0,.6,1.95),34,(0,.6,1.9),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.2,-7.2,3.1),(0,.8,2.1),31,(0,.8,2.1),2.8)))
