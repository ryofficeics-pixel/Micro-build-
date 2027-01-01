def soft(bpy): bpy.data.objects['bounce'].visible_glossy=False
def no(*who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
def S(sc,N,cam,mv=(),**k): return dict(dict(tweak=soft,blend=f'v4/ep032/w{sc}.blend',N=N,lock=(1,N),lock_objs=('bar*','cord*','beam','post*','foot*','brace*','eye*')+tuple(mv),cam=lambda f,u:cam),**k)
SHOTS=dict(
 X=S('Q',130,((-3.9,-8.9,2.3),(0,0,2.55),37,(0,0,1.6),3.4)),          # hook: two swings
 B=S('B',130,((.15,-6.5,1.5),(-.15,-1.2,1.18),46,(.5,-1.5,1.3),2.6)),   # Bob is sure of himself
 R=S('R',215,((-3.6,-7.8,2.0),(0,0,2.05),38,(0,0,1.5),3.2)),          # started together, they stay together
 F=S('R',215,((-.55,-5.6,2.0),(.95,0,1.95),46,(.95,-.6,2.0),2.4),tweak=no('Luna')),   # he cannot believe it
 T=S('T',230,((-4.3,-9.6,3.0),(0,0,3.0),35,(0,0,3.0),3.6)),           # Luna on the short rope
 L=S('T',230,((-1.1,-5.9,3.5),(-.95,0,4.35),44,(-.95,0,4.4),2.6),tweak=no('Bob')))
