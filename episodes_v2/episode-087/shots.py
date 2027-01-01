def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep087/w{s}.blend',N=n,lock_objs=('half*','wedge','h*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('W',285,((-.55,-4.5,1.75),(.26,0,1.12),47,(.2,0,1.0),2.8)),             # hook: the log falls in two
 H=k('H',150,((.55,-4.3,1.85),(.28,0,1.14),47,(.2,0,1.1),2.8)),              # hammer on wood: nothing
 W=k('W',285,((-.85,-3.9,1.75),(.12,0,1.10),46,(.1,0,1.0),2.6)),             # wedge, first blow
 C=k('W',285,((-.45,-2.1,1.15),(.02,0,.76),42,(0,0,.7),1.6)),                # close: the crack
 D=k('W',285,((.35,-4.1,1.7),(.30,0,1.16),46,(.3,0,1.1),2.6)))               # in two; both look
