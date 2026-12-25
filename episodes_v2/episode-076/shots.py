def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep076/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-10.9,5.9),(-.1,-.4,.75),31,(0,-.8,.9),2.8)),
 W=dict(k,cam=lambda f,u:((1.0,-10.6,5.5),(-.1,-.4,.75),33,(0,-.8,.9),2.6)),
 X=dict(k,cam=lambda f,u:((-.7,-5.6,3.0),(-.1,0,.62),34,(-.1,-.2,.6),2.4)),
 C=dict(k,cam=lambda f,u:((.1,-5.9,3.0),(1.70,0,.62),35,(1.9,-.2,.6),2.4)))
