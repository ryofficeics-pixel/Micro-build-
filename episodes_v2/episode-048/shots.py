def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=dict(tweak=soft,blend='v4/ep048/wT.blend',N=330,lock_objs=('board','can*','met*','rod*','weight*','pivot*'),lock=(1,330))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.5,-11.4,3.6),(0,0,1.85),30,(0,-.4,2.),2.8)),
 W=dict(k,zoom0=(1.03,1.09,0.5,0.45),zoom1=(1.09,1.13,0.22,0.45),cam=lambda f,u:((.6,-7.2,3.6),(0,0,2.45),30,(0,-.4,2.5),2.4)),
 X=dict(k,cam=lambda f,u:((2.5,-5.3,1.7),(1.15,-.3,1.35),31,(1.35,-.9,1.1),2.2)),
 C=dict(k,zoom=(1,1,0.5,0.45),cam=lambda f,u:((-.9,-9.2,3.0),(0,0,2.15),30,(0,-.4,2.2),2.6)))
