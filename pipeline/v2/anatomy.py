"""Joint audit on the final animation. J = child rotation relative to parent, measured from the rest pose in body axes
(x = lateral, -y = forward, z = up). Limits: standard clinical active range of motion (AAOS-style), a few degrees tolerance."""
import bpy,sys,math,numpy as np
S=__import__('os').environ['MB_V2_WORK']+'/v2/'; shot=sys.argv[-1]; bpy.ops.wm.open_mainfile(filepath=S+f'shot{shot}.blend'); s=bpy.context.scene
for o in bpy.data.objects:
    if o.type!='ARMATURE': o.hide_viewport=True
F=range(1,s.frame_end+1); deg=np.degrees
def twist(J,ax):
    q=np.array(__import__('mathutils').Matrix(J.tolist()).to_quaternion()); a=2*math.atan2(q[1:]@ax,q[0]); return deg((a+math.pi)%(2*math.pi)-math.pi)
bad=0
for a in [o for o in bpy.data.objects if o.type=='ARMATURE']:
    B=a.data.bones; MW=np.array(a.matrix_world); R0={b.name:MW@np.array(b.matrix_local) for b in B}; W={b.name:[] for b in B}
    for f in F:
        s.frame_set(f)
        for b in B: W[b.name].append(MW@np.array(a.pose.bones[b.name].matrix))
    W={k:np.array(v) for k,v in W.items()}; D=lambda n:np.einsum('fij,jk->fik',W[n][:,:3,:3],R0[n][:3,:3].T); rel=lambda p,c:np.einsum('fji,fjk->fik',D(p),D(c))
    hd=lambda n:R0[n][:3,3]; uv=lambda v:v/np.linalg.norm(v)
    def rep(n,v,lo,hi):
        global bad; v=np.asarray(v); ok=v.min()>=lo and v.max()<=hi; bad+=not ok; print(f"{'ok ' if ok else 'BAD'} {a.name:5}{n:26} {v.min():7.1f} ..{v.max():7.1f}   limit {lo}..{hi}"+('' if ok else f"  worst f{int(np.argmax(np.maximum(lo-v,v-hi)))+1}, {int(((v<lo)|(v>hi)).sum())} frames"))
    mx=0
    for b in B:
        if b.parent and b.name not in('pelvis','Root','root'): d=np.linalg.norm(W[b.name][:,:3,3]-W[b.parent.name][:,:3,3],axis=1); mx=max(mx,float(np.ptp(d)/max(d.mean(),.02)))
    rep('bone length change %',[mx*100],0,.5)
    for k,sg in(('l',1),('r',-1)):
        k_='_'+k; fwd=np.array([0,-1.,0]); lat=np.array([sg*1.,0,0])
        def swing(p,c,e,f_=fwd):   # flexion toward f_, side deviation, twist
            v0=uv(hd(e)-hd(c)); J=rel(p,c); v=J@v0; ax=uv(np.cross(v0,f_)); f0=uv(np.cross(ax,v0)); return deg(np.arctan2(v@f0,v@v0)),deg(np.arcsin(np.clip(v@ax,-1,1))),np.array([twist(j,v0) for j in J])
        def hinge(p,c,e,back):     # absolute bend incl. rest bend
            v0=uv(hd(e)-hd(c)); u0=uv(hd(c)-hd(p)); ax=uv(np.cross(u0,-fwd if back else fwd)); g=uv(np.cross(ax,u0)); v=rel(p,c)@v0; return deg(np.arctan2(v@g,v@u0)),deg(np.arcsin(np.clip(v@ax,-1,1)))
        fl,sd,tw=swing('pelvis','thigh'+k_,'calf'+k_); rep('hip flex/ext '+k,fl,-30,120); rep('hip side '+k,sd,-45,45); rep('hip twist '+k,tw,-45,45)
        fl,sd=hinge('thigh'+k_,'calf'+k_,'foot'+k_,True); kn=fl; rep('knee bend '+k,fl,-5,140); rep('straightest knee '+k,[np.percentile(kn,3)],-3,22 if shot=='C' else 60); rep('knee path jump m '+k,np.linalg.norm(np.diff(W['calf'+k_][:,:3,3],2,axis=0),axis=1),0,.075); rep('knee sideways '+k,sd,-10,10); rep('knee twist '+k,swing('thigh'+k_,'calf'+k_,'foot'+k_)[2],-30,30)
        rep('knee speed deg/s '+k,abs(np.diff(kn))*30,0,600)
        J=rel('calf'+k_,'foot'+k_); f0=uv(hd('ball'+k_)-hd('foot'+k_)); f0=uv(f0*[1,1,0]); up=np.array([0,0,1.]); v=J@f0; rep('ankle up/down '+k,deg(np.arcsin(np.clip(v@up,-1,1))),-50,25); rep('ankle yaw '+k,[twist(j,up) for j in J],-30,30); u=J@up; rep('ankle roll '+k,deg(np.arcsin(np.clip(u@np.cross(up,f0),-1,1))),-25,35)
        fl,sd=hinge('upperarm'+k_,'lowerarm'+k_,'hand'+k_,False); rep('elbow bend '+k,fl,-8,150); rep('elbow sideways '+k,sd,-12,12); rep('forearm twist '+k,swing('upperarm'+k_,'lowerarm'+k_,'hand'+k_)[2]+swing('lowerarm'+k_,'hand'+k_,'middle_01'+k_)[2],-90,90)
        v0=uv(hd('middle_01'+k_)-hd('hand'+k_)); rep('wrist bend '+k,deg(np.arccos(np.clip(rel('lowerarm'+k_,'hand'+k_)@v0@v0,-1,1))),0,75)
        # shoulder: upper arm elevation from trunk-down
        v0=uv(hd('lowerarm'+k_)-hd('upperarm'+k_)); v=rel('spine_03','upperarm'+k_)@v0; rep('arm raise '+k,deg(np.arccos(np.clip(-v[:,2],-1,1))),0,180); rep('arm behind back '+k,deg(np.arcsin(np.clip(v[:,1],-1,1))),-90,60); rep('collarbone '+k,deg(np.arccos(np.clip((np.einsum('fii->f',rel('spine_03','clavicle'+k_))-1)/2,-1,1))),0,45)
    for n,p,c,l in(('trunk bend','pelvis','spine_03',75),('neck+head','spine_03','head',75)):
        J=rel(p,c); up=np.array([0,0,1.]); rep(n+' tilt',deg(np.arccos(np.clip(J[:,2,2],-1,1))),0,l); rep(n+' twist',[twist(j,up) for j in J],-50 if n[0]=='t' else -80,50 if n[0]=='t' else 80)
    pops=[(float(np.abs(np.diff(W[b.name][:,:3,3],2,axis=0)).max()),b.name) for b in B if b.name in('head','hand_l','hand_r','foot_l','foot_r','calf_l','calf_r','pelvis')]; print('   biggest frame-to-frame jerk (m)',[(n,round(v,3)) for v,n in sorted(pops,reverse=True)[:4]])
print('SHOT',shot,'violations',bad)
