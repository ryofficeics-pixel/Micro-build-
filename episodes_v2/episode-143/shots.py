def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep143/w{t}.blend',N=n,lock_objs=('water*','jet*','spill*','blade*','weight*','cord*','pool*','pulley*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('B',345,((.15,-4.8,1.50),(.06,0,1.06),46,(0,0,1.),2.5)),                # hook: the wheel turns, the weight rises
 A=k('A',175,((.62,-3.1,1.42),(.66,0,1.18),46,(.6,0,1.1),1.45)),             # Bob lifts, shakes, puts it down
 T=k('B',345,((-.42,-2.9,1.55),(-.34,.1,1.24),46,(-.35,.1,1.2),1.35)),       # Luna opens the tap
 C=k('B',345,((-.25,-2.5,1.02),(-.26,0,.90),46,(-.26,-.1,.9),1.10)),         # close: buckets fill, the wheel turns
 D=k('B',345,((.62,-3.2,1.46),(.62,0,1.24),46,(.6,0,1.2),1.50)))             # the weight rises past Bob

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(1.0, 0.03),C=(1.0, -0.01)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
