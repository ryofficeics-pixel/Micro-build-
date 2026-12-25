def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep076/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-13.8,3.9),(-.1,0,1.0),31,(0,-.8,.9),2.8)),
 W=dict(k,cam=lambda f,u:((1.2,-12.2,3.4),(-.1,0,1.05),32,(0,-.8,.9),2.6)),
 X=dict(k,cam=lambda f,u:((-.9,-5.6,2.2),(-.1,0,.62),34,(-.1,-.2,.6),2.4)),
 C=dict(k,cam=lambda f,u:((1.2,-5.8,2.2),(1.75,0,.65),35,(1.9,-.2,.6),2.4)))
