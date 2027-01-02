def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep069/w{s}.blend',N=n,lock_objs=dict(F=('blade','fanstick','rib*','tail'),P=('cup_','stream','drip*'),G=('blade','fanstick','rib*','tail','column'))[s],lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('F',150,((.5,-6.3,2.15),(-.20,0,1.42),49,(-.5,0,1.5),2.8)),                # hook: Bob fans like mad
 F=k('F',150,((-.5,-4.4,2.05),(-.72,0,1.50),48,(-.8,0,1.6),2.8)),               # closer: nothing happens, he gives up
 P=k('P',135,((-.25,-4.1,2.0),(.45,0,1.38),47,(.4,0,1.3),2.5)),                 # Luna pours
 G=k('G',235,((.75,-4.6,2.05),(-.42,0,1.56),48,(-.3,0,1.6),2.8)),               # fanned again: the column falls
 B=k('G',235,((.35,-3.6,2.0),(-.78,0,1.68),42,(-1.2,0,1.8),2.0)))               # Bob's face beside the scale

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.84, 0.0),F=(0.98, -0.03),G=(0.9, -0.07)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
