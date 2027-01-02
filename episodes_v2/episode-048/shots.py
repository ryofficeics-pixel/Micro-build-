def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
def no(*who):
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep048/w{s}.blend',N=n,lock_objs=('board','can*','met*','rod*','weight*','pivot*'),lock=(1,n),cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('U',160,((-.9,-8.8,1.75),(-.10,0,1.0),39,(-.6,-.3,1.3),2.7),zoom=(1.,1.04,.5,.45)),                       # hook: Bob conducts, nobody follows
 L=k('T',330,((1.9,-5.2,1.35),(1.05,0,.98),52,(1.3,-.1,1.),2.4),tweak=no('Bob')),         # Luna nudges the board on its cans
 C=k('T',330,((0,-4.7,1.75),(0,0,1.25),50,(0,-.2,1.3),2.0),tweak=no('Bob','Luna')),       # closer and closer together
 B=k('T',330,((-.5,-4.9,1.55),(-1.45,-.2,1.18),54,(-1.9,-.35,1.5),2.3),tweak=no('Luna')), # Bob hears it
 W=k('T',330,((.3,-9.0,1.9),(-.10,0,1.05),39,(0,-.3,1.3),2.7),zoom=(1.,1.04,.5,.45)))                           # the band
