def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep152/wT.blend',N=500,lock_objs=('ring?','water'),lock=(1,500))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.6,-11.6,7.4),(0,-.25,.65),33,(0,-.6,.7),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-2.6,-8.0,5.6),(0,.05,.75),32,(0,-.3,.5),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.6,-5.6,7.6),(0,.0,.30),33,(0,-.2,.45),3.5)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.8,-6.6,4.6),(0,0,.45),36,(0,-.2,.45),3.2)))
