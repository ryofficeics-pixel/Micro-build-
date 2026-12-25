def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep089/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.23,-11.78,3.62),(0.00,0.00,2.30),30,(0,-.6,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((1.59,-11.56,3.89),(0.65,0.00,2.40),32,(.6,-.5,2.5),2.6)),
 X=dict(k,cam=lambda f,u:((1.2,-6.6,3.6),(1.05,0,2.72),36,(1,-.2,2.7),2.4)),
 C=dict(k,cam=lambda f,u:((-1.79,-7.37,3.38),(-1.00,-0.20,2.55),35,(-1,-.3,2.6),2.4)))
