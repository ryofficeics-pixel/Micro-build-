def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep080/w{s}.blend',N=n,lock_objs=('led*','lhead','pin*','ptip','pbody','pcap','plus','minus'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('R',225,((.15,-4.9,1.95),(.38,0,1.15),48,(.3,0,1.1),2.8)),               # hook: four lemons, the lamp shines
 O=k('O',200,((-.10,-4.0,1.9),(.24,0,1.17),46,(.2,0,1.1),2.6)),               # one lemon: nothing
 G=k('O',200,((.20,-3.0,1.65),(.62,0,1.24),43,(.7,0,1.2),2.2)),               # a tiny glow
 R=k('R',225,((-.25,-3.8,2.05),(.34,0,1.14),46,(.3,0,1.1),2.6)),              # three, four
 B=k('R',225,((.45,-3.0,1.6),(.78,0,1.36),42,(.9,0,1.3),2.0)))                # Luna and the lamp

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(X=(1.0, 0.01),O=(0.88, 0.08),G=(0.78, -0.06),R=(0.92, 0.07),B=(0.84, -0.11)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(G=(1.0, -0.01)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
