def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep084/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-14.0,4.1),(.05,0,2.75),31,(0,-.5,2.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.4,-12.8,3.6),(.10,0,2.70),32,(0,-.5,2.7),2.6)),
 X=dict(k,cam=lambda f,u:((-.7,-7.6,3.3),(.05,0,2.85),35,(0,0,2.8),2.4)),
 C=dict(k,cam=lambda f,u:((.4,-8.6,2.3),(.05,-.2,2.35),36,(0,-.4,2.2),2.4)))
