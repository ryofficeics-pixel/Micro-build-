def soft(bpy): o=bpy.data.objects['bounce']; o.visible_glossy=False
k=dict(tweak=soft,blend='v4/ep053/wT.blend',N=220,lock_objs=('sheet','dart*','jaw*'),lock=(1,220))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((.6,-18.5,4.6),(-.55,0,4.2),29,(0,-.3,4.),2.8)),
 W=dict(k,cam=lambda f,u:((2.2,-11.4,3.4),(.6,0,3.2),31,(.8,-.6,3.),2.6)),
 X=dict(k,cam=lambda f,u:((6.2,-7.2,1.5),(-.3,0,3.5),33,(1.,-.8,3.),2.6)),
 C=dict(k,cam=lambda f,u:((.6,-9.0,8.6),(-2.55,.2,7.2),31,(-2.8,0,7.5),2.6)))
