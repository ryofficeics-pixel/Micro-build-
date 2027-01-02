def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep083/w{s}.blend',N=n,lock_objs=('comb','tooth*','woolpad') if s=='R' else ('jet','pond','mugwater','comb','tooth*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('W',265,((.30,-4.3,1.8),(-.08,0,1.24),47,(0,0,1.2),2.6)),                # hook: the stream bends
 N=k('N',150,((-.45,-4.2,1.85),(-.06,0,1.22),47,(-.1,0,1.2),2.6)),            # plain comb: nothing
 R=k('R',130,((.20,-3.4,1.85),(-.06,0,1.28),45,(0,0,1.2),2.2)),               # rubs it on wool
 W=k('W',265,((-.10,-2.6,1.55),(-.05,0,1.08),43,(0,0,1.1),2.0)),              # close: out of the mug
 B=k('W',265,((-.75,-3.5,1.7),(.16,0,1.30),43,(.3,0,1.3),2.0)))               # again, both laugh

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.94, -0.06),N=(0.9, -0.07),R=(0.9, -0.02),W=(1.0, 0.1),B=(0.76, -0.13)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
