import os,math,numpy as np
L=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b)); sm=lambda u:(lambda t:t*t*(3-2*t))(min(1,max(0,u)))
def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; bpy.context.scene.cycles.transmission_bounces=8; bpy.context.scene.cycles.max_bounces=10
P=dict(tweak=soft,blend='v4/ep011/wP.blend',N=150); V=dict(tweak=soft,blend='v4/ep011/wV.blend',N=104); bb=('bub*',)
SHOTS=dict(
 A=dict(V,lock=(1,104),pad=(60,40,60,60),cam=lambda f,u:((-1.7,-8.7,1.8),(0,0,2.55),30,(0,0,2.6),2.0)),
 B=dict(P,lock=(1,150),pad=(30,30,40,30),cam=lambda f,u:((-1.35,-1.95,1.05),(-.45,0,1.42),40,(-.5,-.05,1.42),.7)),
 X=dict(P,lock=(1,150),lock_objs=bb,pad=(20,20,20,20),cam=lambda f,u:((-1.0,-4.3,2.05),(0,0,2.95),38,(0,-.8,2.6),1.2)),
 C=dict(P,lock=(1,150),pad=(50,40,60,60),cam=lambda f,u:((-.9,-5.9,.75),(0,0,2.0),29,(0,-.2,1.5),1.6)),
 W=dict(P,lock=(1,150),pad=(30,30,40,30),zoom=(1.12,1.12,0.8,0.45),cam=lambda f,u:((1.45,-2.1,1.0),(.45,0,1.50),38,(.5,-.1,1.42),.7)))
