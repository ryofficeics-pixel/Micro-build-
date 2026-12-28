def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep104/wT.blend',N=310,lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.30,-12.94,4.05),(0.00,0.00,2.45),30,(0,-.8,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((-2.02,-9.89,4.94),(-1.20,0.00,3.55),35,(-1.6,-.2,3.9),2.4)),
 X=dict(k,zoom=(1.,1.07,0.457,.45),cam=lambda f,u:((1.35,-13.17,3.41),(0.00,0.00,2.40),32,(0,-.7,2.3),2.6)),
 C=dict(k,cam=lambda f,u:((-1.64,-13.69,2.22),(0.00,-0.10,2.45),33,(0,-.6,2.4),2.4)))
