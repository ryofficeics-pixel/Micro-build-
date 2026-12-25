def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep095/wT.blend',N=200,lock=(1,200))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.5,-14.2,5.4),(.0,.9,1.55),32,(0,.2,1.5),2.8)),
 W=dict(k,cam=lambda f,u:((-5.6,-11.4,4.4),(.0,1.2,1.60),31,(-.3,.8,1.6),2.6)),
 X=dict(k,cam=lambda f,u:((.4,-7.8,3.9),(.0,.6,1.35),34,(0,.2,1.4),2.4)),
 C=dict(k,cam=lambda f,u:((2.6,-9.8,2.6),(.10,.2,1.15),32,(0,-.3,1.2),2.4)))
