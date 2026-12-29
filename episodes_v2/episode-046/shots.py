def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=dict(tweak=soft,blend='v4/ep046/wT.blend',N=220,lock_objs=('bead0','spoon','string','pencil*'),lock=(1,220),grow=24)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-14.4,4.6),(.2,0,3.15),29,(0,-.2,3.),2.8)),
 W=dict(k,zoom=(1,1.07,0.4,0.45),cam=lambda f,u:((-1.3,-6.6,3.0),(-.45,0,2.75),32,(-.6,0,2.6),2.4)),
 X=dict(k,cam=lambda f,u:((.3,-5.4,6.6),(.18,0,5.5),34,(.1,-.2,5.4),2.4)),
 C=dict(k,cam=lambda f,u:((.6,-10.2,5.0),(.1,0,3.9),30,(0,-.1,4.4),2.8)))
