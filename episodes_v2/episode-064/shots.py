def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep064/wT.blend',N=300,lock_objs=('frost','rime','dew'),lock=(1,300),grow=14)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-10.4,3.4),(.05,0,1.75),30,(0,-1.2,1.7),2.6)),
 W=dict(k,zoom=(1.18,1.26,1,0.45),cam=lambda f,u:((1.5,-7.6,2.6),(.05,0,1.55),30,(0,-1.1,1.6),2.4)),
 X=dict(k,cam=lambda f,u:((-.45,-4.6,2.1),(-.05,0,1.75),40,(0,-1.0,1.8),2.2)),
 C=dict(k,cam=lambda f,u:((.75,-3.0,2.45),(.18,-1.0,2.02),46,(.2,-1.02,2.0),2.6)))
