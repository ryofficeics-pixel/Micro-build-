def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep155/wT.blend',N=480,lock_objs=('sheet*','cup*','card*','pushrod'),lock=(1,480))
SHOTS=dict(
 A=dict(k,zoom=(1.,1.07,0.552,.45),cam=lambda f,u:((-.3,-7.6,2.7),(0,-.2,1.02),32,(.4,-.4,1.1),2.8)),
 W=dict(k,cam=lambda f,u:((1.5,-7.4,2.7),(0,-.2,1.02),32,(0,-.4,1.1),2.6)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.1,-4.3,1.52),(0,0,1.10),34,(0,-.3,1.13),2.6)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((1.12,-2.05,1.26),(.66,0,1.12),36,(.66,-.3,1.14),4.)))
