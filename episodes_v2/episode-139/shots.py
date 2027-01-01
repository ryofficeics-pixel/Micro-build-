def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep139/w{t}.blend',N=n,lock_objs=('whip*','ring*','handle*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('L',270,((-0.35,-5.0,1.75),(-0.02,0,1.62),46,(0.10,0,1.5),2.45)),            # hook: she throws, the loop runs
 B=k('B',185,((-0.30,-4.6,1.40),(-0.10,0,1.14),46,(0.10,0,1.1),2.35)),            # Bob's slow swing flops
 L=k('L',270,((-0.35,-5.0,1.75),(-0.02,0,1.62),46,(0.10,0,1.5),2.45)),            # throw and stop
 C=k('L',270,((0.28,-3.2,2.42),(0.34,0,2.42),48,(0.40,-.15,2.6),1.35)),       # close: the tip breaks the sound barrier
 R=k('L',270,((-0.62,-1.7,1.56),(-0.60,.7,1.47),60,(-0.66,.7,1.5),.95)))           # Bob's face, hands on his ears
