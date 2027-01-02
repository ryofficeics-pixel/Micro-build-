def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=dict(tweak=soft,blend='v4/ep058/wT.blend',N=250,lock_objs=('water','oil','oildrops','stream'),lock=(1,250),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-11.6,4.0),(0,0,2.35),30,(0,-1.4,2.4),2.8)),
 W=dict(k,zoom=(1,1.05,0.5,0.45),cam=lambda f,u:((1.4,-9.6,3.2),(0,0,2.35),32,(0,-1.4,2.3),2.8)),
 X=dict(k,cam=lambda f,u:((-.6,-7.0,2.5),(0,0,2.35),34,(0,-1.4,2.3),2.4)),
 C=dict(k,cam=lambda f,u:((.8,-6.4,3.6),(0,0,3.0),34,(0,-1.4,2.9),2.4)))
