def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
def no(*who):
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep036/w{s}.blend',N=n,lock_objs=('waterJ','diver*','membrane','band*'),lock=(1,n),pad=(30,30,30,30),cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('A',150,((.1,-6.0,1.5),(0,.1,1.05),48,(0,.1,1.),2.4),tweak=no('Luna')),           # hook: magic hands over the jar, nothing happens
 W=k('A',150,((-.5,-7.0,1.8),(-.55,.2,1.05),46,(-.5,.3,1.2),2.8)),                     # Luna laughs
 T=k('T',215,((-.5,-7.0,1.8),(-.50,.2,1.05),46,(-.4,.3,1.2),2.8)),                     # he leans on the lid
 C=k('T',215,((.1,-4.6,.95),(0,0,.64),62,(0,0,.6),1.3)),                               # the diver goes down
 B=k('T',215,((.15,-4.4,1.35),(0,.45,1.32),50,(0,.55,1.5),2.0),tweak=no('Luna')))      # his face: it obeys!
