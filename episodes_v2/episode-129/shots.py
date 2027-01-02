def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep129/wT.blend',N=450,lock=(1,450))
SHOTS=dict(
 A=dict(k,zoom=(1.,1.054,0.362,.45),cam=lambda f,u:((-.4,-12.0,4.3),(0,-.3,1.75),31,(0,-.4,1.9),2.8)),
 W=dict(k,zoom=(1.,1.07,0.715,.45),cam=lambda f,u:((2.0,-11.8,4.1),(0,-.3,1.75),32,(0,-.4,1.9),2.6)),
 X=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((0,-9.6,3.0),(0,0,2.05),33,(0,-.2,2.1),2.4)),
 C=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((-1.6,-9.0,3.6),(0,0,2.0),32,(0,-.2,2.1),2.4)))
