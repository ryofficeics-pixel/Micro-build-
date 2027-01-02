def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda n,cam,**q:dict(dict(tweak=soft,blend='v4/ep112/wS.blend',N=n,lock_objs=('bottle*','wat*','run*','glug*','tray*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k(285,((-.10,-3.7,1.70),(0,0,1.18),46,(0,0,1.2),2.5)),                    # hook: the race
 A=k(285,((.25,-4.1,1.65),(0,0,1.14),46,(0,0,1.2),2.8)),                     # two full bottles
 B=k(285,((-.15,-2.3,1.36),(-.24,0,1.10),45,(-.2,0,1.1),1.6)),               # his: glug
 W=k(285,((.60,-2.1,1.34),(.32,0,1.06),45,(.3,0,1.1),1.4)),                  # hers: whirlpool
 D=k(285,((.12,-3.2,1.62),(0,.05,1.24),46,(0,.1,1.3),2.2)))                  # she wins

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(B=(0.78, 0.14),W=(0.76, -0.15)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
