def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
sm=lambda a,b,f:(lambda t:t*t*(3-2*t))(min(1,max(0,(f-a)/(b-a))))
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep063/w{s}.blend',N=n,lock_objs=dict(P=('egg','water'),I=('ice*','water','bhead','bristle','handle'),E=('egg','water','ice*'))[s],lock=(1,n),grow=20,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('E',250,((.35,-6.6,5.6),(.02,0,4.55),50,(0,0,4.9),2.8)),                   # hook: the egg goes, Bob's hands stay
 P=k('P',150,((.75,-4.6,5.95),(-.42,0,5.28),46,(-.8,0,5.5),2.8)),               # Bob presses
 I=k('I',150,((.10,-6.4,6.6),(.72,-.2,4.30),52,(1.2,.3,5.2),2.8)),              # Luna sweeps ice over the edge
 D=k('I',150,((2.6,-6.2,2.4),(.75,-.6,1.50),46,(1.2,-1.3,.9),2.8)),             # the ice lands in the bowl
 B=k('E',250,((.95,-3.9,5.85),(-.42,0,5.25),45,(-.7,0,5.5),2.3)),
 G=k('E',250,((1.5,-5.9,2.5),(.05,0,1.15),42,(.3,0,.85),2.8)))               # closing: the egg lies in the bottle               # Bob's face

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.98, 0.04)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
