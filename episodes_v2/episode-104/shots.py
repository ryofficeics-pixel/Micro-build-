def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep104/w{s}.blend',N=n,lock_objs=('red*','blue*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('H',190,((.45,-5.9,1.55),(.20,0,.98),45,(0,-.2,1.0),3.6)),              # hook: one thrown, one dropped
 G=k('G',150,((-.05,-4.7,1.60),(-.14,0,1.0),45,(-.2,-.2,1.0),3.0)),          # gently
 F=k('G',150,((-.35,-2.9,1.50),(-.60,0,1.33),46,(-.6,0,1.3),2.0)),           # Bob is not convinced
 H=k('H',190,((.10,-5.9,1.50),(.20,0,.98),45,(0,-.2,1.0),3.6)),              # twice as hard
 D=k('H',190,((.55,-5.2,.62),(.16,0,.84),44,(0,-.2,.8),3.2)))                # low, at the floor
