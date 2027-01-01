def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=lambda t,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep121/w{t}.blend',N=n,lock_objs=('half*','string*','pet*','loop*'),lock=(1,n),grow=24,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
SHOTS=dict(
 X=k('L',215,((.05,-3.6,1.42),(.08,0,1.02),46,(.2,0,1.),2.4)),                # hook: down and up again
 A=k('B',250,((-.05,-3.7,1.44),(-.02,0,1.04),46,(-.2,0,1.),2.4)),             # Bob lets go
 W=k('B',250,((-.42,-1.75,.82),(-.33,0,.74),44,(-.34,0,.7),1.1)),             # close: the end of the string
 B=k('B',250,((-.30,-2.5,1.40),(-.10,0,1.18),46,(-.2,0,1.2),1.8)),            # not quite as high
 L=k('L',215,((.20,-3.5,1.42),(.10,0,1.04),46,(.2,0,1.),2.3)),                # a small tug
 D=k('L',215,((.20,-2.5,1.40),(.10,0,1.20),46,(.2,0,1.2),1.8)))               # back in her hand
