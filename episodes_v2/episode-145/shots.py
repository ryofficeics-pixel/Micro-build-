def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep145/wT.blend',N=470,lock_objs=('fog','ring','skin','knob','flame','wisp','wax'),lock=(1,470))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-5.0,-12.2,3.8),(.35,-.2,1.75),31,(0,0,2.0),2.8)),
 W=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((-2.9,-8.6,3.4),(1.75,-.2,1.75),32,(2.2,0,2.0),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-5.6,-6.8,3.4),(.05,0,1.85),34,(-.3,0,2.0),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-5.0,-6.0,2.9),(-1.4,0,1.75),36,(-1.9,0,1.9),2.8)))
