def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=dict(tweak=soft,blend='v4/ep065/wT.blend',N=310,lock_objs=('icecube','icebubbles','frostpatch','string','ring','rod','salt','drips','water'),lock=(1,310),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-11.0,3.9),(.05,0,2.35),30,(0,-1.0,2.6),2.6)),
 W=dict(k,cam=lambda f,u:((1.2,-10.2,3.7),(.05,0,2.20),31,(0,-1.0,2.3),2.6)),
 X=dict(k,cam=lambda f,u:((-.5,-5.6,4.2),(0,0,2.45),36,(0,-.4,2.3),2.4)),
 C=dict(k,cam=lambda f,u:((.9,-6.6,3.4),(0,0,3.0),34,(0,-.4,3.0),2.4)))
