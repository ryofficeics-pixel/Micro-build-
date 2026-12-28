def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep121/wT.blend',N=340,lock=(1,340))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-10.9,4.4),(0,-.3,1.80),31,(0,-.8,1.8),2.8)),
 W=dict(k,zoom=(1.,1.064,0.000,.45),cam=lambda f,u:((1.6,-10.6,3.9),(0,-.3,1.85),33,(0,-.8,1.8),2.6)),
 X=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((-1.0,-7.0,3.3),(0,0,2.0),35,(0,-.2,2.),2.4)),
 C=dict(k,cam=lambda f,u:((-.8,-5.6,2.2),(0,0,1.30),37,(0,-.2,1.3),2.4)))
