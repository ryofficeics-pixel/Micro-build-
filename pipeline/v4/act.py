"""act.py episode_dir TAKE : captured motion onto the cast, feet on whatever the scene does -> $MB_V2_WORK/v4/epNNN/perf_<TAKE>.npz
stage.py: TAKES={take:dict(N, cast={name:dict(clip,start,x,y,heading,speed,keys,wide,face,floor)})}; floor(f,x,y)->(z,normal) in take frames, or
a function world(centre_of_mass_path)->floor when the ground reacts to the walker (solved twice)."""
import os,sys,runpy; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(os.path.dirname(H),d) for d in('v3','v2')]
sys.path.insert(0,H); import neck
from mv import *; from gait import gait
epd,take=sys.argv[-2:]; ED=W+f'v4/ep{epd.rstrip("/")[-3:]}/'; os.makedirs(ED,exist_ok=True); ST=runpy.run_path(epd+'/stage.py'); TK=ST['TAKES'][take]; N=TK['N']; RAMP,SET=26,14; PRE=RAMP+SET
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def person(nm):
    bpy.ops.wm.open_mainfile(filepath=V+f'{nm}.d.blend'); return bpy.data.objects[nm],next(o for o in bpy.data.objects if 'boots' in o.name)
def lead(arm,P0):
    """A-pose -> first pose, so cloth starts from its sewn shape and settles"""
    B=arm.data.bones; R0={b.name:np.array(arm.matrix_world@b.matrix_local) for b in B}; out=[]
    for i in range(RAMP):
        t=sm(0,RAMP-1,i); W={}
        for b in B:
            n=b.name; p=b.parent.name if b.parent else None; r0,r1=(R0[n],P0[n]) if p is None else (np.linalg.inv(R0[p])@R0[n],np.linalg.inv(P0[p])@P0[n]); a,c=Ro.from_matrix(orth(r0[:3,:3])),Ro.from_matrix(orth(r1[:3,:3])); L=np.eye(4); L[:3,:3]=(a*Ro.from_rotvec((a.inv()*c).as_rotvec()*t)).as_matrix(); L[:3,3]=r0[:3,3]*(1-t)+r1[:3,3]*t
            if n=='pelvis':
                q0,q1=R0[n],P0[n]; a,c=Ro.from_matrix(orth(q0[:3,:3])),Ro.from_matrix(orth(q1[:3,:3])); L=np.eye(4); L[:3,:3]=(a*Ro.from_rotvec((a.inv()*c).as_rotvec()*t)).as_matrix(); L[:3,3]=q1[:3,3]+np.array([0,0,(q0[2,3]-q1[2,3])*(1-t)]); W[n]=L; continue
            W[n]=L if p is None else W[p]@L
        out.append(W)
    return out
def look(base,keys,wide,neck=.4,lift=0,hips=0,chest=0):      # chest: opens a rounded upper back by so many degrees
    wt=dict(spine_03=.1 if neck else 0,neck_01=neck,head=1.)
    up=lambda f:rv(np.cross(base,UP),math.radians(lift(f-SET) if callable(lift) else lift)); legs=('thigh','calf','foot','ball')+(() if hips else ('pelvis',))      # hips: the pelvis is raised with the back, no kink at the waist
    def a(f,n):
        e=b(f,n); q=chest*{'spine_02':.5,'spine_03':1.,'neck_01':1.}.get(n,0); e=e if not q else (rv(np.cross(base,UP),math.radians(q)) if e is None else e@rv(np.cross(base,UP),math.radians(q))); return e if not lift or n.startswith(legs) else (up(f) if e is None else e@up(f))
    def b(f,n):
        if n[:-2] in('upperarm','lowerarm','hand') and wide: return rv(base,math.radians(wide)*{'u':1,'l':.7,'h':.1}[n[0]]*(1 if n[-1]=='l' else -1))
        if n not in wt or not keys: return None
        y,p,r=[math.radians(q)*wt[n] for q in keys(f-SET)]; S_=np.cross(base,UP); return rv(UP,y)@rv(S_,p)@rv(base,r)
    return a
def steady(hold,T,SET,SM,span=13):
    """a hold that jumps from one gesture to the next within a frame is led over in half a second (the jump is kept as an offset that fades away)"""
    res={}; at=lambda f:SM[min(max(0,f+SET-1),len(SM)-1)]
    def arr(v): return np.concatenate([np.asarray(v[0],float),nz(np.asarray(v[1],float)),nz(np.asarray(v[2],float)),[float(v[3]) if len(v)>3 else 1.]])
    def fill():
        off={}; last={}; prev={}; jumps=[]
        for f in range(1-SET-2,T-SET+3):
            o={}; h=hold(f,at(f)) or {}
            for s_ in 'lr':
                v=h.get(s_); a_=arr(v) if v else np.concatenate([last[s_][:9],[0.]]) if s_ in last else None
                if a_ is None: continue
                if s_ in prev:
                    d=a_-prev[s_]; w_=max(a_[9],prev[s_][9]); bad=(np.linalg.norm(d[:3])>.10 and w_>.25 and min(a_[9],prev[s_][9])>.02) or abs(d[9])>.25
                    if bad: off[s_]=(last[s_]-a_,f); jumps.append((s_,f))
                prev[s_]=a_; b_=a_.copy()
                if s_ in off:
                    D_,f_=off[s_]; t=(f-f_+1)/span
                    if t<1: b_=a_+D_*(1-t*t*(3-2*t))
                    else: del off[s_]
                last[s_]=b_; e=tuple(v[4:]) if v else ()
                if v or b_[9]>.001: o[s_]=(tuple(b_[:3]),tuple(b_[3:6]),tuple(b_[6:9]),float(np.clip(b_[9],0,1)))+e
            res[f]=o
        return jumps
    J_=fill()
    if not J_: return hold
    print('  led over jumps of the hands at',J_)
    def g(f,Sm):
        base=hold(f,Sm) or {}; z=hold(f,at(f)) or {}; o=dict(base); r_=res.get(f,{})      # the mark may follow the shoulders: only the offset is added
        for s_,v in r_.items():
            if s_ in base: a_,z_=arr(base[s_]),arr(z[s_]); q=a_+np.concatenate([np.asarray(v[0])-z_[:3],np.asarray(v[1])-z_[3:6],np.asarray(v[2])-z_[6:9],[v[3]-z_[9]]]); o[s_]=(tuple(q[:3]),tuple(nz(q[3:6])),tuple(nz(q[6:9])),float(np.clip(q[9],0,1)))+tuple(base[s_][4:])
            else: o[s_]=v
        return o
    return g
def reach_sway(P,i,hold,again,kw,most=.11):
    """a hand that cannot reach its mark, or whose mark is right at the belly: the body shifts its weight that way, feet stay where they are (as people do)"""
    T_=len(P); S0=np.array(kw.get('sway',np.zeros((T_,3))),float); add=np.zeros((T_,3)); first=None
    for it in range(4):
        q=np.zeros((T_,3)); far=0.
        for f,Q in enumerate(P):
            hh=hold(f) or {}; n=[]; lat=nz((Q['upperarm_l'][:3,3]-Q['upperarm_r'][:3,3])*[1,1,0]); fw=np.cross(lat,UP); sp=(Q['spine_02'][:3,3]+Q['spine_03'][:3,3])/2
            for s_,v in hh.items():
                w=float(v[3]) if len(v)>3 else 1.
                if w<.3: continue
                a,k,h=(Q[b+s_][:3,3] for b in('upperarm_','lowerarm_','hand_')); pal=.5*(h+Q['middle_01_'+s_][:3,3]); m=np.asarray(v[0],float)-pal; L=np.linalg.norm(m); st=np.linalg.norm(h-a)/(np.linalg.norm(k-a)+np.linalg.norm(h-k)); e=max(0.,L-.05)
                if w>.95: far=max(far,e*(st>.97))
                if st>.97 and e>0: d=m/L*e*w; n.append(d*[1,1,0]*min(2.,L/max(np.linalg.norm(m[:2]),.35*L)))
                g=.15-(np.asarray(v[0],float)-sp)@fw
                if g>0 and abs((np.asarray(v[0],float)-sp)@lat)<.20 and st<.97: n.append(-fw*min(g,.08)*w)
            if n: q[f]=sum(n)/max(1,len(n))
        if first is None: first=far
        q=gf(q,6,axis=0)
        if np.linalg.norm(q,axis=1).max()<.006: break
        if it==3: break
        add=add+q*1.15; r=np.linalg.norm(add,axis=1); add=add*np.minimum(1,most/np.maximum(r,1e-6))[:,None]; kw['sway']=S0+gf(add,3,axis=0); P,i=again()
    print(f'  sway towards the work: up to {np.linalg.norm(add,axis=1).max()*100:.0f} cm; hands off by {first*100:.0f} -> {far*100:.0f} cm'); return P,i
D={}
for nm,c in TK['cast'].items():
    arm,bo=person(nm); hd=c.get('heading',0.); h=np.array(c.get('face',(math.cos(hd),math.sin(hd),0)),float); kw=dict(air=bool(c.get('air')),bob=c.get('bob',1.),curl=c.get('curl',(22,32,16)),x0=c['x'],y0=c['y'],heading=hd,speed=c.get('speed',1.),add=look(h,c.get('keys'),c.get('wide',0),c.get('neck',.4),c.get('lift',0),c.get('hips',0),c.get('chest',0))); T=N+SET; cl_=Clip(c['clip']); c['start']=(lambda i,w_=c['start']:w_(i-SET+1)) if callable(c['start']) else c['start']
    mk=lambda fl:(lambda f,x,y:fl(f-SET+1,x,y)) if fl else None
    if any(q in c for q in('aim','stand','stand0')):      # clips on the spot: turn to a given facing (deg) and put the standing feet on a given point
        P,i=move(arm,bo,cl_,c['start'],T,**kw)
        if 'aim' in c:
            v=np.mean([Q['thigh_l'][:3,3]-Q['thigh_r'][:3,3] for Q in P],0); fw=np.cross(v,UP); kw['heading']+=math.radians(c['aim'])-math.atan2(fw[1],fw[0]); h=np.array([math.cos(math.radians(c['aim'])),math.sin(math.radians(c['aim'])),0]); kw['add']=look(h,c.get('keys'),c.get('wide',0),c.get('neck',.4),c.get('lift',0),c.get('hips',0),c.get('chest',0)); P,i=move(arm,bo,cl_,c['start'],T,**kw)
        if 'stand' in c or 'stand0' in c:      # stand0: only the opening second counts (he moves later)
            c.setdefault('stand',c.get('stand0')); w=np.stack([i['con'][q] for q in c.get('on','lr')],1); w[30:]*=0 if 'stand0' in c else 1; q_=np.stack([[ .5*(Q['foot_'+s][:2,3]+Q['ball_'+s][:2,3]) for s in c.get('on','lr')] for Q in P]); m=(q_*w[...,None]).sum((0,1))/w.sum(); kw['x0']+=c['stand'][0]-m[0]; kw['y0']+=c['stand'][1]-m[1]
    if c.get('square') is not None and c.get('square') is not False:      # square: the chest faces this way (deg; True = aim) whatever the clip does; waist turns along, head and feet stay as they are
        P,i=move(arm,bo,cl_,c['start'],T,**kw); sp_=[Q['spine_03'][:3,3] for Q in P]
        def hands_(f,was={}):      # 'hands': towards the middle of the held points
            k_=min(max(0,int(f)+SET),len(P)-1); h_=c['hold'](f,(P[k_]['upperarm_l'][:3,3]+P[k_]['upperarm_r'][:3,3])/2) or {}; pt=[(np.asarray(v[0],float)-sp_[k_],float(v[3]) if len(v)>3 else 1.) for v in h_.values()]; d_=sum((nz(q*[1,1,0])*w for q,w in pt),np.zeros(3))
            return math.degrees(math.atan2(d_[1],d_[0])) if np.linalg.norm(d_)>.1 else c.get('aim',0.)
        g_=hands_ if c['square']=='hands' else c['square'] if callable(c['square']) else (lambda f,v_=(c['aim'] if c['square'] is True else c['square']):v_)
        cy=np.array([math.degrees(math.atan2(-(l:=Q['upperarm_l'][:3,3]-Q['upperarm_r'][:3,3])[0],l[1])) for Q in P]); th=np.array([(g_(k_-SET)-y_+180)%360-180 for k_,y_ in enumerate(cy)]); th=gf(np.clip(np.degrees(np.unwrap(np.radians(th))),-50,50),5); old=kw['add']
        def add_(f,n,old=old,th=th):
            w_=0. if n.startswith(('thigh','calf','foot','ball','pelvis','root','head')) else dict(spine_01=.3,spine_02=.65,neck_01=.5).get(n,1.); e=old(f,n); t_=th[min(max(int(f),0),len(th)-1)]*w_
            return e if not w_ else rv(UP,math.radians(t_)) if e is None else rv(UP,math.radians(t_))@e
        kw['add']=add_; print(f'  {nm}: chest turned by {th.min():.0f}..{th.max():.0f} degrees')
    if c.get('world'):
        P,i=move(arm,bo,cl_,c['start'],T,**kw)
        for _ in range(2): fl=c['world'](np.array([Q['spine_01'][:3,3] for Q in P])[SET:]); P,i=move(arm,bo,cl_,c['start'],T,floor=mk(fl),**kw)
        D[nm+'_world']=np.array(fl.state)
    else: P,i=move(arm,bo,cl_,c['start'],T,floor=mk(c.get('floor')),**kw)
    if c.get('push'):      # both palms on a block he pushes along +x; the block follows his shoulders (never backwards), always within reach
        q=c['push']; Sh=[np.array([Q['upperarm_'+s][:3,3] for Q in P]) for s in 'lr']; arm_=.995*(np.linalg.norm(P[0]['lowerarm_l'][:3,3]-P[0]['upperarm_l'][:3,3])+np.linalg.norm(P[0]['hand_l'][:3,3]-P[0]['lowerarm_l'][:3,3])); y_=np.mean([a[:,1].mean() for a in Sh]); m=(Sh[0][:,0]+Sh[1][:,0])/2; X_=np.maximum.accumulate(gf(m,q.get('smooth',9))) if not q.get('stuck') else np.full(len(m),m.mean()); g=q.get('gap',.2)
        kw['sway']=np.stack([gf(gf(m,q.get('smooth',9))-m if not q.get('stuck') else m.mean()-m,1.),0*m,0*m],1)*q.get('hold',1.)+np.array([q['heave'](f-SET) if 'heave' in q else (0,0,0) for f in range(T)]); P,i=move(arm,bo,cl_,c['start'],T,floor=mk(c.get('floor')),**kw); Sh=[np.array([Q['upperarm_'+s][:3,3] for Q in P]) for s in 'lr']
        rc=min((a[:,0]+np.sqrt(np.maximum(arm_**2-(a[:,2]-(q['z']-.05))**2-(a[:,1]-y_-g*k)**2,.01))-X_[SET-2:]).min() for a,k in zip([a_[SET-2:] for a_ in Sh],(1,-1)))+.02-q.get('bend',.03); X_=X_+rc; dx=q['x']-X_[SET]; dy=q.get('y',0)-y_; kw['x0']+=dx; kw['y0']+=dy; X_=X_+dx
        hs=lambda f:{s:((X_[f],q.get('y',0)+k*g,q['z']),(.0,k*.18,1.),(1.,0,0)) for s,k in(('l',1),('r',-1))}; P,i=move(arm,bo,cl_,c['start'],T,floor=mk(c.get('floor')),hands=hs,**kw); D['push_x']=X_[SET:]; print('  block path',X_[SET::15].round(2),'reach',round(float(rc),2))
    if c.get('haul'):      # both fists on a level rope he faces: (rope y, rope z, how far ahead of the shoulders, gap between the fists); he only ever moves towards the load (heading), the rope with him -> haul_x: front fist
        q=c['haul']; ux=np.array([math.cos(hd),math.sin(hd),0]); sd=np.cross(UP,ux)
        for _ in range(3):      # shift him until his shoulders are centred on the rope
            m=np.mean([(Q['upperarm_l'][:3,3]+Q['upperarm_r'][:3,3])/2 for Q in P[SET:]],0); kw['x0']+=0; kw['y0']+=q['y']-m[1]+q.get('dy',0); P,i=move(arm,bo,cl_,c['start'],T,floor=mk(c.get('floor')),**kw)
        m=np.array([(Q['upperarm_l'][:3,3]+Q['upperarm_r'][:3,3])/2@ux for Q in P]); X_=gf(np.maximum.accumulate(gf(m,q.get('smooth',7))),3)+q['ahead']; g=q.get('gap',.26); F_=q.get('front','l')
        hs=lambda f:{s:(ux*(X_[f]-(0 if s==F_ else g))+np.array([0,q['y'],q['z']])-UP*.0+(-ux*(ux@np.array([0,q['y'],0]))),nz(ux*.45+UP*.75-sd*k*.25),nz(-sd*k-UP*.15)) for s,k in(('l',1),('r',-1))}
        P,i=move(arm,bo,cl_,c['start'],T,floor=mk(c.get('floor')),hands=hs,**kw); D['haul_x']=(X_*ux[0])[SET:]; print('  rope path',D['haul_x'][::15].round(2))
    if c.get('grip'):      # both fists hold lines overhead: (forward, half gap, up) from the middle of the shoulders
        a_,g_,u_,*ax_=c['grip']; Sm=gf(np.array([(Q['upperarm_l'][:3,3]+Q['upperarm_r'][:3,3])/2 for Q in P]),2,axis=0); ac=np.array([Q['upperarm_l'][:3,3]-Q['upperarm_r'][:3,3] for Q in P]); ac=gf(ac*[1,1,0],3,axis=0); ac/=np.linalg.norm(ac,axis=1)[:,None]; ac=ac if not ax_ else np.tile(np.array(ax_[0],float),(len(ac),1));      # 4th value: direction right->left fist of a bar that cannot turn
        fw_=np.cross(ac,UP)
        P,i=move(arm,bo,cl_,c['start'],T,floor=mk(c.get('floor')),hands=lambda f:{s:(Sm[f]+fw_[f]*a_+ac[f]*g_*k+UP*u_,UP*.9+fw_[f]*.25,fw_[f]) for s,k in(('l',1),('r',-1))},**kw)
    if c.get('hold'):      # hands on anything: hold(f, shoulders)->{'l':(palm point, finger direction, palm normal[, weight 0..1])}, f in take frames; 0 hands the arm back to the capture
        Sm=gf(np.array([(Q['upperarm_l'][:3,3]+Q['upperarm_r'][:3,3])/2 for Q in P]),3,axis=0); c['hold']=c['hold'] if c.get('quick') else steady(c['hold'],T,SET,Sm); P,i=move(arm,bo,cl_,c['start'],T,floor=mk(c.get('floor')),hands=lambda f:c['hold'](f-SET+1,Sm[f]),**kw)
        if not c.get('sway_off'): P,i=reach_sway(P,i,lambda f:{s_:v for s_,v in (c['hold'](f-SET+1,Sm[f]) or {}).items() if np.linalg.norm(np.asarray(v[0])-np.asarray((c['hold'](f-SET+1,Sm[f]+[.1,0,0]) or {}).get(s_,v)[0]))<.02},lambda: move(arm,bo,cl_,c['start'],T,floor=mk(c.get('floor')),hands=lambda f:c['hold'](f-SET+1,Sm[f]),**kw),kw)
    if c.get('at'):      # hang the whole take on a point: mean pelvis position in the first second
        o_=np.mean([Q['pelvis'][:3,3] for Q in P[SET:SET+30]],0)
        for Q in P:
            for n_,M in Q.items(): M[:3,3]+=(np.array(c['at'])-o_)*(n_.lower()!='root')
    if c.get('carry'):      # the whole take is solved on a still floor and then moved with a boat, cart .. : carry(f) = 4x4
        for k_,Q in enumerate(P):
            C_=np.array(c['carry'](k_-SET+1),float)
            for n_,M in Q.items():
                if n_.lower()!='root': M[:]=C_@M
    if c.get('ride'):      # stands on something another take member moves
        r_=np.concatenate([np.full(SET,D['push_x'][0]),D['push_x']])-D['push_x'][0]
        for Q,d_ in zip(P,r_):
            for n_,M in Q.items(): M[0,3]+=d_*(n_.lower()!='root')      # the root bone is never keyed
    for s_ in 'lr': D[nm+'_palm_'+s_]=np.array([.5*(Q['hand_'+s_][:3,3]+Q['middle_01_'+s_][:3,3]) for Q in P[SET:]])
    print('PERF',take,nm,c['clip'],gait(J(P[SET:]))); names=[b.name for b in arm.data.bones]; D[nm+'_names']=np.array(names); D[nm+'_pose']=neck.fix(arm,names,np.array([[X[n] for n in names] for X in lead(arm,P[0])+P],float)).astype(np.float32); print('  ',neck.fix.note); D[nm+'_con']=np.stack([i['con']['l'],i['con']['r']],1)[SET:]
np.savez(ED+f'perf_{take}.npz',PRE=PRE,neck_ok=1,**D); print('SAVED perf',take,{k:v.shape for k,v in D.items()})
