def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep125/wT.blend',N=330,lock=(1,330))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-11.0,5.2),(0,-.7,.80),31,(0,-.9,.9),2.8)),
 W=dict(k,cam=lambda f,u:((1.7,-10.7,5.6),(0,-.7,.80),33,(0,-.9,.9),2.6)),
 X=dict(k,cam=lambda f,u:((-.2,-9.6,2.3),(0,0,.90),33,(0,-.4,.9),2.4)),
 C=dict(k,cam=lambda f,u:((.7,-7.6,6.4),(.05,-.2,.75),35,(.4,-.2,.9),2.4)))
