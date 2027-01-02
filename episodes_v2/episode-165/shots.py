def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.max_bounces=18; c.transmission_bounces=18     # light crosses up to 14 glass and liquid surfaces
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep165/wT.blend',N=540,lock_objs=('rod?','bead?','cap?','bar','str*','liq?','glass?'),lock=(1,540))
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.3,-13.4,4.4),(0,-.1,2.05),33,(0,-.3,1.9),2.8)),
 W=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.5,-11.6,4.2),(0,0,2.05),32,(0,0,1.8),2.8)),
 X=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((-1.3,-6.6,2.6),(-1.0,0,1.45),33,(-1.1,0,1.3),2.8)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.8,-6.6,2.6),(1.0,0,1.45),33,(1.1,0,1.3),2.8)))
