"""mbgpu.on(bpy): renders on the graphics card when MB_GPU=OPTIX or CUDA is set; without it nothing changes. Run by itself: prints the first kind that really renders (OPTIX, CUDA or CPU)"""
import os
def on(bpy,kind=None):
    k=kind or os.environ.get('MB_GPU','')
    if k not in('OPTIX','CUDA'): return False
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type=k; p.get_devices(); n=0
    for d in p.devices: d.use=d.type==k; n+=d.use
    if not n: raise RuntimeError(f'no {k} device')
    c=bpy.context.scene.cycles; c.device='GPU'
    if hasattr(c,'denoising_use_gpu'): c.denoising_use_gpu=True
    return True
if __name__=='__main__':
    import sys,subprocess
    if len(sys.argv)>1:
        import bpy; on(bpy,sys.argv[1]); s=bpy.context.scene; s.render.engine='CYCLES'; on(bpy,sys.argv[1]); s.cycles.samples=8; s.cycles.use_denoising=True; s.render.resolution_x=s.render.resolution_y=200; s.render.filepath='/tmp/mb_gpu_test.png'; bpy.ops.render.render(write_still=True)
        import numpy as np; from PIL import Image; a=np.asarray(Image.open('/tmp/mb_gpu_test.png').convert('L')).astype(float); sys.exit(0 if a.std()>3 else 1)
    for k in('OPTIX','CUDA'):
        r=subprocess.run([sys.executable,__file__,k],capture_output=True,text=True)
        if r.returncode==0: print(k); break
        print(k,'failed:',(r.stderr.strip().split('\n') or [''])[-1][:200],file=sys.stderr)
    else: print('CPU')
