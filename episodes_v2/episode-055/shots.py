def soft(bpy): bpy.data.objects['bounce'].visible_glossy=False
sm=lambda a,b,f:(lambda t:t*t*(3-2*t))(min(1,max(0,(f-a)/(b-a))))
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep055/w{s}.blend',N=n,lock_objs=('balloon*',),lock=(1,n),grow=20,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
def go(f,u): x=-3.3+6.0*sm(46,128,f); e=sm(84,136,f); return ((x+2.5-2.3*e,-6.5-.7*e,1.75),(x,0,1.30),49,(x,0,1.3),2.8)      # ahead of the balloon, then beside it and Luna
def off(f,u): x=-2.75+2.9*sm(54,122,f); return ((x+3.2-2.2*sm(54,122,f),-6.6,1.75),(x,0,1.30),49,(x,0,1.35),2.8)      # Bob first, then after the balloon
SHOTS=dict(
 X=k('R',190,off),                                                              # hook: Bob lets go
 P=k('P',190,((-2.0,-7.0,1.70),(-2.1,0,1.28),51,(-2.4,0,1.3),2.8)),              # the shove
 G=k('R',190,go),                                                               # along with it
 W=k('R',190,((-1.7,-3.5,1.65),(-4.15,0,1.32),40,(-4.2,0,1.5),2.3)),             # Bob's face in the wind
 L=k('R',190,((.6,-4.4,1.75),(2.95,0,1.40),47,(3.3,0,1.5),2.3)))                 # Luna catches it
