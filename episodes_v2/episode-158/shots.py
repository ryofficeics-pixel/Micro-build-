import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.42,.24,.7); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep158/wT.blend',N=560,lock=(1,560),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.5,-12.6,4.6),(.0,-.2,1.25),33,(0,-.3,1.2),2.8)),
 W=dict(k,full=False,lock_objs=('pilot',),tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.2,-11.2,4.4),(.55,0,1.15),32,(0,0,1.2),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.9,-8.0,3.6),(-.10,0,1.20),33,(-.4,0,1.2),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-3.2,-8.0,3.8),(-.55,-.1,1.15),33,(-.8,0,1.2),2.8)))
