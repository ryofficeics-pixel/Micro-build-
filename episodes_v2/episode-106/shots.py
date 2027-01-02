def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep106/w{s}.blend',N=n,lock_objs=('glass','card','frame','coin'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('J',190,((.20,-3.2,1.70),(-.06,0,1.14),45,(0,0,1.1),2.2)),              # hook: the jerk
 P=k('P',150,((-.30,-3.9,1.75),(-.12,0,1.06),46,(0,0,1.1),2.6)),             # slowly
 J=k('J',190,((-.25,-3.8,1.80),(-.13,0,1.08),46,(0,0,1.1),2.6)),             # quickly
 C=k('J',190,((.06,-1.9,1.34),(.02,0,1.00),44,(0,0,1.0),1.5)),               # into the glass
 D=k('J',190,((.30,-3.2,1.65),(-.20,0,1.20),46,(-.1,0,1.2),2.2)))            # both

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.82, -0.02),J=(1.0, 0.02),D=(0.82, 0.06)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
