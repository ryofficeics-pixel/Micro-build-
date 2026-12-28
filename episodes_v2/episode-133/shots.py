def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep133/wT.blend',N=520,lock_objs=('cube*','form*','rod*','weight','clip*'),lock=(1,520))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-11.6,4.0),(0,-.3,1.25),30,(-.3,-.5,1.5),2.8)),
 W=dict(k,cam=lambda f,u:((2.0,-11.4,3.8),(0,-.3,1.25),30,(0,-.5,1.5),2.6)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.3,-8.6,2.5),(.12,0,1.30),30,(0,-.4,1.3),2.4)),
 C=dict(k,tweak=no('Bob'),cam=lambda f,u:((-2.3,-5.9,2.4),(-1.1,0,1.60),38,(-1.1,-.4,1.6),2.4)))
