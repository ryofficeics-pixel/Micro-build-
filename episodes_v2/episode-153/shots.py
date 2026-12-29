def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep153/wT.blend',N=440,lock_objs=('hull*','sail*','jib*','mast*','flag*','drop_*','pool','film'),lock=(1,440))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.5,-14.2,5.6),(0,-.2,1.05),33,(0,-.3,.9),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-4.2,-8.4,4.4),(-1.45,0,1.0),32,(-1.8,-.3,.9),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-10.6,5.0),(.15,.1,.85),32,(0,.4,.8),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-4.6,-7.4,3.6),(-1.6,0,.95),33,(-2.0,-.5,.8),2.8)))
