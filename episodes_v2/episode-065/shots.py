def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep065/w{s}.blend',N=n,lock_objs=dict(A=('string','rod','grip','ring','icecube'),S=('salt',),E=('string','rod','grip','ring','icecube','icebubbles','b*'))[s],lock=(1,n),grow=20,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('E',250,((.9,-6.6,2.45),(-.45,0,1.60),50,(-.8,0,1.7),2.8)),                # hook: the cube comes up
 A=k('A',150,((.5,-5.6,2.15),(-.80,0,1.62),49,(-1.5,0,1.8),2.8)),               # Bob's string comes up alone
 S=k('S',140,((-.6,-5.2,2.45),(.72,0,1.55),49,(1.3,0,1.8),2.8)),                # Luna tosses salt
 C=k('E',250,((-.9,-3.3,2.35),(-.22,0,1.50),40,(-.25,0,1.5),2.0)),              # close: ice and string
 B=k('E',250,((-.35,-3.9,2.25),(-1.62,0,1.85),42,(-1.9,0,2.0),2.0)))            # Bob's face

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.9, -0.08),A=(0.96, -0.05)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(A=(1.0, -0.01)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
