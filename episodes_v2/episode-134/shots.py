def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep134/w{t}.blend',N=n,lock_objs=('cross*','stick*','deck*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('S',215,((-.55,-5.2,1.56),(.10,0,1.22),46,(.1,0,1.1),3.1)),              # hook: Bob on loose sticks
 A=k('T',235,((.05,-3.3,1.56),(.0,0,1.16),46,(0,0,1.1),2.2)),                 # Luna presses
 B=k('T',235,((.25,-2.5,1.56),(.04,0,1.18),46,(0,0,1.1),1.65)),               # it falls apart
 S=k('S',215,((-.35,-4.9,1.50),(.12,0,1.24),46,(.1,0,1.1),2.95)),             # he bounces
 C=k('S',215,((-.85,-2.3,.72),(.0,0,.48),45,(0,0,.45),1.45)))                 # close: sticks under his boots

import sys; sys.path.insert(0,'pipeline/v4'); from framing import wide      # everybody whole in the picture (framing.py --fix)
for n_,a_ in dict(C=(0.84, 0.0)).items(): SHOTS[n_]['cam']=wide(SHOTS[n_]['cam'],*a_)
