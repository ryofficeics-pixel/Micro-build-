import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.42,.24,.7); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep157/wT.blend',N=488,lock=(1,488),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.6,-13.0,4.2),(.05,-.2,1.85),33,(0,-.4,1.9),2.8)),
 W=dict(k,full=False,lock_objs=('tube',),tweak=no(('Bob','Luna')),cam=lambda f,u:((-.4,-11.4,3.6),(.45,0,1.75),32,(0,0,2.0),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.2,-6.6,3.3),(-.70,0,2.15),33,(-.75,0,2.35),2.8)),
 C=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((-.6,-9.0,3.2),(1.35,-.3,1.85),36,(1.8,-.4,2.0),2.8)))
