def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep097/w{s}.blend',N=n,lock_objs=('cup','hoop','arm*','water','hub','grip','bucket','foam*'),lock=(1,n),grow=30,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('S',330,((.30,-4.9,1.75),(-.22,0,1.22),48,(-.2,0,1.2),3.0)),            # hook: over the top
 B=k('B',150,((-.45,-4.5,1.75),(-.08,0,1.06),47,(-.1,0,1.1),2.8)),           # slowly: all fall out
 S=k('S',330,((-.50,-4.7,1.75),(-.24,0,1.20),48,(-.2,0,1.2),3.0)),           # a push, a bigger push
 C=k('S',330,((.05,-3.0,1.60),(-.22,0,1.32),45,(-.2,0,1.3),2.2)),            # close: flat against the cup
 D=k('S',330,((.25,-4.5,1.80),(-.28,0,1.26),47,(-.2,0,1.2),2.8)))            # both
