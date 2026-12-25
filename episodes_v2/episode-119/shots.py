import sys; sys.path.insert(0,'pipeline/v4'); from props import dusk
def soft(bpy):
    dusk(bpy,.42,.25,.5); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transparent_max_bounces=max(c.transparent_max_bounces,24)
k=dict(tweak=soft,blend='v4/ep119/wT.blend',N=310)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.2,-14.6,3.6),(.10,-.1,1.90),31,(0,-.7,1.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.5,-12.4,3.4),(.25,-.1,1.80),33,(.1,-.6,1.8),2.6)),
 X=dict(k,cam=lambda f,u:((.2,-7.6,2.3),(.0,0,1.85),35,(0,-.12,1.85),2.4)),
 C=dict(k,cam=lambda f,u:((.9,-8.6,2.6),(.30,0,1.80),35,(.2,-.12,1.8),2.4)))
