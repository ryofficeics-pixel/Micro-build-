def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep130/wT.blend',N=450,lock_objs=('ball*','string','paddle','paddlerod'),lock=(1,450))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-12.2,3.4),(-.15,0,2.25),30,(.4,0,1.7),2.8)),
 W=dict(k,cam=lambda f,u:((2.2,-11.8,3.2),(-.1,0,2.25),30,(.8,0,1.7),2.6)),
 X=dict(k,zoom=(1.,1.07,0.049,.45),cam=lambda f,u:((-1.0,-10.6,2.3),(0,0,1.95),31,(.6,0,1.6),2.4)),
 C=dict(k,tweak=no('Bob'),cam=lambda f,u:((.75,-4.9,1.95),(1.72,0,1.42),40,(2.0,0,1.45),2.6)))
