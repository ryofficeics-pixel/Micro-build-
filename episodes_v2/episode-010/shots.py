import os,math,numpy as np
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def nostrip(bpy): soft(bpy); bpy.data.objects['strip'].hide_render=True
H=dict(tweak=nostrip,blend='v4/ep010/wH.blend',N=130); P=dict(tweak=soft,blend='v4/ep010/wP.blend',N=108); U=dict(tweak=soft,blend='v4/ep010/wU.blend',N=108)
SHOTS=dict(
 A=dict(H,lock=(1,130),pad=(40,30,60,60),cam=lambda f,u:((-2.4,-9.4,1.9),(.0,0,2.75),31,(0,0,2.8),1.5)),
 W=dict(H,tweak=soft,lock=(1,130),lock_objs=('strip',),pad=(30,30,30,30),cam=lambda f,u:((-1.3,-3.9,3.4),(.0,0,3.62),38,(0,-.1,3.5),.9)),
 Y=dict(H,lock=(1,130),pad=(30,30,30,30),cam=lambda f,u:((1.7,-4.6,2.5),(.0,0,3.2),36,(0,-.1,3.2),.9)),
 C=dict(P,lock=(1,108),lock_objs=('clip','thr0','thr1','magnet'),pad=(40,40,60,60),cam=lambda f,u:((-.5,-7.6,1.15),(.05,0,1.95),30,(0,.1,1.4),1.6)),
 B=dict(U,lock=(1,108),pad=(30,30,40,30),cam=lambda f,u:((-.75,-1.75,1.12),(.02,0,1.40),44,(0,-.12,1.42),.6)))
