def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep142/wT.blend',N=470,lock_objs=('pool*','screw*','shaft','hub','knob','arm','stream','cupw'),lock=(1,470))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.5,-11.6,4.0),(0,-.2,1.45),31,(0,-.4,1.4),2.8)),
 W=dict(k,cam=lambda f,u:((2.2,-11.4,3.6),(0,-.2,1.45),31,(0,-.4,1.4),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-6.0,3.3),(-.55,0,1.45),33,(-.5,-.3,1.5),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((2.6,-6.3,3.6),(1.65,0,1.75),33,(1.8,-.2,1.9),2.8)))
