def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep100/wT.blend',N=320,lock=(1,320))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.30,-10.28,3.67),(0.00,0.00,2.05),31,(0,-.6,2.1),2.8)),
 W=dict(k,cam=lambda f,u:((1.36,-9.53,3.82),(0.00,0.00,2.00),31,(0,-.6,2.0),2.6)),
 X=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((-0.73,-6.95,4.42),(0.00,0.00,2.45),35,(0,-.2,2.5),2.4)),
 C=dict(k,zoom=(1.,1.07,1.000,.45),cam=lambda f,u:((-1.51,-9.09,2.51),(0.00,-0.10,2.05),32.0,(0,-.6,2.1),2.4)))
