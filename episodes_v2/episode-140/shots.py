def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep140/w{t}.blend',N=n,lock_objs=('ball*','beam*','weight*','sling*','bucket*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('B',250,((.05,-4.9,1.55),(.12,0,1.26),46,(0,0,1.2),2.55)),              # hook: the big throw
 A=k('A',200,((.05,-4.9,1.50),(.12,0,1.20),46,(0,0,1.1),2.55)),              # two blocks: plop
 W=k('B',250,((-.70,-2.5,1.12),(-.50,0,.98),46,(-.5,0,1.),1.35)),            # close: three blocks, she pulls the pin
 B=k('B',250,((.05,-4.9,1.55),(.12,0,1.26),46,(0,0,1.2),2.55)),              # the throw
 C=k('B',250,((.72,-2.4,1.56),(.93,0,1.28),48,(.9,0,1.2),1.05)))             # Bob catches it

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.92, 0.03),A=(0.94, 0.04),B=(0.94, 0.04)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
