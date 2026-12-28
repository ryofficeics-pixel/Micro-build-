def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep125/wT.blend',N=330,lock=(1,330))
SHOTS=dict(
 A=dict(k,zoom=(1.,1.07,0.798,.45),cam=lambda f,u:((-.3,-11.0,5.2),(0,-.7,.80),31,(0,-.9,.9),2.8)),
 W=dict(k,zoom=(1.,1.025,0.444,.45),cam=lambda f,u:((1.7,-10.7,5.6),(0,-.7,.80),31.5,(0,-.9,.9),2.6)),
 X=dict(k,tweak=no(('Bob',)),cam=lambda f,u:((-.2,-9.6,2.3),(0,0,.90),33,(0,-.4,.9),2.4)),
 C=dict(k,cam=lambda f,u:((.7,-7.6,6.4),(.05,-.2,.75),35,(.4,-.2,.9),2.4)))
