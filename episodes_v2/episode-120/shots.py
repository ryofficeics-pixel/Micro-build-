import sys; sys.path.insert(0,'pipeline/v4'); from props import dusk
def soft(bpy):
    dusk(bpy,.55,.45,.6); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep120/wT.blend',N=310)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.2,-20.4,4.4),(.15,-.1,2.55),31,(.1,-.7,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((-.9,-12.0,4.9),(-.05,0,3.95),33,(0,0,3.95),2.6)),
 C=dict(k,cam=lambda f,u:((1.2,-9.4,3.9),(.55,0,3.02),35,(.5,0,3.),2.4)),
 X=dict(k,cam=lambda f,u:((1.1,-10.4,2.3),(.55,0,1.62),35,(.5,0,1.6),2.4)))
