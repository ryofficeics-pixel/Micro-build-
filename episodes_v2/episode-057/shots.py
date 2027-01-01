def soft(bpy):
    bpy.data.objects['bounce'].visible_glossy=False; bpy.data.objects['bounce'].visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
sm=lambda a,b,f:(lambda t:t*t*(3-2*t))(min(1,max(0,(f-a)/(b-a))))
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep057/w{s}.blend',N=n,lock_objs=('egg',) if s=='A' else ('egg','stick','pail','heap','grains'),lock=(1,n),grow=20,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
def rise(f,u): z=.55+.45*sm(118,160,f); return ((.35,-3.5,z+.10),(.05,0,z),40,(.1,-.3,z),4.)      # follows the egg
SHOTS=dict(
 X=k('A',150,((.35,-5.6,2.05),(-.30,0,1.18),48,(-.5,0,1.3),2.8)),              # hook: the arm is too short
 S=k('B',250,((-.05,-6.3,2.20),(.30,0,1.40),52,(.3,0,1.6),2.8)),               # Luna tips in the salt
 R=k('B',250,((.35,-5.0,2.30),(-.35,0,1.30),48,(-.4,0,1.4),2.8)),              # Bob stirs
 E=k('B',250,rise),                                                          # the egg leaves the floor
 C=k('B',250,((.60,-4.0,2.10),(-.74,0,1.52),43,(-.8,0,1.6),2.3)))              # Bob and his egg
