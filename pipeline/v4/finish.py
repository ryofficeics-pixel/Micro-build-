"""python finish.py episode_dir : ep.json -> mix, grade, captions, <=10 MB MP4, automatic checks. Hard rules: animation >=17 s + explainer >=20 s (>=37 s in all), <=10 MB, question in first 4 s, clean sound.
ep.json: dur, shots[[kind,dir,prefix,first,count]], vo[[t,text,[[caption,hot]..]]], steps[[t,gain,pan]], fx[[name,t,kwargs]], chords, out"""
import sys,json,subprocess,os,re,glob,numpy as np; from pathlib import Path; from PIL import Image,ImageDraw,ImageFont,ImageFilter
sys.path.insert(0,str(Path(__file__).parent)); from sound import *; from functools import lru_cache; from temporal import smooth
E=Path(sys.argv[1]).resolve(); import fcntl; LOCK=open(E/'finish.lock','w'); fcntl.flock(LOCK,fcntl.LOCK_EX); J=json.load(open(E/'ep.json')); D=J['dur']; NF=round(D*30); W,H=1080,1920; IX=json.load(open(E/'vo/index.json')); FR=[]
ZM={}      # shots with a standing camera: [.., [zoom from, zoom to, centre x, centre y]] = slow push-in with a slight hand drift
for kind,d,p,a,n,*z in J['shots']:
    if z and z[0]: ZM.update({len(FR)+i:(i/(n-1),i,*z[0]) for i in range(n)})
    FR+=[(kind,E/d/f'{p}_{a+i:04d}.png',i) for i in range(n)]
errs=[]; assert len(FR)==NF,(len(FR),NF)
story=sum(q[4] for q in J['shots'] if q[0]!='diagram')/30; expl=sum(q[4] for q in J['shots'] if q[0]=='diagram')/30
if story<17: errs.append(f'animation {story:.1f} s, needs 17')
if expl<20: errs.append(f'explainer {expl:.1f} s, needs 20')
if D<37: errs.append('shorter than 37 s')
if not any(t+IX[x][1]<=4.05 and '?' in x for t,x,_ in J['vo']): errs.append('no question finished in the first 4 s')
end=0; M=Mix(D); caps=[]
for t,x,ch in J['vo']:
    f,L=IX[x]; v=rd(E/'vo'/f); M.voice(t,v)
    if t<end+.05: errs.append(f'voice overlap at {t}: {x}')
    if t+L>D-.15: errs.append(f'voice runs past end: {x}')
    end=t+L; e=np.sqrt(fftconvolve(v**2,np.ones(1200)/1200,'same').clip(0)); wt=[len(c.strip('?.…,!'))+2 for c,_ in ch]; b=[0.]; acc=0
    for q in wt[:-1]: acc+=q; g=acc/sum(wt)*L; lo,hi=int(max(b[-1]+.12,g-.22)*SR),int(min(L,g+.22)*SR); b.append((lo+int(e[lo:hi].argmin()))/SR)
    b.append(L+.22); caps+=[[t+b[i],t+b[i+1],c,h] for i,(c,h) in enumerate(ch)]
for i in range(len(caps)-1): caps[i][1]=min(caps[i][1],caps[i+1][0])
for s in J.get('steps',[]): M.step(*s)
for n,t,k in J.get('fx',[]): getattr(M,n)(t,**k)
M.music(J['chords'],J.get('bar',2.)); M.render(E/'mix.wav'); errs+=qc(E/'mix.wav',E/'mix_bed.wav'); print([(round(a,2),round(b,2),c) for a,b,c,_ in caps]); print('ERRORS' if errs else 'pre-checks ok',errs)
if '--audio' in sys.argv or errs: sys.exit(bool(errs))
fp='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'; fp=fp if os.path.exists(fp) else '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; F=lambda s:ImageFont.truetype(fp,s); CC={}
def cap(txt,hot,s):
    if (txt,s) in CC: return CC[txt,s]
    z=118 if hot else 104
    while F(z).getlength(txt)>900: z-=4
    im=Image.new('RGBA',(W,260)); d=ImageDraw.Draw(im); sh=Image.new('RGBA',(W,260)); ImageDraw.Draw(sh).text((W/2,136),txt,font=F(z),fill=(0,0,0,200),anchor='mm',stroke_width=10,stroke_fill=(0,0,0,200)); sh=sh.filter(ImageFilter.GaussianBlur(12)); d.text((W/2,130),txt,font=F(z),fill=(255,200,40,255) if hot else (255,255,255,255),anchor='mm',stroke_width=7,stroke_fill=(20,14,8,255)); sh.alpha_composite(im)
    if s!=1: q=sh.resize((int(W*s),int(260*s)),Image.LANCZOS); o=Image.new('RGBA',(W,260)); o.paste(q,((W-q.width)//2,(260-q.height)//2)); sh=o
    CC[txt,s]=sh; return sh
yy,xx=np.mgrid[0:H,0:W]; vig=(1-.20*np.clip((((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.68))**2)-.35,0,1))[...,None].astype(np.float32); rng=np.random.default_rng(1); grain=[rng.normal(size=(H,W,1)).astype(np.float32)*.005 for _ in range(4)]
@lru_cache(24)
def raw(p): return np.asarray(Image.open(p).convert('RGB'))
def clean(p):
    """a rendered frame with the noise taken out, using the two frames before and after it in the same shot"""
    s,n=p.stem.rsplit('_',1); n=int(n); q=[p.with_name(f'{s}_{j:04d}.png') for j in range(n-2,n+3)]; q=[x for x in q if x==p or x.exists()]; return Image.fromarray(smooth([raw(x) for x in q],q.index(p)))
def frame(i):
    kind,p,k=FR[i]; im=Image.open(p).convert('RGB') if kind=='diagram' else clean(p)
    if kind=='diagram': a=np.asarray(im,np.float32)/255
    else:
        if i in ZM:
            u,j,z0,z1,cx,cy=ZM[i]; z=max(z0+(z1-z0)*u*u*(3-2*u),1.012); w_,h_=im.size; bw,bh=w_/z,h_/z; dx=1.6*np.sin(j*.11)+.9*np.sin(j*.27+1); dy=1.6*np.sin(j*.09+2)+.9*np.sin(j*.31); x=min(max(cx*w_-bw*cx+dx,0),w_-bw); y=min(max(cy*h_-bh*cy+dy,0),h_-bh); im=im.resize((W,H),Image.LANCZOS,box=(x,y,x+bw,y+bh)).filter(ImageFilter.UnsharpMask(1.6,55,2))
        else: im=im.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,55,2))
        a=np.asarray(im,np.float32)/255; g=np.clip(np.asarray(im.resize((W//8,H//8),Image.BOX),np.float32)/255-.62,0,1)*1.6
        gl=np.asarray(Image.fromarray((np.clip(g,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)).resize((W,H),Image.BICUBIC),np.float32)/255*np.array([1,.86,.66],np.float32); a=1-(1-a)*(1-.20*gl); l=a.mean(2,keepdims=True); a=l+(a-l)*1.10; a=a+np.array([-.012,-.002,.014],np.float32)*(1-l)**2+np.array([.016,.004,-.014],np.float32)*l**2; a=(a+.10*(a-.45)*(1-np.abs(2*a-1)))*vig
    a=a+grain[i%4]
    if k<6 and i and (kind=='diagram')!=(FR[i-1][0]=='diagram'): w=(k+1)/7; b=np.asarray(Image.open(FR[i-1-k][1]).convert('RGB').resize((W,H)),np.float32)/255; a=a*w+b*(1-w)
    fr=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)); t=i/30
    for c0,c1,tx,hot in caps:
        if c0<=t<c1: u=int((t-c0)*30); c=cap(tx,hot,(.82,1.07,1.03)[u] if u<3 else 1); fr.paste(c,(0,J.get('capy',{}).get(Path(p).stem.split('_')[0],1500)-130 if kind!='diagram' else 1370),c)      # CAPY in edit_spec.py: caption height of a shot where the usual place covers a face
    return fr.tobytes()
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor; out=E/J['out']; tmp=E/'master.mkv'; col='-colorspace bt709 -color_primaries bt709 -color_trc bt709'.split(); run=lambda *a:subprocess.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','ultrafast','-crf','6','-pix_fmt','yuv420p',*col,str(tmp)],stdin=subprocess.PIPE)
    with ThreadPoolExecutor(int(os.environ.get('TH',4))) as ex:
        for s in range(0,NF,16):
            for b in ex.map(frame,range(s,min(NF,s+16))): ff.stdin.write(b)
    ff.stdin.close(); assert ff.wait()==0
    br=int(9.6e6*8/D-200e3); br=f'{br}'; v=['-c:v','libx264','-preset','slow','-b:v',br,'-pix_fmt','yuv420p','-profile:v','high',*col,'-passlogfile',E/'x264']
    run('-i',tmp,*v,'-pass',1,'-an','-f','null','-'); run('-i',tmp,'-i',E/'mix.wav',*v,'-pass',2,'-af','loudnorm=I=-15:TP=-2:LRA=9,aresample=192000,alimiter=limit=0.72:attack=2:release=60:level=false,aresample=48000','-c:a','aac','-aac_coder','fast','-b:a','192k','-movflags','+faststart','-shortest',out); tmp.unlink()
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',str(out),'-vf','blackdetect=d=0.05,freezedetect=n=-60dB:d=0.4','-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr
    I=float(re.findall(r'I:\s+(-[\d.]+) LUFS',r)[-1]); pk=float(re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1]); mb=out.stat().st_size/1e6; bad=re.findall(r'(?:black_start|freeze_start)[^\n]*',r); pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height,nb_frames,duration','-of','json',str(out)],capture_output=True,text=True).stdout)['streams'][0]
    import clicks; cw,ct=clicks.worst(clicks.rd('-i',E/'mix.wav','-af',clicks.LEVEL),clicks.rd('-i',out)); bad=list(bad)+([f'click {cw:.2f} at {ct:.2f} s'] if cw>clicks.LIMIT else [])
    ok=float(pr['duration'])>=37 and int(pr['nb_frames'])==NF and 7<=mb<=10 and pk<=-1 and -17<I<-13.5 and not bad; print('PASS' if ok else 'FAIL',pr,f'{mb:.1f} MB, {I} LUFS, peak {pk} dB',bad); sys.exit(not ok)
