def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep078/wT.blend',N=270,lock_objs=('mag*','mark*','tw*jaw*','glass*','ring*'),lock=(1,270),grow=16)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-14.2,4.3),(.05,0,2.75),31,(0,-.6,2.6),2.8)),
 W=dict(k,cam=lambda f,u:((1.6,-13.0,3.6),(.10,0,2.75),32,(.3,-.6,2.6),2.6)),
 X=dict(k,cam=lambda f,u:((.2,-6.4,3.2),(.62,0,3.05),34,(1.0,-.2,3.0),2.4)),
 C=dict(k,cam=lambda f,u:((-.8,-7.4,2.3),(.05,-.3,1.10),35,(.2,-.8,1.0),2.4)))
