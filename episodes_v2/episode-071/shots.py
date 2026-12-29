def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=dict(tweak=soft,blend='v4/ep071/wT.blend',N=290,lock_objs=('plainice','flaskice','plainwater','flaskwater','minute','hour'),lock=(1,290),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.24,-10.60,3.70),(0.00,0.00,2.55),30,(0,-.8,2.2),2.8)),
 W=dict(k,zoom=(1,1.03,0.5,0.45),cam=lambda f,u:((0.81,-9.72,3.39),(0.00,0.00,2.45),31,(0,-.8,2.2),2.6)),
 X=dict(k,zoom=(1,1.07,0.3,0.45),cam=lambda f,u:((-.7,-6.4,2.8),(-1.15,0,1.5),34,(-1.3,0,1.2),2.4)),
 C=dict(k,cam=lambda f,u:((1.0,-6.6,2.8),(1.3,0,1.6),34,(1.3,0,1.2),2.4)))
