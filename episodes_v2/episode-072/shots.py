def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transparent_max_bounces=max(c.transparent_max_bounces,16); c.transmission_bounces=max(c.transmission_bounces,12); c.max_bounces=max(c.max_bounces,14)
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep072/wT.blend',N=286,lock=(1,286),full=True)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.31,-10.63,3.74),(0.00,0.00,2.85),30,(0,-.8,2.4),2.8)),
 W=dict(k,zoom=(1,1,0,0.45),cam=lambda f,u:((1.17,-9.70,3.52),(0.00,0.00,2.80),31,(0,-.8,2.4),2.6)),
 X=dict(k,cam=lambda f,u:((-.6,-8.6,2.6),(-.75,0,2.35),33,(-1.1,0,2.2),2.6)),
 C=dict(k,tweak=no(('Luna',)),cam=lambda f,u:((1.7,-5.6,2.0),(1.2,0,1.95),35,(1.18,-.3,1.7),2.2)))
