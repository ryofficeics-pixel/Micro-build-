import importlib.util, pathlib, numpy as np
s=importlib.util.spec_from_file_location('unwrap',pathlib.Path(__file__).parents[1]/'pipeline/v4/unwrap.py'); u=importlib.util.module_from_spec(s); s.loader.exec_module(u)
def test_angles_run_on():
    a=np.linspace(0,40,200); w=(a+np.pi)%(2*np.pi)-np.pi; assert np.allclose(u.steps(w),a)
def test_quaternion_sign():
    a=np.linspace(0,30,200); q=np.stack([np.cos(a/2),0*a,0*a,np.sin(a/2)],1); r=np.random.RandomState(1).choice([-1,1],200); r[0]=1; assert np.allclose(u.signs(q*r[:,None]),q)
