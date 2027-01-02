import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.42,.18,.75); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; bpy.context.scene.cycles.transparent_max_bounces=32
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): eve(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep170/wT.blend',N=540,lock=(1,540),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.6,-14.2,4.2),(-.05,-.2,1.25),32,(0,-.3,1.2),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.6,-12.2,3.6),(-.05,0,1.15),32,(0,0,1.2),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-8.0,2.9),(1.35,0,1.10),32,(1.5,0,1.1),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.6,-8.0,2.6),(-.95,0,1.10),32,(-1.0,0,1.1),2.8)))
