def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep100/wT.blend',N=320,lock=(1,320))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-13.6,4.2),(.0,0,2.05),31,(0,-.6,2.1),2.8)),
 W=dict(k,cam=lambda f,u:((1.8,-12.6,4.4),(.0,0,2.00),31,(0,-.6,2.0),2.6)),
 X=dict(k,cam=lambda f,u:((-.8,-7.6,4.6),(.0,0,2.45),35,(0,-.2,2.5),2.4)),
 C=dict(k,cam=lambda f,u:((-1.8,-10.8,2.6),(.0,-.1,2.05),33,(0,-.6,2.1),2.4)))
