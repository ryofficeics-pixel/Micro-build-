def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
LK=dict(O=('pail','stream','oil'),G=('ball*','oil'),B=('ball*','oil'))
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep059/w{s}.blend',N=n,lock_objs=LK[s],lock=(1,n),grow=20,cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('G',240,((-.7,-6.2,2.25),(.28,0,1.52),50,(.6,-.2,1.6),2.8)),               # hook: Luna's ball stops halfway
 O=k('O',190,((.8,-6.8,2.35),(-.15,0,1.62),51,(-.4,-.2,1.8),2.8)),              # Bob pours the oil
 S=k('G',240,((.9,-6.0,2.25),(-.28,0,1.50),50,(-.6,-.2,1.6),2.8)),              # Bob's steel ball
 D=k('G',240,((.1,-4.0,1.25),(0,0,.92),38,(0,-.6,.9),2.8)),                     # close on the layers
 B=k('B',150,((.70,-4.7,1.55),(-.48,0,1.24),37,(-1.0,-.1,1.45),2.3)))           # Bob's nose at the glass

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.92, -0.07),O=(0.98, 0.03),S=(0.9, 0.08),D=(0.8, 0.0)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
