def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c_=bpy.context.scene.cycles; c_.transmission_bounces=max(c_.transmission_bounces,12); c_.max_bounces=max(c_.max_bounces,14)
k=dict(tweak=soft,blend='v4/ep075/wT.blend',N=394,lock_objs=('plainneedle','magnetneedle','magnettip','plaintip','plaincork','magnetcork','plainwater','magnetwater','cn*','*twjaw*','*twrod','*twyoke'),lock=(1,394),grow=30)
SHOTS=dict(
 A=dict(k,cam=lambda f,u:((-0.22,-9.58,5.59),(0.00,-0.10,0.85),29,(0,-.8,.6),2.8)),
 W=dict(k,cam=lambda f,u:((0.83,-9.80,4.89),(-0.05,-0.10,1.15),29.5,(0,-.8,.8),2.6)),
 X=dict(k,cam=lambda f,u:((2.04,-4.88,4.87),(1.35,-0.15,0.35),36,(1.6,0,.5),2.4)),
 C=dict(k,cam=lambda f,u:((-1.9,-4.6,4.6),(-1.35,-.15,.35),36,(-1.6,0,.5),2.4)))
