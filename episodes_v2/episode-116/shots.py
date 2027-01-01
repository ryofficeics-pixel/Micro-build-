def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
k=lambda n,cam,**q:dict(dict(tweak=soft,blend='v4/ep116/wS.blend',N=n,lock_objs=('beans*','nut*','jar*','lid*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k(460,((.05,-3.1,1.56),(.10,0,1.16),46,(.1,0,1.1),2.2)),                  # hook: shaking
 A=k(460,((.35,-3.9,1.66),(.14,0,1.10),46,(.1,0,1.1),2.6)),                  # he can't reach it
 B=k(460,((-.15,-3.4,1.60),(.12,0,1.14),46,(.1,0,1.1),2.4)),                 # lid on, shake
 C=k(460,((.10,-1.75,1.10),(-.05,0,.93),45,(-.05,0,.9),1.2)),                # close: it climbs
 D=k(460,((.10,-2.7,1.52),(.06,0,1.20),46,(0,0,1.2),1.9)))                   # there it is
