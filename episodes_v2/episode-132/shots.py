def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep132/w{t}.blend',N=n,lock_objs=('rope*',),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('W',250,((.05,-4.3,1.46),(-.02,0,1.08),46,(0,0,1.),2.7)),                # hook: strength against two fingers
 P=k('P',150,((-.05,-4.7,1.48),(-.08,0,1.06),46,(0,0,1.),2.95)),              # plain rope: one heave
 W=k('W',250,((-.05,-4.1,1.46),(-.04,0,1.10),46,(0,0,1.),2.6)),               # round the post
 C=k('W',250,((-.35,-1.7,1.24),(-.24,0,1.02),45,(-.2,0,1.),1.05)),            # close: the turns and her fingers
 D=k('W',250,((.25,-3.4,1.52),(.10,.05,1.22),46,(.1,0,1.2),2.3)))             # he gives up

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(1.0, -0.02),P=(0.98, -0.01),W=(0.98, -0.02),C=(0.72, -0.17),D=(0.84, -0.09)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
