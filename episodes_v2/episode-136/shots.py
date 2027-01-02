def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda n,cam,**q:dict(dict(tweak=soft,blend='v4/ep136/wS.blend',N=n,lock_objs=('top*','cord*','midstring*','weight*','blade*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k(300,((.10,-2.7,1.34),(.02,0,1.06),45,(0,0,1.),1.7)),                    # hook: he pushes, it floats
 A=k(300,((-.10,-3.5,1.46),(.0,0,1.12),46,(0,0,1.),2.3)),                    # the weight goes on
 R=k(300,((.28,-1.75,1.04),(.02,0,.88),45,(0,0,.88),.95)),                   # close: the red string, scissors
 D=k(300,((.10,-3.1,1.48),(.04,.05,1.18),46,(0,.1,1.1),2.0)))                # it comes down

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(R=(0.78, 0.08)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
