def soft(bpy):
    bpy.data.objects['bounce'].visible_glossy=False; bpy.data.objects['bounce'].visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,16); c.max_bounces=max(c.max_bounces,18)
sm=lambda a,b,f:(lambda t:t*t*(3-2*t))(min(1,max(0,(f-a)/(b-a))))
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep056/w{s}.blend',N=n,lock_objs=('ball',) if s=='D' else ('ball','boat','stick*'),lock=(1,n),grow=20,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
def ride(f,u): x=-1.55+2.35*sm(1,118,f); return ((x+1.0,-5.6,1.95),(x,0,1.18),48,(x,0,1.5),2.8)      # glides along with the boat
SHOTS=dict(
 X=k('D',165,((.9,-5.4,1.95),(2.20,0,1.02),49,(2.6,0,1.4),2.8)),             # hook: Bob drops it, it sinks
 R=k('R',225,ride),                                                       # Luna comes paddling
 B=k('R',225,((.3,-5.5,1.9),(1.95,0,1.12),54,(1.8,0,1.3),2.8)),             # the ball into the boat
 L=k('R',225,((2.55,-3.4,1.95),(1.42,0,1.52),42,(1.3,0,1.75),2.3)),         # Luna's face
 U=k('R',225,((1.9,-3.9,.60),(1.55,0,.72),40,(1.7,0,.7),2.8)))              # at the water line: how deep it goes
