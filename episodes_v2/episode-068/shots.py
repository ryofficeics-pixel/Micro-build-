def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep068/w{s}.blend',N=n,lock_objs=dict(D=('coldwater','hotwater','colddrop*','hotdrop*','*pipette','*inkin','*teat'),H=('coldwater','hotwater'))[s],lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('D',200,((.25,-7.7,2.4),(0,0,1.55),48,(0,-.6,1.2),2.8)),                  # hook: both glasses, both drippers
 A=k('D',200,((-.35,-4.6,2.55),(-1.30,0,1.75),49,(-1.3,-.4,1.8),2.8)),          # Bob and the cold glass
 L=k('D',200,((.35,-4.6,2.55),(1.30,0,1.75),49,(1.3,-.4,1.8),2.8)),             # Luna and the hot glass
 H=k('H',210,((-.2,-5.0,2.0),(.22,0,1.28),47,(.2,-.3,1.3),2.8)),                # Bob's hands on the hot glass
 B=k('H',210,((.75,-3.4,1.85),(-.22,0,1.42),40,(-.35,0,1.6),2.0)))              # he blows on his fingers
