def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep093/wT.blend',N=274,lock=(1,274))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.27,-10.34,3.82),(0.00,0.00,2.65),31,(0,-.6,2.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.15,-9.69,3.63),(0.05,0.00,2.70),32,(0,-.6,2.8),2.6)),
 X=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((-0.65,-7.18,2.54),(0.15,0.00,1.55),36,(.1,-.8,1.7),2.4)),
 C=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((0.53,-8.60,4.31),(0.05,-0.10,3.70),36,(0,-.3,3.8),2.4)))
