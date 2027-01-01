def soft(bpy): bpy.data.objects['bounce'].visible_glossy=False
def no(*who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
def S(sc,N,cam,mv=(),**k): return dict(dict(tweak=soft,blend=f'v4/ep031/w{sc}.blend',N=N,lock=(1,N),lock_objs=('marble','board','rail*','leg*','bar*')+tuple(mv),cam=lambda f,u:cam),**k)
SHOTS=dict(
 X=S('H',150,((.25,-6.6,1.75),(.25,.1,1.22),42,(0,.1,1.3),3.2)),          # hook: he lets go of the marble, it rolls away
 U=S('U',130,((1.35,-5.6,1.62),(1.02,-1.1,1.15),50,(.85,-1.15,1.3),2.2),tweak=no('Luna')),   # Bob has had enough
 L=S('U',130,((-1.1,-5.9,1.45),(-1.55,-.9,1.2),52,(-1.75,-.95,1.4),2.4),tweak=no('Bob')),   # Luna: flip it over!
 V=S('V',215,((0,-8.8,1.95),(0,.1,1.08),48,(0,0,1.2),3.4)),               # to and fro between them
 C=S('V',215,((.1,-5.2,1.45),(0,0,.95),52,(0,-.2,1.0),2.6),tweak=no('Bob','Luna')),   # close: always back through the middle
 P=S('P',150,((0,-8.0,1.75),(0,.1,1.08),44,(0,.3,1.2),3.4)))              # it settles by itself
