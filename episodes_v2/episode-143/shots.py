def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep143/wT.blend',N=512,lock_objs=('water','jet','spill*','pool','blade*','drum','side*','spool','flange*','mark','cord','loop','nut','pulley'),lock=(1,512))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-12.0,3.9),(-.05,-.2,1.75),31,(-.3,-.5,1.7),2.8)),
 W=dict(k,cam=lambda f,u:((2.0,-11.8,3.6),(-.05,-.2,1.75),31,(0,-.5,1.7),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.7,-7.4,3.0),(-.75,0,1.85),33,(-.9,-.4,1.9),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((2.7,-7.6,2.9),(.55,-.2,1.75),32,(1.2,-.6,1.6),2.8)))
