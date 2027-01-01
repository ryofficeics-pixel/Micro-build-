def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep093/w{s}.blend',N=n,lock_objs=('doll*','belt*','eye*','pole','pb*','hand*'),lock=(1,n),grow=26,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('B',270,((.30,-4.4,1.70),(.02,0,1.16),48,(0,.2,1.1),2.8)),              # hook: two dolls, let go
 A=k('A',150,((-.55,-4.1,1.70),(-.12,0,1.14),47,(-.2,.2,1.1),2.8)),          # Bob's falls
 B=k('B',270,((-.30,-3.7,1.60),(-.04,0,1.16),46,(0,.2,1.1),2.6)),            # together
 C=k('B',270,((.50,-3.0,1.62),(.22,0,1.22),45,(.2,.2,1.2),2.2)),             # hers: time to fix it
 D=k('B',270,((.05,-4.2,1.70),(-.02,0,1.16),47,(0,.2,1.1),2.8)))             # both look
