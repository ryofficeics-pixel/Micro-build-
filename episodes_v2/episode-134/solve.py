"""Loose sticks as hard bodies with friction (MuJoCo; not a dependency of the repo: PYTHONPATH=<folder with mujoco>).
T: small bridge on the table: pressed from above, then its middle red stick is lifted, and everything falls apart. S: big bridge with a board and Bob's weight on it.
Writes bridge_T.npz / bridge_S.npz: position and quaternion of every stick per film frame."""
import sys,math,os,numpy as np,mujoco
sys.path.insert(0,'episodes_v2/episode-134'); import importlib.util
sp=importlib.util.spec_from_file_location('st','episodes_v2/episode-134/stage.py'); st=importlib.util.module_from_spec(sp); sp.loader.exec_module(st)
def run(shot):
    Q=st.QS[shot]; B=st.sticks(); g=[]; q2=lambda d:(lambda a,w:(w,*a))(np.cross([0,0,1.],d)/max(1e-12,np.linalg.norm(np.cross([0,0,1.],d)))*math.sin(math.acos(max(-1,min(1,d[2])))/2),math.cos(math.acos(max(-1,min(1,d[2])))/2))
    for nm,c,d,l,r in B:
        c=np.array(c)*Q; q=q2(np.array(d)); g.append(f'<body name="{nm}" pos="{c[0]} {c[1]} {c[2]}" quat="{q[0]} {q[1]} {q[2]} {q[3]}"><freejoint/><geom type="capsule" size="{r*Q} {(l/2-r)*Q}" density="620"/></body>')
    bk=''.join(f'<geom type="box" size="{.475*Q} {1.*Q} {st.BANK*Q/2}" pos="{d*(1.98+.475)*Q} 0 {st.BANK*Q/2}"/>'+f'<geom type="box" size="{.05*Q} {.9*Q} {.045*Q}" pos="{d*(st.at(3)[0]+st.r+.052)*Q} 0 {(st.BANK+.045)*Q}"/>' for d in(-1,1))
    dk=f'<body name="deck" pos="0 0 {(st.TIP+.045)*Q}"><freejoint/><geom type="box" size="{st.DK[0]/2*Q} {st.DK[1]/2*Q} {.04*Q}" density="600"/></body>' if shot=='S' else ''
    lift=f'<body name="grip" mocap="true" pos="0 0 {st.at(0)[1]*Q}"/>' if shot=='T' else ''
    eq='<equality><weld name="w" body1="grip" body2="cross3" active="false" solref="0.01 1"/></equality>' if shot=='T' else ''
    m=mujoco.MjModel.from_xml_string(f'<mujoco><option timestep="0.0004" cone="elliptic" impratio="60" noslip_iterations="10" integrator="implicitfast"/><default><geom condim="6" friction="0.6 0.002 0.0002" solref="0.003 1" solimp="0.95 0.995 0.0005"/></default><worldbody><geom type="plane" size="5 5 .1"/>{bk}{"".join(g)}{dk}{lift}</worldbody>{eq}</mujoco>')
    d=mujoco.MjData(m); ids=[m.body(nm).id for nm,*_ in B]+([m.body('deck').id] if shot=='S' else []); O=[]; n=round(1/30/st.SLOW[shot]/m.opt.timestep); c3=m.body('cross3').id
    def force(f):
        d.xfrc_applied[:]=0
        if shot=='T': d.xfrc_applied[c3,2]=-st.press(f)
        else: d.xfrc_applied[m.body('deck').id,2]=-st.load(f); d.xfrc_applied[m.body('deck').id,4]=-0.
    force(-39)
    if shot=='S':      # let it settle under him first
        for i in range(6000): d.xfrc_applied[m.body('deck').id,2]=-st.load(-39)*min(1,i/3000); mujoco.mj_step(m,d)
    else:
        for _ in range(3000): mujoco.mj_step(m,d)
    z0=None
    for f in range(-39,st.NS[shot]+6):
        O.append(np.r_[[np.r_[d.xpos[i],d.xquat[i]] for i in ids]])
        for k in range(n):
            force(f+k/n)
            if shot=='T' and f>=st.LIFT:
                if z0 is None: z0=d.xpos[c3].copy(); q0=d.xquat[c3].copy(); m.eq_data[0][:]=0; m.eq_data[0][3:10]=[0,0,0,1,0,0,0]; m.eq_data[0][10]=1; d.mocap_quat[0]=q0; d.eq_active[0]=1
                d.mocap_pos[0]=z0+[0,0,st.up(f+k/n)]
            mujoco.mj_step(m,d)
    O=np.array(O); w=os.path.join(os.environ['MB_V2_WORK'],'v4/ep134'); np.savez_compressed(f'{w}/bridge_{shot}.npz',O=O); i=39
    print(shot,O.shape,'crown height at frame 1, 60, 100',O[[0,40,99,139,174],3,2].round(4),'deck' if shot=='S' else '',O[[40,80,120,160],-1,2].round(4),'last frame: highest stick',O[-1,:,2].max().round(3))
for s in sys.argv[1:] or ['T','S']: run(s)
