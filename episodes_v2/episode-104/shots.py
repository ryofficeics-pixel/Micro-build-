def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep104/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-17.4,4.6),(.0,0,2.45),30,(0,-.8,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((-2.0,-9.6,4.9),(-1.20,0,3.55),35,(-1.6,-.2,3.9),2.4)),
 X=dict(k,cam=lambda f,u:((1.6,-15.6,3.6),(.0,0,2.40),32,(0,-.7,2.3),2.6)),
 C=dict(k,cam=lambda f,u:((-1.8,-15.0,2.2),(.0,-.1,2.45),33,(0,-.6,2.4),2.4)))
