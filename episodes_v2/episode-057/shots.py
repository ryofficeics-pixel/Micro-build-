def soft(bpy):
    bpy.data.objects['bounce'].visible_glossy=False; bpy.data.objects['bounce'].visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
sm=lambda a,b,f:(lambda t:t*t*(3-2*t))(min(1,max(0,(f-a)/(b-a))))
def alone(bpy):      # Luna is not there yet (X), or stands beside the picture with her bucket (R, E)
    soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(('Luna','pail','heap'))]
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep057/w{s}.blend',N=n,lock_objs=('egg',) if s=='A' else ('egg','stick','pail','heap','grains'),lock=(1,n),grow=20,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('A',150,((.45,-5.9,2.05),(-.20,0,1.18),46,(-.5,0,1.3),2.8),tweak=alone),              # hook: the arm is too short
 S=k('B',250,((-.25,-6.6,2.25),(.07,0,1.32),43,(.3,0,1.6),3.0)),               # Luna tips in the salt
 R=k('B',250,((2.2,-4.6,2.3),(-.35,0,1.25),45,(-.5,-.1,1.4),3.0),tweak=alone),              # Bob stirs
 E=k('B',250,((1.9,-3.3,1.0),(-.17,0,.84),35,(0,-.3,.8),4.),tweak=alone),                                                          # the egg leaves the floor
 C=k('B',250,((.60,-4.0,2.10),(-.74,0,1.52),43,(-.8,0,1.6),2.3)))              # Bob and his egg
