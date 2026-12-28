def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep134/wT.blend',N=480,lock_objs=('rib*','formbar','rod*','weight','knob','clip*'),lock=(1,480))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-11.8,4.0),(0,-.3,1.35),30,(-.3,-.5,1.5),2.8)),
 W=dict(k,cam=lambda f,u:((2.0,-11.6,3.8),(0,-.3,1.35),30,(0,-.5,1.5),2.6)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.6,-8.4,2.7),(.05,0,1.35),30,(0,-.4,1.5),2.4)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.9,-6.4,3.3),(-.05,0,2.0),36,(0,-.5,2.1),2.4)))
