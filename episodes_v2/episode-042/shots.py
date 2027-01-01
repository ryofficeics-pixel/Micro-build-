def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep042/w{s}.blend',N=n,lock_objs=('paper','fr?','rod'),lock=(1,n),cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('H',160,((-1.35,-4.3,1.5),(-.72,.5,.84),40,(-.84,.63,.8),2.2),zoom=(1.0,1.06,1,.45)),      # hook: inside the box
 A=k('H',160,((-.9,-9.2,2.3),(-.18,0,.95),38,(-.2,0,.9),3.0)),                                 # the whole thing
 L=k('H',160,((-.55,-4.4,1.75),(-2.05,.75,1.36),48,(-2.15,.85,1.45),2.2)),                      # Luna's face
 T=k('T',190,((-.9,-9.2,2.3),(-.18,0,.95),38,(-.2,0,.9),3.0)),                                 # she pulls the paper back
 C=k('T',190,((-1.35,-4.4,1.6),(-.85,.6,.84),38,(-1.,.8,.8),2.2)))                              # the picture grows and dances
