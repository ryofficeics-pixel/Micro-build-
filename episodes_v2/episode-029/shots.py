def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False; c=bpy.context.scene.cycles; c.glossy_bounces=max(c.glossy_bounces,6); c.max_bounces=max(c.max_bounces,10)
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep029/w{s}.blend',N=n,lock_objs=('tubeU*','mirror*'),lock=(1,n),pad=(30,30,30,30))
SHOTS=dict(
 A=dict(k('H',130),cam=lambda f,u:((.2,-10.4,2.9),(-.05,0,1.65),31,(-.2,-.2,1.5),2.4)),
 W=dict(k('T',150),cam=lambda f,u:((-2.2,-9.0,2.9),(-.10,0,1.80),31,(-1.2,-.2,1.7),2.2)),
 B=dict(k('T',150),cam=lambda f,u:((-2.10,-.03,1.47),(-1.25,0,1.44),43,(3.4,0,1.44),2.0)),
 C=dict(k('E',150),cam=lambda f,u:((1.2,-5.2,2.6),(1.75,0,2.05),33,(2.2,-.1,2.3),1.6)),
 Y=dict(k('E',150),cam=lambda f,u:((-.7,-9.6,2.9),(-.05,0,1.75),30,(-.2,-.2,1.6),2.4)))
