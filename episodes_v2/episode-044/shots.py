def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
def no(*who):
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep044/w{s}.blend',N=n,lock_objs=('glass*','water*','stream*','stick*','sball*'),lock=(1,n),pad=(30,30,30,30),cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('E',150,((.35,-5.4,1.65),(.86,.5,1.05),54,(.87,.5,1.1),2.4),tweak=no('Luna')),      # hook: Bob, all the same note, he gives up
 W=k('W',165,((-.1,-8.0,1.75),(0,.5,1.02),50,(0,.3,1.1),3.0)),                            # water goes in
 M=k('M',250,((0,-8.0,1.75),(0,.5,1.02),50,(0,.3,1.1),3.0)),                              # the tune
 L=k('M',250,((-1.5,-4.8,1.55),(-.88,.5,1.10),54,(-.87,.5,1.1),2.2),tweak=no('Bob')),     # Luna plays the low ones
 C=k('M',250,((1.0,-3.6,1.45),(.35,0,.72),46,(.6,0,.7),1.6)))                             # sticks on the rims
