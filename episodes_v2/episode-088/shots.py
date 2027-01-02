def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep088/wT.blend',N=401,lock=(1,401))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.27,-10.00,3.41),(0.10,0.00,2.05),31,(0,-.6,2.0),2.8)),
 W=dict(k,zoom=(1,1.07,0.15,0.45),cam=lambda f,u:((1.53,-9.31,3.19),(0.15,0.00,2.05),32,(0,-.6,2.0),2.6)),
 X=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((1.0,-4.6,2.9),(1.15,0,2.22),40,(1.2,-.1,2.2),2.4)),
 C=dict(k,cam=lambda f,u:((1.5,-8.6,3.0),(.75,-.2,1.95),34,(.8,-.3,2.0),2.4)))
