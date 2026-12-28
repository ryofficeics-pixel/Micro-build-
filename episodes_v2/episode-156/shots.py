def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep156/wT.blend',N=400,lock_objs=('ball*','plate*'),lock=(1,400))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.5,-12.8,4.4),(0,0,1.75),29,(0,0,1.6),2.8)),
 W=dict(k,cam=lambda f,u:((1.8,-12.6,4.2),(0,0,1.75),29,(0,0,1.6),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.0,-6.4,2.3),(.35,-.5,1.0),29,(-.5,-.6,.8),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.6,-8.6,4.0),(.1,.5,2.1),29,(0,.6,2.),2.8)))
