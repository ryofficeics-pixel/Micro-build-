def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep076/w{s}.blend',N=n,lock_objs=('hm*','cbody','ccab','cw*','cd*','cm*','cf*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('R',185,((-.35,-4.9,1.9),(.06,0,1.16),48,(-.1,0,1.1),2.8)),              # hook: it runs away
 R=k('R',185,((.55,-4.3,1.75),(-.16,0,1.22),47,(-.3,0,1.2),2.8)),             # he follows, out of reach
 G=k('G',170,((.25,-5.0,2.0),(0,0,1.18),48,(0,0,1.1),2.8)),                   # magnet ping-pong
 F=k('F',250,((.35,-3.3,1.6),(-.20,0,1.18),43,(-.3,-.1,1.1),2.4)),            # he turns it over, clack
 B=k('F',250,((.55,-3.4,1.7),(-.48,0,1.38),43,(-.6,0,1.5),2.0)))              # caught

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.8, 0.0),R=(1.0, -0.03),G=(0.9, -0.01),F=(0.92, -0.07)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
