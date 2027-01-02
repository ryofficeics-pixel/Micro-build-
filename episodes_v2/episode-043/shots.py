import sys; sys.path.insert(0,'pipeline/v4'); from props import dusk
def night(bpy): dusk(bpy,.13,0.,.32)
def no(*who):
    def g(bpy): night(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
def k(s,n,cam,lock=True,**q): d=dict(dict(tweak=night,blend=f'v4/ep043/w{s}.blend',N=n,cam=lambda f,u:cam),**q); return {**d,'lock':(1,n),'lock_objs':('whitecard',)} if lock else d
SHOTS=dict(
 X=k('H',150,((.9,-8.6,1.9),(.35,.3,1.62),38,(.3,.3,1.5),2.8)),                    # hook: a giant behind Bob
 B=k('H',150,((.9,-4.3,1.75),(.22,.1,1.48),50,(.05,0,1.5),2.0)),                   # his scared face
 T=k('T',215,((1.1,-10.2,2.1),(-.15,-.2,1.52),36,(0,0,1.5),3.0),lock=False),      # Luna steps back, and comes again
 C=k('T',215,((1.3,-7.0,1.9),(.75,.9,1.72),40,(.6,.9,1.5),2.8),lock=False),       # Bob and the growing giant
 G=k('G',150,((.9,-8.6,1.9),(.35,.3,1.62),38,(.3,.3,1.5),2.8)))                    # Bob plays giant
