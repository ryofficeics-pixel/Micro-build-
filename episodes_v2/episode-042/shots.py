def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep042/w{s}.blend',N=n,lock_objs=('paper','fr?','rod'),lock=(1,n),cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('H',160,((-1.75,-5.6,1.6),(-1.05,.45,.90),40,(-.90,.63,.85),2.4),zoom=(1.0,1.05,.4,.45)),      # hook: inside the box
 A=k('H',160,((-.9,-9.2,2.3),(-.18,0,.95),38,(-.2,0,.9),3.0),zoom=(1.,1.05,.75,.45)),                                 # the whole thing
 L=k('H',160,((-.55,-4.4,1.75),(-2.05,.75,1.36),48,(-2.15,.85,1.45),2.2)),                      # Luna's face
 T=k('T',190,((-2.9,-8.8,2.35),(-.2,0,.95),37,(-.2,0,.9),3.0),zoom=(1.,1.05,.9,.45)),                                 # she pulls the paper back
 C=k('T',190,((-2.25,-4.2,1.7),(-.98,.58,.87),37,(-1.,.8,.8),2.2)))                              # the picture grows and dances
