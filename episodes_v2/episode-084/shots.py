def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep084/wT.blend',N=353,lock=(1,353))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.26,-9.75,3.69),(0.05,0.00,2.75),31,(0,-.5,2.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.02,-9.10,3.34),(0.10,0.00,2.70),32,(0,-.5,2.7),2.6)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-0.56,-6.18,3.22),(0.05,0.00,2.85),35,(0,0,2.8),2.4)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((0.35,-7.30,2.31),(0.05,-0.20,2.35),36,(0,-.4,2.2),2.4)))
