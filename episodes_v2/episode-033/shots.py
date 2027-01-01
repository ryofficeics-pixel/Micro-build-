def soft(bpy): bpy.data.objects['bounce'].visible_glossy=False
def no(*who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
def S(sc,N,cam,mv=(),**k): return dict(dict(tweak=soft,blend=f'v4/ep033/w{sc}.blend',N=N,lock=(1,N),lock_objs=('ball*','eye*','line*','rail*','foot*')+tuple(mv),cam=lambda f,u:cam),**k)
SHOTS=dict(
 X=S('H',190,((-6.6,-4.3,2.35),(.15,.0,1.30),44,(-.8,0,1.3),3.2)),         # hook: over Bob's shoulder along the row to Luna
 L=S('H',190,((.9,-4.9,1.75),(2.75,0,1.28),48,(2.9,0,1.4),2.4)),          # she did not see that coming
 N=S('H',190,((.15,-5.2,1.55),(.1,0,1.35),44,(0,-.2,1.2),2.8),tweak=no('Bob','Luna')),   # three balls that do not move
 F=S('H',190,((-.9,-4.5,1.75),(-2.5,0,1.35),48,(-2.6,0,1.5),2.4)),        # Bob
 T=S('T',200,((-3.5,-7.6,2.1),(.1,.1,1.42),40,(-.6,.2,1.4),3.2)),          # Luna takes two
 C=S('T',200,((1.1,-5.6,1.7),(1.12,0,1.25),43,(.9,0,1.3),2.8)))             # two in, two out, and Bob
