def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
def no(*who):
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep039/w{s}.blend',N=n,lock_objs=('waterJ','jar','coin','stream'),lock=(1,n),pad=(30,30,30,30),cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('H',150,((.05,-7.4,1.1),(.12,.1,.94),46,(.2,.1,1.),2.6),zoom=(1.,1.04,.3,.45)),                 # hook: Bob searches round the glass
 P=k('P',185,((0,-6.9,2.95),(0,.1,.92),46,(0,.2,1.1),2.8)),                    # pour, and it is gone
 Z=k('P',185,((-.25,-4.0,2.05),(0,0,.44),52,(0,0,.4),1.5),tweak=no('Luna','Bob')),   # close: the coin fades out
 Q=k('Q',160,((.1,-7.3,1.95),(.1,.1,1.08),46,(0,.2,1.2),2.8)),                   # did you take it?
 U=k('U',165,((.1,-2.2,3.55),(0,.10,.72),44,(0,.2,.8),2.0)),                   # from above: there it is
 B=k('U',165,((.3,-4.6,1.9),(0,.6,1.36),50,(0,.7,1.5),2.0)))                   # his face
