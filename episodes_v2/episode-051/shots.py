def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=dict(tweak=soft,blend='v4/ep051/wT.blend',N=250,lock_objs=('ball','ballmark','ribbon*','pencil*'),lock=(1,250))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.24,-12.57,4.93),(0.20,0.00,4.15),29,(.2,-.2,4.5),2.8)),
 W=dict(k,cam=lambda f,u:((1.6,-11.2,5.6),(.25,0,5.35),30,(.25,-.2,5.9),2.6)),
 X=dict(k,zoom=(1.18,1.26,0.9,1),cam=lambda f,u:((-.8,-7.4,7.2),(.25,0,6.45),32,(.25,-.3,6.8),2.4)),
 C=dict(k,cam=lambda f,u:((-2.6,-9.4,2.2),(.40,0,3.5),31,(-.3,-.5,3.6),2.6)))
