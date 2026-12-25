def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=dict(tweak=soft,blend='v4/ep048/wT.blend',N=330,lock_objs=('board','can*','met*','rod*','weight*','pivot*'),lock=(1,330))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.5,-11.4,3.6),(0,0,1.85),30,(0,-.4,2.),2.8)),
 W=dict(k,cam=lambda f,u:((.6,-7.2,3.6),(0,0,2.45),30,(0,-.4,2.5),2.4)),
 X=dict(k,cam=lambda f,u:((-2.4,-4.9,1.7),(-1.15,-.3,1.25),33,(-1.3,-.9,1.1),2.2)),
 C=dict(k,cam=lambda f,u:((-.9,-9.2,3.0),(0,0,2.15),30,(0,-.4,2.2),2.6)))
