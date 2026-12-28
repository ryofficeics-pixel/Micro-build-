def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep124/wT.blend',N=350,lock=(1,350))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-10.9,4.9),(0,-.4,1.05),31,(0,-.8,1.1),2.8)),
 W=dict(k,zoom=(1.,1.06,0.064,.45),cam=lambda f,u:((1.5,-10.6,4.6),(0,-.4,1.05),33,(0,-.8,1.1),2.6)),
 X=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((-.4,-7.4,3.1),(0,0,1.25),34,(0,-.2,1.3),2.4)),
 C=dict(k,cam=lambda f,u:((.5,-5.4,2.6),(0,0,1.40),36,(0,-.2,1.4),2.4)))
