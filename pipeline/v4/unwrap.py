"""unwrap.py: rotation keys must never jump the long way round (+180 to -180 degrees, or a quaternion changing sign), or the motion blur of that frame sweeps backwards and shows a doubled object (found on Ep 54's spinner)."""
import numpy as np
def steps(v):
    """angles of one channel in frame order -> the same angles without full-turn jumps"""
    v=np.asarray(v,float); return v-2*np.pi*np.r_[0,np.cumsum(np.round(np.diff(v)/(2*np.pi)))]
def signs(Q):
    """n x 4 quaternions in frame order -> the same rotations, each on the side of the one before"""
    Q=np.asarray(Q,float); d=(Q[1:]*Q[:-1]).sum(1); return Q*np.r_[1,np.cumprod(np.where(d<0,-1,1))][:,None]
def fix(bpy):
    done=[]
    for a in bpy.data.actions:
        ch={}
        for l in a.layers:
            for st in l.strips:
                for b in st.channelbags:
                    for c in b.fcurves:
                        if c.data_path.endswith(('rotation_euler','rotation_quaternion')): ch.setdefault((b.slot_handle,c.data_path),{})[c.array_index]=c
        for (_,p),C in ch.items():
            get=lambda c:(lambda q:(c.keyframe_points.foreach_get('co',q),q)[1])(np.zeros(2*len(c.keyframe_points))).reshape(-1,2)
            K={i:get(c) for i,c in C.items()}
            if p.endswith('euler'): N={i:steps(k[:,1]) for i,k in K.items()}
            else:
                if len(K)<4 or len({len(k) for k in K.values()})>1: continue
                q=signs(np.stack([K[i][:,1] for i in range(4)],1)); N={i:q[:,i] for i in range(4)}
            for i,n in N.items():
                d=n-K[i][:,1]
                if np.abs(d).max(initial=0)<1e-6: continue
                c=C[i]
                for h in('co','handle_left','handle_right'):
                    v=np.zeros(2*len(n)); c.keyframe_points.foreach_get(h,v); v=v.reshape(-1,2)
                    v[:,1]=v[:,1]+d if p.endswith('euler') else np.where(np.abs(d)>1e-6,-v[:,1],v[:,1]); c.keyframe_points.foreach_set(h,v.ravel())
                c.update(); done.append((a.name,p[-24:],i))
    return done
