"""Finish MICRO BUILD v2 ep 1: sound design + mix, grade, captions, encode."""
import os,sys; W=os.environ['MB_V2_WORK']+'/'; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(os.path.dirname(H),'v2')]
import json,subprocess,glob,math,sys,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve; from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=W+'v3/'; SR=48000; D=16.0; DG=8.0; N=int(D*SR); rng=np.random.default_rng(3)
CUT1,CUT2=72/30,132/30
VO=[(0.18,'0t.wav',[("COULD ONE",0),("SHEET OF PAPER",1),("HOLD YOU?",0)]),(2.55,'1t.wav',[("FLAT?",0),("NOT A CHANCE.",1)]),(4.62,'10t.wav',[("BUT FOLD IT…",0),("AND IT'S",0),("6,000×",1),("STIFFER.",1)]),
 (8.12,'11t.wav',[("FLAT PAPER",0),("IS THIN,",0),("SO IT BENDS.",1)]),(10.6,'12t.wav',[("FOLDED, IT STANDS",0),("80× TALLER.",1)]),(13.0,'13t.wav',[("AND STIFFNESS",0),("GROWS WITH HEIGHT,",0),("SQUARED.",1)])]
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x); lp=lambda x,f:sosfilt(butter(2,f,'low',fs=SR,output='sos'),x); hp=lambda x,f:sosfilt(butter(2,f,'high',fs=SR,output='sos'),x)
def rd(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
def add(b,t,x,g=1.,pan=0.):
    i=int(t*SR); n=min(len(x),N-i)
    if n>0: b[i:i+n,0]+=x[:n]*g*math.cos((pan+1)*math.pi/4)*1.41; b[i:i+n,1]+=x[:n]*g*math.sin((pan+1)*math.pi/4)*1.41
def crackle(d,rate,seed):
    r=np.random.default_rng(seed); n=int(d*SR); x=np.zeros(n)
    for i in np.where(r.uniform(size=n)<rate/SR)[0]: k=min(n-i,int(r.uniform(.001,.006)*SR)); x[i:i+k]+=r.normal(size=k)*np.exp(-np.linspace(0,6,k))*r.uniform(.2,1)
    return bp(x,900,7000)
sfx=np.zeros((N,2)); vo=np.zeros((N,2)); mus=np.zeros((N,2)); caps=[]
for t,who in json.load(open(S+'steps.json')):
    n=int(.13*SR); e=np.exp(-np.arange(n)/SR*45); A=t<CUT1; dist=1 if A else max(.25,1-(t-CUT2)/3.6)
    x=lp(rng.normal(size=n),260 if A else 700)*e*2.2+bp(rng.normal(size=n),1500,6000)*np.exp(-np.arange(n)/SR*90)*.35+np.sin(2*np.pi*(95 if A else 190)*np.arange(n)/SR)*e*.35
    add(sfx,t,x,.42*dist,-.15 if who=='Bob' else .2)
    if A: add(sfx,t+.02,crackle(.45,260,int(t*100))*np.exp(-np.linspace(0,4,int(.45*SR))),.5)
def creak(d,f0,f1):
    n=int(d*SR); t=np.arange(n)/SR; f=np.linspace(f0,f1,n)*(1+.03*np.sin(2*np.pi*3.1*t)); g=(np.sin(2*np.pi*np.cumsum(f)/SR)>.93).astype(float); return bp(g+rng.normal(size=n)*.03,350,2600)*np.sin(np.pi*np.linspace(0,1,n))**.7
add(sfx,.7,creak(.8,42,30),.22,.2); add(sfx,1.6,creak(.75,48,24),.34,-.2)
for i,t in enumerate((4.28,4.36,4.45,4.55)): n=int(.09*SR); add(sfx,t,(bp(rng.normal(size=n),1200,9000)*np.exp(-np.linspace(0,7,n)))+crackle(.09,900,i)*.6,.38,(-.4,.3,-.2,.4)[i])   # paper being pleated on the cut
air=np.stack([lp(rng.normal(size=N),420),lp(rng.normal(size=N),420)],1)*.05; sfx+=air
n=int(.55*SR); w=hp(rng.normal(size=n),500)*np.sin(np.pi*np.linspace(0,1,n))**2; add(sfx,CUT1-.4,w,.05)
n=int(3.3*SR); w=lp(rng.normal(size=n),900)*np.sin(np.pi*np.linspace(0,1,n)); add(sfx,4.6,w,.10)
# music: suspended plucked pulse -> warm open chord at the fold
mid=lambda k:440*2**((k-69)/12)
def tone(f,d,a=.01,r=1.2,h=(1,.35,.12,.05)):
    t=np.arange(int(d*SR))/SR; return sum(g*np.sin(2*np.pi*f*(i+1)*t*(1+.0006*i)) for i,g in enumerate(h))*np.minimum(1,t/a)*np.exp(-t*r)*np.minimum(1,(d-t)/.08)
for i,k in enumerate((62,69,74,69,66,69,74,78, 59,66,71,66,62,66,71,74, 55,62,67,71,74,71,67,62, 57,64,69,73,76,73,81,78)): add(mus,DG+i*.25,tone(mid(k+(12 if i%4==2 else 0)),.9,.003,5,(1,.3,.25,.05)),.085,math.sin(i*1.3)*.5)
for t,ch in((0,(50,57,66)),(2,(47,54,62)),(4,(43,50,59)),(6,(45,52,61))):
    for q,k in enumerate(ch): add(mus,DG+t,tone(mid(k),2.1,.12,.5,(1,.4,.2)),.06,(-.4,0,.4)[q])
def boing(f0,f1,d): m=int(d*SR); u=np.arange(m)/SR; return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-u*9))/SR)*np.exp(-u*6)
add(sfx,DG+.2,boing(420,150,.6),.22); add(sfx,DG+1.02,boing(500,900,.18),.16,.4)
for i in range(8): add(sfx,DG+2.8+i*.14,crackle(.08,1100,50+i)+bp(rng.normal(size=int(.08*SR)),1500,8000)*np.exp(-np.linspace(0,7,int(.08*SR)))*.5,.30,(-.4,.4)[i%2])
add(sfx,DG+5.15,boing(300,620,.2),.18); add(sfx,DG+5.75,boing(300,880,.35),.22); add(sfx,DG+6.35,tone(mid(86),1.2,.002,3.5),.12)
for i in range(18): add(mus,i*.25,tone(mid((50,57,62,57)[i%4]),.6,.004,7),.10+.03*(i%4==0),(-.3,.3)[i%2])
for k in(38,45): add(mus,0,tone(mid(k),4.5,.8,.15,(1,.5,.2)),.09)
add(mus,CUT1,tone(mid(33),1.9,.01,1.6),.20)
for j,(t,ch) in enumerate(((CUT2,(38,50,57,62,66,69)),(CUT2+1.8,(43,50,59,62,67,71)))):
    for q,k in enumerate(ch): add(mus,t,tone(mid(k),3.4 if j==0 else 1.8,.22,.35,(1,.45,.22,.1)),.052,(-.5,.5)[q%2]*.8)
for i,k in enumerate((74,78,81,86,81,78,81,86,90,86,83,79,83,86)): add(mus,CUT2+.02+i*.25,tone(mid(k),1.1,.003,4.2,(1,.25,.3,.05)),.065,math.sin(i)*.6)
n=int(1.4*SR); t_=np.arange(n)/SR; add(mus,CUT2,np.sin(2*np.pi*np.cumsum(38+50*np.exp(-t_*9))/SR)*np.exp(-t_*3.2),.55)
ir=rng.normal(size=(int(1.3*SR),2))*np.exp(-np.arange(int(1.3*SR))/SR*4.5)[:,None]; ir/=np.sqrt((ir**2).sum(0)); wet=np.stack([fftconvolve(mus[:,c]+.35*sfx[:,c],ir[:,c])[:N] for c in(0,1)],1); 
for t,f,ch in VO:
    x=hp(rd(S+'../v2/vo/'+f),75); x=x/np.abs(x).max()*.72; add(vo,t,x,1/1.0); tot=sum(len(c[0].strip('?.…'))+2 for c in ch); q=t
    # chunk boundaries snapped to the quietest instant near the proportional position
    env=np.sqrt(np.convolve(x**2,np.ones(1200)/1200,'same')); L=len(x)/SR; acc=0; b=[0.]
    for c in ch[:-1]:
        acc+=len(c[0].strip('?.…'))+2; g=acc/tot*L; lo,hi=int(max(0,g-.22)*SR),int(min(L,g+.22)*SR); b.append((lo+int(env[lo:hi].argmin()))/SR)
    b.append(L+.22); caps+=[(t+b[i],t+b[i+1],c[0],c[1]) for i,c in enumerate(ch)]
caps=[(a,min(b,DG) if a<DG else b,c,h) for a,b,c,h in caps]
ve=np.convolve(np.abs(vo).sum(1),np.ones(4800)/4800,'same'); duck=1-.55*np.clip(ve/.12,0,1); mix=vo+(mus*.95+wet*.28)*duck[:,None]+sfx*(.55+.45*duck[:,None])
fo=int(.25*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]**.7; mix[:200]*=np.linspace(0,1,200)[:,None]; mix=np.tanh(mix*1.05)/1.05; mix/=max(1,np.abs(mix).max()/.95)
w=wave.open(S+'mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes()); w.close(); print('captions',[(round(a,2),round(b,2),c) for a,b,c,_ in caps])
if '--audio' in sys.argv: sys.exit()
W,H=1080,1920; F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf' if glob.glob('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf') else '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',s)
def cap(txt,hot,s):
    size=118 if hot else 104; f=F(size)
    while f.getlength(txt)>900: size-=4; f=F(size)
    im=Image.new('RGBA',(W,260),(0,0,0,0)); d=ImageDraw.Draw(im); sh=Image.new('RGBA',(W,260),(0,0,0,0)); ImageDraw.Draw(sh).text((W/2,136),txt,font=f,fill=(0,0,0,200),anchor='mm',stroke_width=10,stroke_fill=(0,0,0,200)); sh=sh.filter(ImageFilter.GaussianBlur(12)); d.text((W/2,130),txt,font=f,fill=(255,200,40,255) if hot else (255,255,255,255),anchor='mm',stroke_width=7,stroke_fill=(20,14,8,255)); sh.alpha_composite(im)
    if s!=1: q=sh.resize((int(W*s),int(260*s)),Image.LANCZOS); o=Image.new('RGBA',(W,260),(0,0,0,0)); o.paste(q,((W-q.width)//2,(260-q.height)//2)); return o
    return sh
yy,xx=np.mgrid[0:H,0:W]; vig=(1-.20*np.clip((((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.68))**2)-.35,0,1))[...,None].astype(np.float32); grain=[rng.normal(size=(H,W,1)).astype(np.float32)*.010 for _ in range(6)]
fd=sys.argv[1] if len(sys.argv)>1 else 'final'; out=sys.argv[2] if len(sys.argv)>2 else 'ep.mp4'
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',S+'mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000,aresample=192000,alimiter=limit=0.74:attack=2:release=60:level=false,aresample=48000','-ar','48000','-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-profile:v','high','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',S+out],stdin=subprocess.PIPE)
for i in range(480):
    sh,f=('A',i+1) if i<72 else ('B',i-71) if i<132 else ('C',i-131) if i<240 else ('D',i-239)
    dg=sh=='D'
    im=Image.open(S+f'{"diag" if dg else fd}/{sh}_{f:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,55,2)); a=np.asarray(im,np.float32)/255
    if dg: im=Image.open(S+f'diag/{sh}_{f:04d}.png').convert('RGB'); a=np.asarray(im,np.float32)/255
    sm=im.resize((W//8,H//8),Image.BOX); g=np.asarray(sm,np.float32)/255; g=np.clip(g-.62,0,1)*1.6; gl=Image.fromarray((np.clip(g,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)).resize((W,H),Image.BICUBIC); gl=np.asarray(gl,np.float32)/255*np.array([1,.86,.66],np.float32)
    a=1-(1-a)*(1-.20*gl); l=a.mean(2,keepdims=True); a=l+(a-l)*1.10; a=a+np.array([-.012,-.002,.014],np.float32)*(1-l)**2+np.array([.016,.004,-.014],np.float32)*l**2; a=a+.10*(a-.45)*(1-np.abs(2*a-1)); a=a*vig+grain[i%6]
    if dg:
        a=np.asarray(im,np.float32)/255+grain[i%6]*.5; w_=min(1,(i-239)/6)
        if w_<1: a=a*w_+last*(1-w_)
    else: last=a
    fr=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)); t=i/30
    for c0,c1,tx,hot in caps:
        if c0<=t<c1: u=(t-c0)*30; s=(.82,1.07,1.03)[int(u)] if u<3 else 1; c=cap(tx,hot,s); fr.paste(c,(0,1370),c)
    ff.stdin.write(fr.tobytes())
ff.stdin.close(); print('ff',ff.wait())
