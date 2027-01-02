def soft(bpy): bpy.data.objects['bounce'].visible_glossy=False
k=lambda s,n,cam,**q:dict(dict(tweak=soft,blend=f'v4/ep054/w{s}.blend',N=n,lock_objs=('strip*',),lock=(1,n),grow=20,cam=cam if callable(cam) else (lambda f,u:cam)),**q)
sm=lambda a,b,f:(lambda t:t*t*(3-2*t))(min(1,max(0,(f-a)/(b-a))))
def down(f,u): q=sm(40,116,f); return ((-2.0,-7.9,2.9-1.3*q),(.28,0,3.0-1.75*q),43,(.9,0,1.5),2.8)
def hop(f,u): q,r=sm(58,110,f),sm(92,150,f); return ((-1.5-.3*q-.25*r,-6.4-.6*q-.9*r,1.5),(-.70-.50*q-.65*r,0,1.20),53-13*r,(-.6-.9*q-.5*r,0,1.3),2.8)      # backs off with Bob's leap
SHOTS=dict(
 U=k('U',150,((-3.7,-3.7,4.9),(0,-.05,4.25),47,(0,0,4.6),2.8)),                 # up on the shelf: Luna lets go
 S=k('S',215,hop),               # smack, right behind Bob
 O=k('O',215,down),                                                            # the open one comes down spinning
 C=k('O',215,((-.9,-3.6,1.55),(1.35,0,1.38),44,(1.7,0,1.55),2.3)),               # Bob's face goes round and round
 T=k('O',215,((-4.8,-2.9,2.1),(.47,.05,.95),40,(.9,0,1.1),2.6)))                     # it lands at Bob's feet
