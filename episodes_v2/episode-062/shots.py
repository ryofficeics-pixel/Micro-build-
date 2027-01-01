def soft(bpy):
    o=bpy.data.objects['bounce']; o.visible_glossy=False; o.visible_transmission=False; c=bpy.context.scene.cycles; c.transmission_bounces=max(c.transmission_bounces,14); c.max_bounces=max(c.max_bounces,16)
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep062/w{s}.blend',N=n,lock_objs=() if s=='P' else ('can','water','pad?','arm?','fork','eye','drum','axle','carm*','grip*','rope?'),lock=(1,n),grow=20,cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('C',250,((-.75,-8.6,2.6),(-.50,0,1.62),48,(-.5,0,1.5),2.8)),                 # hook: the crunch
 P=k('P',150,((.55,-5.0,1.85),(-.50,0,1.30),48,(-1.1,0,1.4),2.8)),              # Bob squeezes
 L=k('C',250,((.75,-7.0,2.35),(1.16,0,1.55),50,(1.9,0,1.3),2.8)),                # Luna cranks it down
 B=k('C',250,((-.35,-3.9,1.75),(-1.42,-.05,1.32),42,(-1.8,0,1.5),2.0)))         # Bob covers his head, looks at his hands
