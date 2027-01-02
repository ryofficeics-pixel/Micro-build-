def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
C=('fork*','cork','pin'); k=lambda s,n:dict(tweak=soft,blend=f'v4/ep017/w{s}.blend',N=n,lock_objs=C)
SHOTS=dict(
 A=dict(k('H',130),lock=(1,130),pad=(40,40,40,40),cam=lambda f,u:((-.9,-12.4,2.9),(0,-.1,3.7),28,(0,-.4,4),2.2)),
 X=dict(k('H',130),lock=(1,130),pad=(40,40,40,40),cam=lambda f,u:((-.7,-3.6,4.2),(.05,0,4.6),38,(0,-.1,4.6),.8)),
 W=dict(k('N',130),lock=(1,130),pad=(40,40,40,40),cam=lambda f,u:((1.2,-11.6,3.4),(0,-.1,4.1),27.5,(0,-.3,4.6),2.0)),
 C=dict(k('N',130),lock=(1,130),pad=(40,40,40,40),cam=lambda f,u:((-.9,-3.6,6.3),(0,0,6.3),40,(0,-.1,6.6),.9)),
 B=dict(k('N',130),lock=(1,130),pad=(30,30,40,30),cam=lambda f,u:((.55,-4.9,1.1),(1.75,-1.35,1.45),40,(1.8,-1.4,1.4),.8)))
