def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(*who):
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep046/w{s}.blend',N=n,lock_objs=('spoon','string*','knot','match*'),lock=(1,n),grow=14,cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('H',170,((.35,-10.2,2.5),(.60,0,1.92),48,(.4,-.3,1.9),3.2)),                          # hook: bells?
 B=k('H',170,((.50,-4.9,1.35),(1.17,-.4,1.13),52,(1.35,-.5,1.3),2.2),tweak=no('Luna')),     # Bob hears a tiny clink
 G=k('G',200,((.35,-10.2,2.5),(.60,0,1.92),48,(.4,-.3,1.9),3.2)),                          # swapped
 M=k('G',200,((.35,-3.3,3.45),(0,-.2,3.28),52,(0,-.3,3.4),1.8),tweak=no('Luna')),          # Bob's face: bells!
 L=k('H',170,((-.35,-3.6,3.3),(0,-.2,3.15),52,(0,-.3,3.3),1.8),tweak=no('Bob')))           # Luna listens
