def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep096/wT.blend',N=330,lock=(1,330))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.14,-11.11,6.05),(0.20,0.00,1.95),30,(0,-.6,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((-1.45,-10.73,6.16),(0.15,0.00,1.95),31,(0,-.6,2.4),2.6)),
 X=dict(k,cam=lambda f,u:((0.64,-8.11,4.56),(0.00,0.00,2.00),36,(0,-.2,2.2),2.4)),
 C=dict(k,cam=lambda f,u:((1.83,-10.47,5.51),(0.25,-0.10,1.95),33,(.2,-.6,2.2),2.4)))
