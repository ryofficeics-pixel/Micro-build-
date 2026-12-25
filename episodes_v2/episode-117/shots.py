def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep117/wT.blend',N=310)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.2,-18.6,4.4),(.32,-.1,1.62),31,(.2,-.7,1.5),2.8)),
 W=dict(k,cam=lambda f,u:((-1.6,-12.2,3.2),(-.85,-.1,1.35),33,(-.9,-.6,1.3),2.6)),
 X=dict(k,cam=lambda f,u:((1.3,-10.0,3.0),(1.65,0,1.35),35,(1.7,-.5,1.2),2.4)),
 C=dict(k,cam=lambda f,u:((.7,-13.6,2.3),(.35,.1,1.05),34,(.3,-.4,1.0),2.6)))
