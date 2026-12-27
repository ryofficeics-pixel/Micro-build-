import math
W=math.pi/190
def turn(f): t=max(0,f-140); return W*(t*t/60 if t<30 else t-15)
def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False
def no(who):       # someone only half in the picture: leave them out of this shot
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=dict(tweak=soft,blend='v4/ep128/wT.blend',N=450,lock=(1,450))
def ride(f,u):      # the camera stands on the table and turns with it
    a=turn(f)+math.radians(55-90); return ((3.1*math.cos(a),3.1*math.sin(a),7.2),(0,0,.75),30,(0,0,.8),4.)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-.4,-11.6,5.6),(0,-.5,1.55),31,(0,-.6,1.2),2.8)),
 W=dict(k,cam=lambda f,u:((1.9,-11.4,5.8),(0,-.5,1.55),32,(0,-.6,1.2),2.6)),
 C=dict(k,tweak=no('Bob'),cam=lambda f,u:((-.9,-6.6,7.4),(0,-.1,.75),33,(0,0,.7),2.6)),
 R=dict(tweak=no(('Bob','Luna')),blend='v4/ep128/wT.blend',N=450,cam=ride))
