import os,math,runpy
C_=runpy.run_path('episodes_v2/episode-013/chain.py'); X=C_['X']; H=C_['H']; XL=X[5]
def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
G=dict(tweak=soft,blend='v4/ep013/wG.blend',N=108); D=dict(tweak=soft,blend='v4/ep013/wD.blend',N=190,lock_objs=('domino*','pip*','bar*')); E=dict(tweak=soft,blend='v4/ep013/wE.blend',N=108)
SHOTS=dict(
 A=dict(G,lock=(1,108),pad=(50,40,60,50),cam=lambda f,u:((XL-5.6,-8.6,.75),(XL-1.3,0,3.75),23,(XL-2.4,-.8,1.2),2.2)),
 B=dict(G,lock=(1,108),pad=(30,30,40,30),zoom=(1,1.02,1,0.45),cam=lambda f,u:((XL-1.9,-3.5,1.2),(XL-3.05,-.8,1.42),38,(XL-2.75,-1.05,1.4),.9)),
 X=dict(D,lock=(1,190),pad=(40,40,60,40),zoom=(1,1.07,1,0.45),cam=lambda f,u:((-3.6,-9.6,2.1),(1.7,0,2.25),23,(-.6,-.2,1.2),2.4)),
 C=dict(D,lock=(1,190),pad=(40,40,60,40),cam=lambda f,u:((-1.6,-4.6,1.35),(.15,0,1.05),30,(-.5,-.2,1.),1.2)),
 W=dict(D,lock=(1,190),pad=(40,40,60,40),cam=lambda f,u:((1.6,-8.6,1.2),(4.6,0,2.3),26,(4.,-.6,2.),2.2)),
 Z=dict(D,lock=(1,190),pad=(40,40,60,40),cam=lambda f,u:((XL+12.5,-8.4,1.3),(XL+1.5,0,2.9),30,(XL+1.,-1.,3.),2.4)),
 Y=dict(E,lock=(1,108),pad=(50,40,60,50),cam=lambda f,u:((-1.6,-7.6,1.9),(.9,-.6,1.35),29,(.6,-1.5,1.3),1.5)))
