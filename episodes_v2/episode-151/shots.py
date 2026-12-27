def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep151/wT.blend',N=330,lock_objs=('balloon*','needle*','taphandle'),lock=(1,330))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-12.4,3.8),(0,0,1.95),31,(0,0,2.2),2.8)),
 W=dict(k,cam=lambda f,u:((1.8,-12.2,3.7),(.05,0,1.95),31,(0,0,2.2),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.1,-6.6,2.6),(-.03,0,1.8),27,(0,0,1.7),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.2,-8.6,3.0),(0,0,2.15),32,(0,0,2.2),2.8)))
