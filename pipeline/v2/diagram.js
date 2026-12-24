// node diagram.js [frames list] -> diag/D_0001.png ... (30 fps)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const D=process.env.V2DIR||__dirname;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e);process.exit(1)});
await p.goto('file://'+path.join(__dirname,'diagram.html'));const L=k=>fs.readdirSync(D+'/cut').filter(f=>f.startsWith(k)).sort().map(f=>'data:image/png;base64,'+fs.readFileSync(D+'/cut/'+f).toString('base64'));
console.log('sprites',await p.evaluate(([a,c])=>init(a,c),[L('A'),L('C')]));fs.mkdirSync(D+'/diag',{recursive:true});const fr=process.argv[2]?process.argv[2].split(',').map(Number):[...Array(240).keys()].map(i=>i+1);
for(const f of fr){const u=await p.evaluate(t=>{draw(t);return c.toDataURL('image/png')},(f-1)/30);fs.writeFileSync(`${D}/diag/D_${String(f).padStart(4,'0')}.png`,Buffer.from(u.split(',')[1],'base64'))}await b.close()})()
