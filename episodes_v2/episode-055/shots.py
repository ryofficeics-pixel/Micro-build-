def soft(bpy): bpy.data.objects['bounce'].visible_glossy=False
sm=lambda a,b,f:(lambda t:t*t*(3-2*t))(min(1,max(0,(f-a)/(b-a))))
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep055/w{s}.blend',N=n,lock_objs=('balloon*',),lock=(1,n),grow=20,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('R',190,((.9,-6.3,1.9),(-3.1,0,1.2),42,(-3.4,0,1.35),3.2)),                                                              # hook: Bob lets go
 P=k('P',190,((-.84,-7.7,1.9),(-2.64,0,1.15),38.5,(-3.2,0,1.3),3.2)),              # the shove
 G=k('R',190,((6.6,-1.6,2.1),(0,0,1.15),30,(1.5,0,1.4),4.5)),                                                               # along with it
 W=k('R',190,((-1.7,-3.5,1.65),(-4.15,0,1.32),40,(-4.2,0,1.5),2.3)),             # Bob's face in the wind
 L=k('R',190,((2.7,-4.4,2.15),(3.0,0,1.38),47,(3.3,0,1.5),2.6)))                 # Luna catches it
