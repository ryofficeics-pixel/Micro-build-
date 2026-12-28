def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep092/wT.blend',N=398,lock=(1,398))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.26,-12.76,4.06),(0.00,0.00,2.45),31,(0,-.7,2.6),2.8)),
 W=dict(k,cam=lambda f,u:((1.52,-12.15,4.02),(0.05,0.00,2.55),32,(0,-.7,2.7),2.6)),
 X=dict(k,cam=lambda f,u:((-0.25,-10.35,3.80),(0.00,0.00,3.25),35,(0,-.7,3.4),2.4)),
 C=dict(k,zoom=(1.,1.039,0.781,.45),cam=lambda f,u:((1.84,-10.19,2.97),(0.45,-0.20,2.25),32,(.4,-.7,2.6),2.4)))
