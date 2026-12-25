def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep088/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.27,-10.00,3.41),(0.10,0.00,2.05),31,(0,-.6,2.0),2.8)),
 W=dict(k,cam=lambda f,u:((1.53,-9.31,3.19),(0.15,0.00,2.05),32,(0,-.6,2.0),2.6)),
 X=dict(k,cam=lambda f,u:((1.0,-4.6,2.9),(1.15,0,2.22),40,(1.2,-.1,2.2),2.4)),
 C=dict(k,cam=lambda f,u:((1.5,-8.6,3.0),(.75,-.2,1.95),34,(.8,-.3,2.0),2.4)))
