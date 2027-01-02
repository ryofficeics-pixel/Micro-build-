def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep153/wT.blend',N=440,lock_objs=('hull*','sail*','jib*','mast*','flag*','drop_*','pool','film'),lock=(1,440))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.6,-12.4,7.4),(-.05,-.2,.75),33,(0,-.3,.9),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-3.6,-8.0,5.4),(-1.45,0,1.0),32,(-1.8,-.3,.9),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.2,-9.8,6.4),(.05,.1,.75),32,(0,.4,.8),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-4.6,-7.4,3.6),(-1.6,0,.95),33,(-2.0,-.5,.8),2.8)))
