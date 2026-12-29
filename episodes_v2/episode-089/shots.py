def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep089/wT.blend',N=300,lock=(1,300))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.23,-11.78,3.62),(0.00,0.00,2.30),30,(0,-.6,2.4),2.8)),
 W=dict(k,zoom=(1,1.07,0.05,0.45),cam=lambda f,u:((1.59,-11.56,3.89),(0.65,0.00,2.40),28.9,(.6,-.5,2.5),2.6)),
 X=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((1.2,-6.6,3.6),(1.05,0,2.72),36,(1,-.2,2.7),2.4)),
 C=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((-1.79,-7.37,3.38),(-1.00,-0.20,2.55),35,(-1,-.3,2.6),2.4)))
