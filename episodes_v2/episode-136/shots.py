def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep136/wT.blend',N=470,lock_objs=('top*','midstring*','cord*','weight','clip*','blade*'),lock=(1,470))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-10.8,3.6),(0,-.2,1.75),30,(0,-.7,1.6),2.8)),
 W=dict(k,cam=lambda f,u:((2.0,-10.6,3.6),(0,-.2,1.75),30,(0,-.6,1.6),2.6)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.7,-6.3,1.9),(0,0,1.50),33,(0,-.2,1.4),2.6)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.1,-7.2,2.9),(0,0,1.95),32,(0,-.3,1.8),2.4)))
