import math
def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=lambda s,n:dict(tweak=soft,blend=f'v4/ep039/w{s}.blend',N=n,lock_objs=('stream','coin'),lock=(1,n),grow=40)
def rise(f,u):
    q=min(1,max(0,(f-14)/76)); q=q*q*(3-2*q); a=math.radians(20+57*q); d=5.6+.9*q; return (.15,-.1-d*math.cos(a),.8-.35*q+d*math.sin(a)),(0,-.1+.08*q,.80-.4*q),32+5*q,(0,-.4*(1-q),.5),2.2
SHOTS=dict(
 A=dict(k('T',130),cam=lambda f,u:((-.2,-8.0,3.1),(0,-.1,1.05),30,(.0,-.6,.9),2.4)),
 X=dict(k('T',130),cam=lambda f,u:((.15,-5.0,2.1),(0,-.1,.80),32,(.0,-.5,.5),1.8)),
 C=dict({**k('H',130),'lock':None},cam=rise),
 W=dict(k('H',130),cam=lambda f,u:((.5,-7.4,2.7),(.05,-.1,1.1),31,(.0,-.6,.8),2.2)),
 Z=dict(k('H',130),cam=lambda f,u:((.15,-1.55,6.6),(0,-.02,.4),40,(.0,-.0,.3),2.2)))
