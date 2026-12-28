import sys; sys.path.insert(0,'pipeline/v4'); from props import dusk
def soft(bpy):
    dusk(bpy,.42,.25,.5); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transparent_max_bounces=max(c.transparent_max_bounces,24)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep119/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.12,-11.05,3.18),(0.10,-0.10,1.90),31,(0,-.7,1.8),2.8)),
 W=dict(k,zoom=(1.,1.07,0.424,.45),cam=lambda f,u:((1.43,-11.68,3.31),(0.25,-0.10,1.80),33,(.1,-.6,1.8),2.6)),
 X=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((0.15,-5.86,2.20),(0.00,0.00,1.85),35,(0,-.12,1.85),2.4)),
 C=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((0.83,-7.55,2.50),(0.30,0.00,1.80),35,(.2,-.12,1.8),2.4)))
