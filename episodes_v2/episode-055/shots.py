def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=dict(tweak=soft,blend='v4/ep055/wT.blend',N=190,lock_objs=('balloonA*','beads','c?jaw*'),lock=(1,190))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.4,-19.5,4.6),(-.25,0,3.75),29,(0,-.3,3.6),2.8)),
 W=dict(k,cam=lambda f,u:((-6.0,-11.4,4.6),(-1.0,0,3.75),30,(-1.8,.2,3.6),2.8)),
 X=dict(k,cam=lambda f,u:((3.4,-10.4,1.8),(.9,0,2.75),31,(1.,-.4,2.6),2.6)),
 C=dict(k,cam=lambda f,u:((-4.4,-7.4,4.7),(-2.65,.3,3.3),33,(-3.1,.4,3.3),2.6)))
