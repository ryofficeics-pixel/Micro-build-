def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=dict(tweak=soft,blend='v4/ep055/wT.blend',N=190,lock_objs=('balloonA*','beads','c?jaw*'),lock=(1,190))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.4,-19.5,4.6),(-.25,0,3.75),29,(0,-.3,3.6),2.8)),
 W=dict(k,cam=lambda f,u:((-6.0,-10.6,4.6),(-1.35,0,3.75),31,(-1.8,.2,3.6),2.8)),
 X=dict(k,cam=lambda f,u:((3.4,-10.4,1.8),(.9,0,2.75),31,(1.,-.4,2.6),2.6)),
 C=dict(k,cam=lambda f,u:((-4.6,-6.6,4.7),(-3.05,.3,3.3),33,(-3.1,.4,3.3),2.6)))
