def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep154/wT.blend',N=530,lock_objs=('ferro','magnet','screw','nut','sled'),lock=(1,530))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-13.0,5.4),(0,-.2,1.35),33,(0,-.4,1.4),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.6,-9.8,5.0),(0,0,1.25),32,(0,0,1.4),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-.9,-6.4,4.6),(0,0,1.45),33,(0,-.3,1.7),3.2)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.8,-7.2,3.4),(0,0,1.30),33,(0,-.4,1.6),3.2)))
