def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep149/wT.blend',N=470,lock_objs=('drop*','bubbles','steam'),lock=(1,470))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-15.0,4.8),(0,-.2,1.75),33,(0,-.3,1.4),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.2,-12.0,3.6),(0,0,1.75),32,(0,-.8,1.2),2.8)),
 B=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-2.6,-6.4,3.7),(-1.85,0,1.25),36,(-1.85,0,1.1),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.2,-6.6,4.0),(1.85,0,1.20),34,(1.85,0,1.2),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.75,-4.6,1.335),(1.85,0,1.20),42,(1.85,0,1.2),2.8)))
