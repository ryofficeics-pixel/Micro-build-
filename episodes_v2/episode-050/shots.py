def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
def no(*who):
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep050/w{s}.blend',N=n,lock_objs=('lid*','bneck','bring','bcap','balloon'),lock=(1,n),grow=14,cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('S',165,((-1.0,-5.6,1.6),(-.62,0,1.02),53,(-1.0,-.1,1.3),2.4),tweak=no('Luna')),        # hook: Bob shoves, it stops dead
 G=k('G',250,((0,-8.6,1.9),(0,0,1.12),42,(0,-.1,1.3),3.0)),                               # Luna pushes: it glides, to and fro
 C=k('G',250,((-.7,-5.0,1.0),(-1.02,0,.85),52,(-1.2,-.1,.9),2.4)),                          # low: floating past, into Bob's hands
 B=k('G',250,((-.55,-4.6,1.65),(-1.27,0,1.25),54,(-1.55,-.1,1.5),2.3),tweak=no('Luna')))   # Bob cannot believe it
