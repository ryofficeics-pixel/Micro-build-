def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep107/w{s}.blend',N=n,lock_objs=('balloon*','nails','disc','knot'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('B',150,((.15,-3.4,1.65),(.03,0,1.14),45,(0,0,1.1),2.2)),               # hook: bang
 F=k('B',150,((.55,-3.1,1.55),(.24,.1,1.28),45,(.2,.1,1.3),2.0)),            # what is left
 L=k('L',200,((-.30,-3.9,1.75),(-.22,0,1.06),46,(-.1,0,1.1),2.6)),           # a hundred
 C=k('L',200,((.10,-2.0,1.12),(.0,0,.99),45,(0,0,1.0),1.5)),                 # close: flat
 D=k('L',200,((.25,-3.5,1.70),(-.20,0,1.14),46,(-.1,0,1.1),2.4)))            # she leans on it
