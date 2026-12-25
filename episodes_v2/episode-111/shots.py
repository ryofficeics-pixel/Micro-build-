def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep111/wT.blend',N=310)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.2,-17.8,5.0),(.35,-.1,2.45),31,(.2,-.7,2.3),2.8)),
 W=dict(k,cam=lambda f,u:((1.8,-15.6,4.4),(.30,-.1,2.45),33,(.2,-.7,2.3),2.6)),
 X=dict(k,cam=lambda f,u:((.6,-8.2,4.6),(-1.10,0,3.75),36,(-1.0,-.1,3.7),2.4)),
 C=dict(k,cam=lambda f,u:((2.6,-9.8,2.6),(1.05,-.1,1.55),38,(1.2,-.4,1.2),2.4)))
