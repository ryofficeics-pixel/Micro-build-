def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep127/wT.blend',N=430,lock=(1,430))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-10.6,6.3),(0,-.4,1.15),31,(0,-.8,1.1),2.8)),
 W=dict(k,cam=lambda f,u:((2.2,-10.4,5.8),(0,-.4,1.20),32,(0,-.8,1.2),2.6)),
 X=dict(k,cam=lambda f,u:((-.2,-6.3,6.6),(0,0,.72),33,(0,-.2,.6),2.4)),
 C=dict(k,cam=lambda f,u:((-3.4,-6.9,4.3),(0,0,.95),35,(0,-.2,.8),2.4)))
