def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep087/wT.blend',N=290,lock=(1,290))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-14.0,4.4),(.05,0,2.55),31,(0,-.5,2.3),2.8)),
 W=dict(k,cam=lambda f,u:((1.7,-12.2,3.9),(.05,0,2.55),32,(0,-.5,2.3),2.6)),
 X=dict(k,cam=lambda f,u:((-.7,-6.6,3.4),(.0,0,2.05),36,(0,-.6,2.1),2.4)),
 C=dict(k,cam=lambda f,u:((.6,-8.8,2.9),(.05,-.2,1.55),35,(0,-.6,1.5),2.4)))
