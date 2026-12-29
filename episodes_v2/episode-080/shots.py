import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.40,.22,.60); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=eve,blend='v4/ep080/wT.blend',N=376,lock=(1,376),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.34,-11.13,3.35),(0.00,-0.30,1.35),31,(0,-1.4,1.3),2.8)),
 W=dict(k,cam=lambda f,u:((1.33,-11.02,3.76),(0.05,-0.30,1.35),32,(0,-1.2,1.3),2.6)),
 X=dict(k,cam=lambda f,u:((-1.1,-6.2,2.1),(0,-1.3,1.25),35,(0,-1.45,1.4),2.4)),
 C=dict(k,zoom=(1,1.07,0.05,0.45),cam=lambda f,u:((-1.9,-6.6,3.2),(-.95,-.1,1.15),34,(-.9,0,1.2),2.6)))
