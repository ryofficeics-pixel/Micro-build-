def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep091/wT.blend',N=320,lock=(1,320))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.12,-10.88,3.72),(0.55,0.00,2.55),30,(0,-.6,2.6),2.8)),
 W=dict(k,cam=lambda f,u:((1.52,-10.02,3.47),(0.70,0.00,2.50),31,(.4,-.6,2.5),2.6)),
 X=dict(k,cam=lambda f,u:((-1.45,-6.60,4.31),(-0.20,0.00,3.55),36,(0,-.2,3.6),2.4)),
 C=dict(k,cam=lambda f,u:((2.23,-8.93,2.91),(1.25,-0.20,2.35),33,(1.2,-.4,2.4),2.4)))
