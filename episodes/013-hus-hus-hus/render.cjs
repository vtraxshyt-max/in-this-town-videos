// node render.cjs outdir width t1,t2,...   |  node render.cjs outdir width range worker nworkers
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const [,,out,w,ts,wi,wn]=process.argv;fs.mkdirSync(out,{recursive:true});
const srv=http.createServer((q,r)=>{const u=new URL(q.url,'http://x');if(q.method=='POST'){const b=[];q.on('data',d=>b.push(d));q.on('end',()=>{const f=path.join(out,path.basename(u.pathname));fs.writeFileSync(f+'.tmp',Buffer.concat(b));fs.renameSync(f+'.tmp',f);r.end()});return}
 const f=path.join(__dirname,decodeURIComponent(u.pathname=='/'?'/index.html':u.pathname));if(!fs.existsSync(f)){r.statusCode=404;return r.end()}r.setHeader('content-type',{'.html':'text/html','.js':'text/javascript','.json':'application/json'}[path.extname(f)]||'application/octet-stream');fs.createReadStream(f).pipe(r)});
srv.listen(0,async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>{console.log('ERR',e.message,(e.stack||'').split('\n')[1]);process.exit(1)});p.on('console',m=>m.type()=='error'&&console.log(m.text(),m.location().url));
 await p.goto(`http://localhost:${srv.address().port}/?w=${w}`);await p.waitForFunction('window.ready',null,{timeout:40000});
 fs.writeFileSync(path.join(__dirname,'shots.json'),JSON.stringify(await p.evaluate('shotTimes')));
 let L;if(ts=='range'){const n=Math.round(await p.evaluate('dur')*30);L=[];for(let c=0;c*30<n;c++)if(c%wn==wi)for(let i=c*30;i<Math.min(n,c*30+30);i++)L.push([i/30,`f${String(i).padStart(5,'0')}.jpg`]);L=L.filter(x=>!fs.existsSync(path.join(out,x[1])))}
 else if(ts=='shots'){const s=await p.evaluate('shotTimes');const d=await p.evaluate('dur');L=[];s.forEach((a,i)=>{const e=s[i+1]||d-.3;for(const k of[.12,.85])L.push([a+(e-a)*k,`s${String(i).padStart(2,'0')}_${k==.12?'a':'b'}.jpg`])})}
 else L=ts.split(',').map((t,i)=>[+t,`t${String(i).padStart(3,'0')}.jpg`]);
 if(ts!='range'&&wn)L=L.filter((_,i)=>i%wn==wi);const t0=Date.now();for(const[t,n]of L)await p.evaluate(async([t,n])=>{const b=await grab(t);await fetch('/'+n,{method:'POST',body:b})},[t,n]);
 console.log(L.length,'frames',(Date.now()-t0)/1000/L.length,'s/frame');await b.close();srv.close()});
