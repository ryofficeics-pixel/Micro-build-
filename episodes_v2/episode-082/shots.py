import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.45,.25,.60); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=eve,blend='v4/ep082/wT.blend',N=300,lock=(1,300),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.30,-8.81,5.02),(0.00,0.10,0.95),31,(0,0,.6),2.8)),
 W=dict(k,cam=lambda f,u:((-1.40,-8.07,4.11),(0.00,0.10,1.00),32,(0,-.1,.6),2.6)),
 X=dict(k,cam=lambda f,u:((0.88,-5.16,3.47),(0.55,0.15,0.60),36,(.8,0,.3),2.4)),
 C=dict(k,cam=lambda f,u:((-.4,-6.4,4.4),(-.05,.3,.70),38,(0,.2,.5),2.6)))
