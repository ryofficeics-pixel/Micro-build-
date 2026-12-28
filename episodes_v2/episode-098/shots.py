def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep098/wT.blend',N=340,lock=(1,340))
SHOTS=dict(
 A=dict(k,zoom=(1.,1.03,0.464,.45),cam=lambda f,u:((-0.24,-10.97,6.63),(0.00,-0.50,0.75),32,(0,-.8,.8),2.8)),
 W=dict(k,zoom=(1.,1.07,0.911,.45),cam=lambda f,u:((-2.40,-11.45,5.95),(-0.05,-0.50,0.80),32,(0,-.6,.8),2.6)),
 X=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((.2,-7.0,7.6),(.0,.0,.65),33,(0,0,.65),2.6)),
 C=dict(k,zoom=(1.,1.07,1.000,.45),tweak=no(('Bob',)),cam=lambda f,u:((1.9,-10.4,4.6),(.05,-.5,.85),33,(.1,-.6,.9),2.4)))
