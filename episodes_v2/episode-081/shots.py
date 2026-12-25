def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep081/wT.blend',N=290,lock_objs=('wire*','tw*jaw*'),lock=(1,290),grow=34)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.32,-10.22,3.41),(0.00,0.00,1.45),31,(0,-.7,1.2),2.8)),
 W=dict(k,cam=lambda f,u:((1.08,-9.59,3.14),(0.05,0.00,1.40),32,(0,-.7,1.2),2.6)),
 X=dict(k,cam=lambda f,u:((-1.9,-6.0,2.9),(-1.25,0,1.30),35,(-1.3,-.4,1.2),2.4)),
 C=dict(k,cam=lambda f,u:((.6,-6.0,2.7),(1.28,0,1.20),35,(1.3,-.4,1.2),2.4)))
