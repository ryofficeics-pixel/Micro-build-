def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep098/wT.blend',N=340,lock=(1,340))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.24,-10.97,6.63),(0.00,-0.50,0.75),32,(0,-.8,.8),2.8)),
 W=dict(k,cam=lambda f,u:((-2.22,-10.61,5.56),(-0.05,-0.50,0.80),32,(0,-.6,.8),2.6)),
 X=dict(k,cam=lambda f,u:((.2,-7.0,7.6),(.0,.0,.65),33,(0,0,.65),2.6)),
 C=dict(k,cam=lambda f,u:((1.9,-10.4,4.6),(.05,-.5,.85),33,(.1,-.6,.9),2.4)))
