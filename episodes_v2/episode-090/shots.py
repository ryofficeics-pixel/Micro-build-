def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep090/w{s}.blend',N=n,lock_objs=('piston*','prod*','plate*','mat','water*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('P',300,((.35,-5.0,1.9),(.22,0,1.20),48,(.1,0,1.1),2.8)),                # hook: Bob goes up
 A=k('A',150,((.45,-4.5,1.9),(-.04,0,1.28),47,(-.1,0,1.2),2.8)),              # she heaves: nothing
 P=k('P',300,((-.35,-4.3,1.55),(.20,0,1.06),47,(.1,0,1.0),2.8)),              # the pistons
 C=k('P',300,((.85,-4.2,2.05),(.10,0,1.36),46,(-.1,0,1.3),2.6)),              # up there
 D=k('P',300,((-.20,-4.7,1.9),(.18,0,1.22),48,(.1,0,1.1),2.8)))               # and down again

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(P=(0.96, 0.04),C=(0.92, 0.07),D=(0.98, 0.03)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
