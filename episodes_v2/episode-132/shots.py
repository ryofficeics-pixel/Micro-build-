def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep132/wT.blend',N=430,lock=(1,430))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-11.6,4.4),(0,-.5,1.45),31,(0,-.6,1.6),2.8)),
 W=dict(k,cam=lambda f,u:((2.0,-11.4,4.6),(0,-.5,1.45),32,(0,-.6,1.6),2.6)),
 X=dict(k,cam=lambda f,u:((3.6,-6.6,4.6),(1.30,0,2.05),36,(1.4,-.2,2.2),2.4)),
 C=dict(k,cam=lambda f,u:((-.5,-9.2,3.0),(.0,-.1,1.75),32,(.5,-.2,1.9),2.4)))
