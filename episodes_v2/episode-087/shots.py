def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep087/wT.blend',N=290,lock=(1,290))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.28,-10.31,3.91),(0.05,0.00,2.55),31,(0,-.5,2.3),2.8)),
 W=dict(k,cam=lambda f,u:((1.36,-9.65,3.62),(0.05,0.00,2.55),32,(0,-.5,2.3),2.6)),
 X=dict(k,cam=lambda f,u:((-.7,-6.6,3.4),(.0,0,2.05),36,(0,-.6,2.1),2.4)),
 C=dict(k,cam=lambda f,u:((.6,-8.8,2.9),(.05,-.2,1.55),35,(0,-.6,1.5),2.4)))
