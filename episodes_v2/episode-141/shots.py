def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep141/wT.blend',N=541,lock_objs=('water*','jet','drops','clip*'),lock=(1,541))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.6,-13.4,4.2),(0,-.2,2.45),37,(0,-.5,2.3),2.8)),
 W=dict(k,cam=lambda f,u:((2.4,-13.0,3.8),(0,-.2,2.45),37,(0,-.5,2.3),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.3,-7.4,5.0),(0,0,3.75),36,(0,-.3,3.9),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.5,-7.6,2.5),(0,0,1.75),36,(0,-.5,1.7),2.8)))
