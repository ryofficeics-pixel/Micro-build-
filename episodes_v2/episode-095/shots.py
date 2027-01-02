def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep095/w{s}.blend',N=n,lock_objs=('jar*','hoop*','mk*','fill*','crack*'),lock=(1,n),grow=28,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('E',230,((.55,-5.0,2.15),(.0,-.25,1.00),48,(0,0,1.0),3.0)),             # hook: the race
 E=k('E',230,((-.60,-4.6,2.20),(.0,-.15,1.06),47,(0,0,1.0),3.0)),            # empty against water
 C=k('E',230,((1.35,-3.5,1.55),(.02,-.45,.86),46,(0,-.3,.8),2.6)),           # the finish, from the side
 I=k('I',230,((.50,-4.6,2.20),(.0,-.15,1.06),47,(0,0,1.0),3.0)),             # ice against water
 D=k('I',230,((-.30,-3.9,1.75),(.0,.1,1.26),46,(0,.2,1.2),2.6)))             # faces

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(C=(0.86, 0.08)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
