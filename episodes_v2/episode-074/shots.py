def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep074/w{s}.blend',N=n,lock_objs=dict(T=('lid',),W=('pail','stream','film','run*','pool'),O=('lid','lidin'))[s],lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('W',150,((-.45,-5.0,2.0),(.05,0,1.28),48,(.1,0,1.2),2.8)),                # hook: hot water over the jar
 T=k('T',150,((.45,-4.5,1.9),(-.12,0,1.20),47,(-.3,0,1.3),2.8)),               # Bob strains
 W=k('W',150,((.35,-2.9,1.55),(.06,0,1.04),42,(0,-.2,1.0),2.3)),               # close: water over the lid
 O=k('O',225,((.5,-4.2,1.9),(-.15,0,1.24),47,(-.2,0,1.25),2.8)),               # it turns, it comes off
 B=k('O',225,((.5,-3.3,1.8),(-.28,0,1.44),42,(-.4,0,1.6),2.0)))                # Bob and his lid

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.94, -0.05),T=(0.88, 0.09),W=(0.88, 0.09),O=(0.82, 0.11)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
