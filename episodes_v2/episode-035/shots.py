def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
def no(*who):
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep035/w{s}.blend',N=n,lock_objs=('waterL','waterR','stream','rider*','bub*'),lock=(1,n),pad=(30,30,30,30),cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('H',150,((-1.08,-7.7,1.9),(-1.13,0,1.18),44,(-1.,-.1,1.2),3.0),tweak=no('Luna')),      # Bob cannot move the glass
 T=k('T',196,((-.16,-10.3,2.15),(-.16,0,1.30),46,(0,-.1,1.3),3.0)),                        # Luna lets go of the end
 R=k('T',196,((.75,-6.0,2.3),(.62,0,1.62),46,(.5,0,1.7),2.2),tweak=no('Bob')),         # over the rim, bubbles ride along
 B=k('T',196,((-1.15,-4.6,1.72),(-1.72,-.3,1.42),46,(-2.1,-.35,1.5),2.0),tweak=no('Luna')),  # Bob sees it
 Y=k('T',196,((1.25,-5.6,1.5),(1.36,0,1.06),46,(1.2,0,.9),2.2)))                       # the low glass fills beside Luna
