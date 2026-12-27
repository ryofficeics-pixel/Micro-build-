import sys; sys.path.insert(0,'pipeline/v4')
def eve(bpy):
    from props import dusk; dusk(bpy,.58,.32,.80); o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=eve,blend='v4/ep085/wT.blend',N=300,lock=(1,300),full=True,every=True)      # full: the sparks light the whole room
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.30,-9.71,3.38),(0.05,0.00,2.25),30,(0,-.4,2.4),2.8)),
 W=dict(k,cam=lambda f,u:((1.20,-9.06,3.15),(0.05,0.00,2.20),31,(0,-.4,2.3),2.6)),
 X=dict(k,cam=lambda f,u:((-0.24,-5.00,2.98),(0.00,0.00,2.42),34,(0,0,2.45),2.4)),
 C=dict(k,tweak=no(('Bob','Luna')),cam=lambda f,u:((.7,-7.0,1.9),(.15,-.3,1.95),35,(0,-.3,2.2),2.4)))
