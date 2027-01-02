def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep079/w{s}.blend',N=n,lock_objs=('ball*','nailbody','coil','blade','swhandle','lead*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('S',300,((-.35,-4.6,1.75),(.08,0,1.12),48,(0,0,1.0),2.8)),               # hook: up they come
 N=k('N',150,((.45,-4.1,1.75),(-.08,0,1.14),47,(-.2,0,1.1),2.8)),             # no current: nothing
 C=k('S',300,((1.05,-2.9,1.55),(.56,0,1.06),42,(.6,0,1.0),2.4)),              # Luna closes the switch
 S=k('S',300,((.50,-3.5,1.45),(-.12,0,1.10),44,(-.1,0,1.0),2.4)),             # the nail lifts them
 D=k('S',300,((.35,-4.2,1.7),(.10,0,1.10),47,(0,0,1.0),2.8)))                 # switch off

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.9, 0.08),C=(1.0, 0.15),D=(0.88, 0.09)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
