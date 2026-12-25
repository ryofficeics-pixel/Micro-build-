// shared drawing kit for v4 explainers: page defines DUR and draw(seconds)
const X=c.getContext('2d'),INK='#1d2b3a',RED='#d8432f',BLUE='#2f7fb7',GRN='#2f8a4a',YEL='#f0a010';let IMG={A:[],C:[]};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),S=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},back=(a,b,t)=>{t=cl((t-a)/(b-a));let s=1.6;return 1+(s+1)*(t-1)**3+s*(t-1)**2};
const F=(s,w=900)=>`${w} ${s}px "Inter Display", Inter, sans-serif`;
function txt(s,x,y,size,col=INK,al='center',a=1,w=900){X.save();X.globalAlpha*=a;X.font=F(size,w);X.fillStyle=col;X.textAlign=al;X.textBaseline='middle';X.fillText(s,x,y);X.restore()}
function pop(s,x,y,size,col,k,al='center'){if(k<=0)return;X.save();X.translate(x,y);X.scale(k,k);X.globalAlpha*=cl(k*1.4);txt(s,0,0,size,col,al);X.restore()}
function arrow(x0,y0,x1,y1,col,w=10,a=1){let d=Math.hypot(x1-x0,y1-y0);if(d<6)return;X.save();X.globalAlpha*=a;X.strokeStyle=X.fillStyle=col;X.lineWidth=w;X.lineCap='butt';let q=Math.atan2(y1-y0,x1-x0),h=Math.min(d,w*2.6);X.beginPath();X.moveTo(x0,y0);X.lineTo(x1-Math.cos(q)*h*.9,y1-Math.sin(q)*h*.9);X.stroke();X.translate(x1,y1);X.rotate(q);X.beginPath();X.moveTo(0,0);X.lineTo(-h,-h*.62);X.lineTo(-h,h*.62);X.fill();X.restore()}
function bg(t){X.fillStyle='#f3ecdf';X.fillRect(0,0,1080,1920);X.lineWidth=1.5;for(let i=0;i<=1920/45;i++){X.strokeStyle=i%4?'rgba(47,127,183,.13)':'rgba(47,127,183,.27)';X.beginPath();X.moveTo(0,i*45+15);X.lineTo(1080,i*45+15);X.stroke();if(i<=24){X.beginPath();X.moveTo(i*45,0);X.lineTo(i*45,1920);X.stroke()}}
 let g=X.createRadialGradient(540,800,500,540,900,1250);g.addColorStop(0,'rgba(120,80,30,0)');g.addColorStop(1,'rgba(120,80,30,.28)');X.fillStyle=g;X.fillRect(0,0,1080,1920)}
function book(x,y,w,h,col){X.save();X.shadowColor='rgba(60,35,10,.35)';X.shadowBlur=24;X.shadowOffsetY=12;let n=3;for(let i=0;i<n;i++){let hh=h/n;X.fillStyle=col[i];X.beginPath();X.roundRect(x+(i%2?10:0)*(x<500?-1:1),y+i*hh,w,hh-5,8);X.fill();X.shadowColor='transparent';X.fillStyle='rgba(255,250,235,.88)';X.fillRect(x+(i%2?10:0)*(x<500?-1:1)+(x<500?w-34:6),y+i*hh+8,28,hh-21)}X.restore()}
const books=y=>{book(-70,y,300,230,['#5b3f7a','#a33a34','#33526e']);book(850,y,300,230,['#22252b','#2f6a63','#8a5a2c'])};
function img(k,i,x,y,s){let L=IMG[k],m=L[((i%L.length)+L.length)%L.length],w=m.width*s,h=m.height*s;X.drawImage(m,x-w/2,y-h*.955,w,h)}
function head(s,k){X.save();X.globalAlpha=cl(k);X.font=F(58);txt(s,540,205+(1-k)*30,Math.min(58,58*960/X.measureText(s).width),INK);X.restore()}
const load=u=>new Promise((r,j)=>{let i=new Image;i.onload=()=>r(i);i.onerror=j;i.src=u});
async function init(A,C){await document.fonts.load(F(60));IMG.A=await Promise.all(A.map(load));IMG.C=await Promise.all(C.map(load));return IMG.A.length+IMG.C.length}

const sec=(R,a,b,f)=>{let o=S(a,a+.3,R)*(1-(b?S(b-.25,b+.05,R):0));if(o>0){X.save();X.globalAlpha=o;{let z=1+.012*(R-a);X.translate(540,800);X.scale(z,z);X.translate(-540,-800)}f(o);X.restore()}};
const line=(P,col,w,close)=>{X.strokeStyle=col;X.lineWidth=w;X.lineJoin=X.lineCap='round';X.beginPath();P.forEach((v,i)=>i?X.lineTo(...v):X.moveTo(...v));if(close)X.closePath();X.stroke()};
// one drawing per narration line: page loads secs.js (T, DUR), then draw=R=>{bg(R);play(R,[(r,d,k)=>..])}; r seconds into the section, d its length, k(a,b) = smooth ramp between shares a..b of the section
const play=(R,L)=>L.forEach((f,i)=>{let a=T[i],b=i+1<T.length?T[i+1]:0,d=(b||DUR)-a;sec(R,i?a:-.3,b?b+.05:0,()=>f(R-a,d,(p,q)=>S(p*d,q*d,R-a)))});
const rect=(x,y,w,h,col,r=14,st,lw=6)=>{X.fillStyle=col;X.beginPath();X.roundRect(x,y,w,h,r);if(col)X.fill();if(st){X.strokeStyle=st;X.lineWidth=lw;X.stroke()}};
const disc=(x,y,r,col,st,lw=6)=>{X.beginPath();X.arc(x,y,r,0,7);if(col){X.fillStyle=col;X.fill()}if(st){X.strokeStyle=st;X.lineWidth=lw;X.stroke()}};
const poly=(P,col,st,lw=6)=>{X.beginPath();P.forEach((v,i)=>i?X.lineTo(...v):X.moveTo(...v));X.closePath();if(col){X.fillStyle=col;X.fill()}if(st){X.strokeStyle=st;X.lineWidth=lw;X.lineJoin='round';X.stroke()}};
const al=(a,f)=>{if(a<=0)return;X.save();X.globalAlpha*=Math.min(1,a);f();X.restore()};
const at=(x,y,f,s=1,r=0)=>{X.save();X.translate(x,y);X.rotate(r);X.scale(s,s);f();X.restore()};
const dash=(P,col,w=5,d=16)=>{X.save();X.setLineDash([d,d]);line(P,col,w);X.restore()};
const chg=(x,y,s,r=20,a=1)=>al(a,()=>{disc(x,y,r,s>0?RED:BLUE);X.strokeStyle='#fff';X.lineWidth=r*.28;X.lineCap='round';X.beginPath();X.moveTo(x-r*.5,y);X.lineTo(x+r*.5,y);if(s>0){X.moveTo(x,y-r*.5);X.lineTo(x,y+r*.5)}X.stroke()});
const table=(y=1000,x=40,w=1000)=>rect(x,y,w,22,'#8a5a36',6);
