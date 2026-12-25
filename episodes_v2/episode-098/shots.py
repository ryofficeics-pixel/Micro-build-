def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep098/wT.blend',N=340,lock=(1,340))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-13.4,8.0),(.0,-.5,.75),32,(0,-.8,.8),2.8)),
 W=dict(k,cam=lambda f,u:((-2.6,-12.4,6.4),(-.05,-.5,.80),32,(0,-.6,.8),2.6)),
 X=dict(k,cam=lambda f,u:((.2,-7.0,7.6),(.0,.0,.65),33,(0,0,.65),2.6)),
 C=dict(k,cam=lambda f,u:((1.9,-10.4,4.6),(.05,-.5,.85),33,(.1,-.6,.9),2.4)))
