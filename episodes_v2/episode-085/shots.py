import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.20,.08,.32); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
k=dict(tweak=eve,blend='v4/ep085/wT.blend',N=300,lock=(1,300),full=True)      # full: the sparks light the whole room
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-12.4,3.7),(.05,0,2.25),30,(0,-.4,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((1.5,-11.4,3.4),(.05,0,2.20),31,(0,-.4,2.3),2.6)),
 X=dict(k,cam=lambda f,u:((-.25,-5.2,3.0),(.0,0,2.42),34,(0,0,2.45),2.4)),
 C=dict(k,cam=lambda f,u:((.7,-7.0,1.9),(.15,-.3,1.95),35,(0,-.3,2.2),2.4)))
