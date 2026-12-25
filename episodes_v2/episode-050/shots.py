def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=dict(tweak=soft,blend='v4/ep050/wT.blend',N=230,lock_objs=('disc*','label*','cap*','balloon*','rul*'),lock=(1,230))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.6,-12.6,5.4),(.15,0,1.15),30,(0,-.4,1.),2.8)),
 W=dict(k,cam=lambda f,u:((-3.4,-9.9,6.4),(-.15,0,.70),31,(-.6,0,.9),2.8)),
 X=dict(k,cam=lambda f,u:((-.4,-6.0,1.5),(-.65,-.2,.95),33,(-.8,-.9,.4),2.2)),
 C=dict(k,cam=lambda f,u:((-1.6,-7.6,3.8),(1.35,.2,1.1),31,(1.4,-1.0,1.2),2.6)))
