def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=soft,blend='v4/ep077/wT.blend',N=310,lock_objs=('filings','card','magS','magN','hoist'),lock=(1,310))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-9.6,7.0),(0,-.05,1.2),31,(0,-.3,1.4),2.8)),
 W=dict(k,zoom=(1,1.05,0.55,0.45),cam=lambda f,u:((.8,-10.2,3.6),(0,-.05,1.25),31,(0,-.8,1.2),2.8)),
 X=dict(k,cam=lambda f,u:((0,-2.6,9.7),(0,-.05,1.42),40,(0,-.1,1.42),2.8)),
 C=dict(k,cam=lambda f,u:((-1.6,-3.3,3.1),(-.75,-.1,1.42),36,(-.8,-.2,1.42),2.4)))
