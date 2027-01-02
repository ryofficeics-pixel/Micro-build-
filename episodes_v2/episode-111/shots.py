def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
k=lambda n,cam,**q:dict(dict(tweak=soft,blend='v4/ep111/wS.blend',N=n,lock_objs=('tower*','jug*','jet*','drops*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k(300,((.20,-3.9,1.75),(.46,0,1.18),46,(.4,0,1.2),2.6)),                  # hook: both squirts
 A=k(300,((.75,-4.2,1.65),(.47,0,1.14),46,(.4,0,1.2),2.8)),                  # who takes which
 C=k(300,((.50,-2.4,1.36),(.42,0,1.06),45,(.4,0,1.1),1.6)),                  # close: the two squirts
 D=k(300,((.62,-2.7,1.52),(.42,.05,1.14),45,(.4,.1,1.2),1.8)),               # the top one gives up
 L=k(300,((.95,-3.1,1.55),(.66,.1,1.20),46,(.7,.1,1.2),2.1)))                # her jug

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(C=(0.86, 0.1),D=(0.92, 0.07)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
