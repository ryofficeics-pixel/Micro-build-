import sys; sys.path.insert(0,'pipeline/v4'); from props import dusk
def soft(bpy):
    dusk(bpy,.55,.45,.6); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep120/wT.blend',N=310,lock=(1,310),full=True)
SHOTS=dict(
 A=dict(k,zoom=(1.,1.07,0.604,.45),cam=lambda f,u:((-0.02,-10.16,3.47),(0.15,-0.10,2.55),31,(.1,-.7,2.4),2.8)),
 W=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((-0.62,-8.10,4.59),(-0.05,0.00,3.95),33,(0,0,3.95),2.6)),
 C=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((1.07,-7.55,3.73),(0.55,0.00,3.02),35,(.5,0,3.),2.4)),
 X=dict(k,tweak=no(('Bob', 'Luna')),cam=lambda f,u:((0.97,-7.92,2.14),(0.55,0.00,1.62),35,(.5,0,1.6),2.4)))
