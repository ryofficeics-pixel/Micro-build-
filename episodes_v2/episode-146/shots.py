def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep146/w{t}.blend',N=n,lock_objs=('glider','band','stick'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('B',300,((.05,-4.7,1.46),(.06,0,1.06),46,(.06,-.15,1.),2.5)),             # hook: the cups climb and float over
 A=k('A',190,((.0,-4.3,1.30),(.0,0,.92),46,(0,-.15,.9),2.30)),                 # Bob throws: it drops
 W=k('B',300,((-.62,-2.5,1.52),(-.66,0,1.26),46,(-.66,-.15,1.25),1.05)),       # Luna winds the band, pulls, lets go
 D=k('B',300,((.92,-2.9,1.56),(.90,0,1.30),46,(.9,-.1,1.3),1.20)))             # it floats down into Bob's hands

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(0.76, 0.01),A=(0.74, -0.01)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
