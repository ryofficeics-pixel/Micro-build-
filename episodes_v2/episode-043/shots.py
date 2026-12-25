import sys; sys.path.insert(0,'pipeline/v4'); from props import dusk
def night(bpy): dusk(bpy,.09,0.,.22)
def k(s,n,lock=True): d=dict(tweak=night,blend=f'v4/ep043/w{s}.blend',N=n); return {**d,'lock':(1,n),'lock_objs':('whitecard',)} if lock else d
SHOTS=dict(
 A=dict(k('E',130),cam=lambda f,u:((1.5,-9.6,2.3),(.62,.3,2.05),30,(.3,.3,1.5),2.8)),
 W=dict(k('H',130),cam=lambda f,u:((1.7,-9.9,2.5),(.45,0,1.9),30,(.3,.3,1.5),2.8)),
 X=dict(k('T',140,False),cam=lambda f,u:((1.6-.2*u,-9.7+.3*u,2.4),(.5+.1*u,.2,1.95),30,(.3,.3,1.5),2.8)),
 C=dict(k('E',130),cam=lambda f,u:((2.3,-5.6,1.7),(1.1,.6,1.45),32,(1.2,.8,1.1),2.4)))
