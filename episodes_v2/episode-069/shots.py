def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep069/wT.blend',N=290,lock_objs=('drytail','wettail','drycolumn','wetcolumn','dryerlamp'),lock=(1,290))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.30,-10.92,3.97),(0.00,0.00,3.00),30,(0,-.8,2.8),2.8)),
 W=dict(k,cam=lambda f,u:((1.54,-9.60,3.49),(-0.25,0.00,2.75),31,(0,-.8,2.8),2.6)),
 X=dict(k,cam=lambda f,u:((1.4,-6.4,3.7),(.80,0,3.15),36,(.8,0,3.1),2.6)),
 C=dict(k,zoom=(1.06,1.13,0.05,0.45),cam=lambda f,u:((-.5,-8.0,3.4),(.0,0,3.1),35,(0,0,3.1),2.6)))
