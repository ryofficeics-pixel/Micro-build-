import os,math,numpy as np
def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; bpy.context.scene.view_settings.exposure=-.25
H=dict(tweak=soft,blend='v4/ep014/wH.blend',N=130,lock_objs=('spiral','hub','flame')); O=dict(tweak=soft,blend='v4/ep014/wO.blend',N=130,lock_objs=('spiral','hub','flame','smoke')); U=dict(tweak=soft,blend='v4/ep014/wU.blend',N=108)
SHOTS=dict(
 A=dict(H,lock=(1,130),pad=(40,30,40,40),cam=lambda f,u:((-1.0,-10.6,2.5),(.1,0,3.7),29,(0,-1.4,3.6),2.2)),
 X=dict(H,lock=(1,130),pad=(20,20,20,20),cam=lambda f,u:((-.6,-4.0,.75),(.05,0,1.75),27,(0,0,.8),1.3)),
 W=dict(H,lock=(1,130),pad=(20,20,20,20),cam=lambda f,u:((-.6,-7.0,2.7),(0,0,4.1),33,(0,-1.8,4.0),1.4)),
 C=dict(O,lock=(1,130),pad=(40,30,40,40),cam=lambda f,u:((-2.4,-10.6,1.6),(-.1,0,3.1),28,(-1.0,-1.,2.4),2.4)),
 B=dict(U,lock=(1,108),lock_objs=('flame','spiral'),pad=(30,30,40,30),cam=lambda f,u:((-2.15,-2.75,1.1),(-1.42,-.6,1.42),42,(-1.5,-.8,1.42),.7)))
