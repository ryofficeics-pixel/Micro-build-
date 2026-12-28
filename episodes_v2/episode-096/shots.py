def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep096/wT.blend',N=330,lock=(1,330))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.14,-11.11,6.05),(0.20,0.00,1.95),30,(0,-.6,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((-1.45,-10.73,6.16),(0.15,0.00,1.95),31,(0,-.6,2.4),2.6)),
 X=dict(k,zoom=(1.,1.07,1.000,.45),tweak=no(('Bob',)),cam=lambda f,u:((0.64,-8.11,4.56),(0.00,0.00,2.00),35.3,(0,-.2,2.2),2.4)),
 C=dict(k,zoom=(1.,1.07,0.000,.45),cam=lambda f,u:((1.83,-10.47,5.51),(0.25,-0.10,1.95),31.4,(.2,-.6,2.2),2.4)))
