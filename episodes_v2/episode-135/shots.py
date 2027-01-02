def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep135/w{t}.blend',N=n,lock_objs=('truck*','road*','cable*','hang*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('H',300,((.0,-4.7,1.50),(.0,0,1.06),46,(0,0,.95),2.75)),                # hook: two people hold up a road
 A=k('A',170,((-.25,-4.3,1.46),(-.14,0,1.04),46,(0,0,.9),2.55)),             # the bare road gives up
 H=k('H',300,((.10,-4.8,1.48),(.0,0,1.06),46,(0,0,.95),2.8)),                # hung on cables
 C=k('H',300,((.35,-2.3,1.22),(.02,0,.93),45,(0,0,.9),1.3)),                 # close: truck on the hung road
 W=k('H',300,((-.15,-4.3,1.50),(-.14,0,1.08),46,(-.2,0,1.),2.6)))            # he waves

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.78, 0.0),A=(0.8, 0.04),H=(0.8, 0.0),W=(0.72, 0.04)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
