def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep094/wT.blend',N=252,lock=(1,252))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.28,-12.32,4.15),(0.15,0.00,2.45),30,(0,-.8,2.4),2.8)),
 W=dict(k,zoom=(1.,1.048,1.000,.45),cam=lambda f,u:((-2.00,-11.31,4.23),(0.00,0.00,2.40),31,(0,-.8,2.3),2.6)),
 X=dict(k,cam=lambda f,u:((1.38,-7.67,3.00),(-0.45,0.00,1.35),34,(-.4,-.7,1.4),2.4)),
 C=dict(k,zoom=(1.,1.07,0.502,.45),cam=lambda f,u:((2.37,-10.12,2.61),(0.55,-0.20,1.90),32,(.6,-.8,1.9),2.4)))
