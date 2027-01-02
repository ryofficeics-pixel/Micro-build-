def soft(bpy): bpy.data.objects['bounce'].visible_glossy=False
def no(*who):
    def g(bpy): soft(bpy); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(who)]
    return g
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep053/w{s}.blend',N=n,lock_objs=('sheet',) if s=='S' else ('dart*',),lock=(1,n),grow=20,cam=lambda f,u:cam),**q)
SHOTS=dict(
 X=k('S',165,((-.15,-6.9,1.6),(-.58,0,1.02),42,(-1.,0,1.3),2.8),tweak=no('Luna')),          # hook: Bob throws, it flops
 L=k('P',180,((-.7,-5.0,1.55),(-1.45,0,1.20),54,(-1.7,-.1,1.4),2.3),tweak=no('Bob')),      # Luna throws the folded one
 W=k("P",180,((.2,-9.6,1.9),(0,0,1.12),42.5,(0,-.1,1.3),3.0)),                              # right across; Bob ducks
 F=k('P',180,((5.0,-2.7,1.35),(.4,-.1,1.22),42,(1.7,-.2,1.5),2.8)),                       # it comes at us over Bob
 B=k('S',165,((-.2,-9.3,1.8),(0,0,1.05),47,(0,0,1.3),3.0)))                              # both look at the flat one
