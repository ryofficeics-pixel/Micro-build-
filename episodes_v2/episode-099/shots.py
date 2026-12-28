def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep099/wT.blend',N=333,lock=(1,333))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.29,-12.35,4.24),(0.00,0.00,2.75),30,(0,-.8,2.8),2.8)),
 W=dict(k,cam=lambda f,u:((-1.72,-11.45,4.01),(-0.10,0.00,2.70),31,(0,-.8,2.7),2.6)),
 X=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((2.6,-8.4,4.4),(1.30,0,3.00),36,(1.38,-.6,3.1),2.4)),
 C=dict(k,zoom=(1.,1.07,0.390,.45),cam=lambda f,u:((0.82,-11.14,2.88),(0.20,-0.10,2.75),32,(.2,-.8,2.8),2.4)))
