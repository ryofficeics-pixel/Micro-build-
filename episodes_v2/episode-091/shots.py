def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep091/w{s}.blend',N=n,lock_objs=('arm','tail','load','slab*'),lock=(1,n),grow=26,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('W',330,((.35,-4.6,1.8),(-.10,0,1.13),48,(-.1,.3,1.1),2.8)),             # hook: both hang things on it
 T=k('T',150,((-.75,-4.3,1.75),(-.12,0,1.14),47,(-.2,.3,1.1),2.8)),           # it tips
 W=k('W',330,((.60,-4.0,1.65),(-.06,0,1.12),46,(.0,.3,1.1),2.6)),             # iron on the short arm
 C=k('W',330,((-.55,-4.2,1.8),(-.12,0,1.14),47,(-.1,.3,1.1),2.6)),            # the load goes out, the iron follows
 D=k('W',330,((.20,-3.1,1.70),(-.08,.2,1.30),45,(-.1,.4,1.3),2.2)))           # faces
