def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=dict(tweak=soft,blend='v4/ep063/wT.blend',N=260,lock_objs=('egg','water','ice*'),lock=(1,260),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-13.0,4.0),(.0,0,2.6),30,(0,-1.2,2.4),2.8)),
 W=dict(k,zoom=(1,1,0.5,0.45),cam=lambda f,u:((1.1,-9.9,3.4),(.05,0,2.55),30,(0,-1.2,2.4),2.8)),
 X=dict(k,cam=lambda f,u:((-.6,-6.2,5.0),(0,0,4.25),36,(0,-.5,4.4),2.4)),
 C=dict(k,cam=lambda f,u:((.7,-7.6,3.2),(0,0,2.75),33,(0,-.6,2.6),2.4)))
