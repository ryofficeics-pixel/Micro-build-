def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep094/wT.blend',N=190,lock=(1,190))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-15.6,4.6),(.15,0,2.45),30,(0,-.8,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((-2.4,-13.6,4.6),(.00,0,2.40),31,(0,-.8,2.3),2.6)),
 X=dict(k,cam=lambda f,u:((1.6,-8.6,3.2),(-.45,0,1.35),34,(-.4,-.7,1.4),2.4)),
 C=dict(k,cam=lambda f,u:((2.6,-11.4,2.7),(.55,-.2,1.90),32,(.6,-.8,1.9),2.4)))
