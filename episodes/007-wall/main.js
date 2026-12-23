import {THREE,box,cyl,ball,grp,tex,plane,mat,glow,clamp,lerp,ss,pop} from './lib.js';
import {town,Kid,bigFace,giantHand,RW,HW} from './world.js';import {Chicken} from './props.js';import {story,POPS} from './story.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||1080),H=W*16/9;
const TM=await (await fetch('timing.json')).json();
for(const[n,u]of[['Fred','fredoka/files/fredoka-latin-700-normal'],['Mont','montserrat/files/montserrat-latin-900-normal']]){const f=new FontFace(n,`url(node_modules/@fontsource/${u}.woff2)`);await f.load();document.fonts.add(f)}
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.NoToneMapping;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g2=cv.getContext('2d');const lo=document.createElement('canvas');lo.width=W/6|0;lo.height=H/6|0;const gl=lo.getContext('2d');
const cam=new THREE.PerspectiveCamera(70,9/16,.3,2000);let sc,shake=0,now=0;
const C=(p,t,f=70,reach=60)=>{cam.position.set(p[0]+Math.sin(now*83)*shake,p[1]+Math.sin(now*97+1)*shake,p[2]);cam.up.set(0,1,0);cam.fov=f;cam.lookAt(...t);cam.updateProjectionMatrix();const o=sc.sunOff.map(v=>v*Math.max(1,reach/90));sc.sun.shadow.camera.far=420*Math.max(1,reach/90);sc.sun.shadow.camera.updateProjectionMatrix();sc.sun.target.position.set(...t);sc.sun.position.set(t[0]+o[0],t[1]+o[1],t[2]+o[2]);sc.reach(reach)};
const mix=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
const CH=TM.ch.map(c=>({s:c.w.map(w=>w[0]).join(' '),a:c.w[0][1],e:c.w.at(-1)[2],w:c.w}));const WD=TM.ch.flatMap(c=>c.w);
const at=s=>{const c=CH.find(c=>c.s.includes(s));if(!c)throw Error('no '+s);return c.a};const wat=(s,k)=>CH.find(c=>c.s.includes(s)).w.at(k)[1];
const S=town();S.fogD=[160,900];
const NAT={skin:'#f1c49b',hair:'messy',hairC:'#5a3018',iris:'#8a4a1c'};
const milo=new Kid(S,3,{...NAT,shirt:'#2f7de8',print:'bolt',b:'#ffd23e',pants:'#26365f',short:true,shoe:'#e8442e'});
const kev=new Chicken(S,'none','#fff',.8);
const SK=['#f1c49b','#d99a6c','#8a5534','#5f3a22','#ffd9b8'],HR=['swoop','short','pony','long','spiky','afro','messy','buns'],PRN=['hoodie','overalls','stripes','suit','flannel','jersey','star'];
const ppl=Array.from({length:16},(_,i)=>new Kid(S,40+i,{skin:SK[i%5],hair:HR[i%8],hairC:['#3a2115','#1b1310','#b0522a','#f0d060','#7a3a1c'][(i*2)%5],print:PRN[i%7],iris:['#5a3010','#2f6fb8','#3a8a4a'][i%3]}));
const gary=new Kid(S,9,{skin:'#ffcfa6',hair:'messy',hairC:'#c4622a',iris:'#3a8f5a',freck:1,print:'stripes',shirt:'#f0a030',b:'#ffffff',pants:'#2d4fb8'});gary.o.scale=54;const warm=new THREE.PointLight('#ffb35a',0,0,0);warm.position.set(0,20,-60);S.add(warm);
const hands=[-1,1].map(k=>giantHand(S,'#ffcfa6',k));
const sg=grp(S,0,0,-RW+14,0);cyl(sg,.35,.35,7,'#7a4a2b',-3.4,3.5,0,10);cyl(sg,.35,.35,7,'#7a4a2b',3.4,3.5,0,10);box(sg,9,5,.5,'#c98a4a',0,6.6,0,.1);plane(sg,8.4,4.4,tex(840,440,g=>{g.fillStyle='#fff4dc';g.fillRect(0,0,840,440);g.textAlign='center';g.textBaseline='middle';g.fillStyle='#1c2a55';g.font='700 88px Fred';g.fillText('WHO BUILT THIS?',420,120);g.fillStyle='#e8442e';g.font='700 210px Fred';g.fillText('? ? ?',420,300)}),0,6.6,.3,{lit:1,solid:1});
const birds=Array.from({length:7},(_,i)=>{const g=grp(S);const w=[-1,1].map(k=>{const q=grp(g);const m=box(q,2.6,.16,1,'#ffffff',k*1.3,0,0,.05);m.castShadow=false;return q});box(g,.7,.5,2,'#fff',0,0,0,.2);g.w=w;return g});
const bg=(t,n)=>{S.night(n);S.sunG.position.set(0,265,-330);S.halo.scale.setScalar(230);for(const o of[milo,kev,...ppl,gary])o.root.visible=false;hands.forEach(h=>h.visible=false);birds.forEach((b,i)=>{b.visible=!n;const a=t*.35+i*.5;b.position.set(Math.cos(a)*(40+i*3),62+i*1.5,-30+Math.sin(a)*(40+i*3));b.rotation.y=-a;b.w.forEach((w,k)=>w.rotation.z=(k?1:-1)*.5*Math.sin(t*9+i))});S.clouds.forEach((c,i)=>{c.position.x+=0});sg.visible=true;warm.intensity=0;S.clock(7+clamp((t-7.8)/.9)*1)};
const on=(c,...a)=>{c.root.visible=true;return c.at(...a)};
const clk=wat('It goes click',-1),lookT=at('something looks'),gT=at('We call him');
const walkers=(t,L)=>L.forEach(([i,x,z,v,ry])=>{const c=on(ppl[i],x,z+t*v,ry??(v>0?0:Math.PI));if(v)c.walk(t+i*.3,7,.6);else c.idle(t,i);c.face((t+i*.7)%3<.12?'blink':'neutral',Math.sin(t*.8+i)*.6)});
const FAR=[[0,-3,20,1.8],[1,2.6,12,-1.8],[2,-1,34,2],[3,4,44,-1.6],[4,-4.4,52,1.7],[5,1.4,62,-2],[6,-2.4,74,1.8],[7,3.4,84,-1.7]];
const shots=[
/* over the roofs: the town, then the wall behind it */
[0,t=>{bg(t,0);walkers(t,FAR);const k=ss(0,3.0,t);C(mix([3,30,118],[-1,92,132],k),mix([0,20,20],[0,24,-60],k),72,170)}],
/* foot of the wall, tilt up */
[at("It's two hundred")-.12,t=>{bg(t,0);const q=t-at("It's two hundred"),z=-RW+13;sg.visible=false;on(milo,-1.6,z,Math.PI-.15).idle(t);milo.head.rotation.x=-.45*ss(.1,.8,q);milo.arms(0,0);const c=on(kev,2.2,0,z+.6,Math.PI+.2).idle(t);c.hd.rotation.x=-.35;C(mix([.3,2.2,z+11],[.3,1.3,z+15],ss(0,2.6,q)),mix([0,5,z],[0,21,-RW],ss(.15,1.9,q)),mix([66],[100],ss(.15,1.9,q))[0],60)}],
/* nobody knows */
[at('Nobody remembers')-.12,t=>{bg(t,0);const q=t-at('Nobody remembers'),z=-RW+22;const w=wat('Nobody remembers',-2);[[8,-3.1,.35],[9,3.1,-.3]].forEach(([i,x,r],j)=>{const c=on(ppl[i],x,z,r).idle(t,j);const k=pop(w-.15+j*.12,t,.25);c.arms([-.5*k,0,1.05*k],[-.5*k,0,1.05*k]);c.body.position.y+=.18*k;c.face(k>.5?'flat':'neutral',j?-.8:.8)});C(mix([-1,4.8,z+15.5],[.4,5.1,z+13],ss(0,1.8,q)),[0,4.7,z-4],60,50)}],
/* the clock */
[at('Every night,')-.12,t=>{bg(t,0);const q=t-at('Every night,');S.sunG.position.set(-95,150,-330);C(mix([5,20,30],[3,31,19.5],ss(0,1.9,q)),mix([0,34,0],[0,35.5,0],ss(0,1.9,q)),mix([66],[58],ss(0,1.9,q))[0],60)}],
/* sun off: click */
[at('the sun turns off')-.12,t=>{const off=t>=clk+.06;bg(t,off?1:0);const Z=92;S.sunG.position.set(6,150,-330);const L=[[0,-3.4,Z,.2],[1,3.4,Z-1,-.2],[2,-6,Z-7,0],[3,5.6,Z-8,-.2],[4,-3.8,Z-13,.2],[10,3.2,Z-15,0],[11,.4,Z-22,0]];L.forEach(([i,x,z,r],j)=>{const c=on(ppl[i],x,z,r+Math.PI*(j<2?0:1)).idle(t,i);if(j<2){c.head.rotation.x=off?0:-.25;c.look({ly:off?0:-.7,lx:off?(j?-.7:.7):0,lid:(t>clk+.45&&t<clk+.57)?1:0,mouth:off?'flat':'smile',brow:off?0:.5})}else c.head.rotation.x=-.3});if(t>clk+.06&&t<clk+.2)shake=.05;C(mix([.4,3.0,Z+13],[.2,3.6,Z+10.5],ss(0,2.9,t-at('the sun turns off'))),[0,9.2,Z-10],76,60)}],
/* he looks over the wall */
[at('And then,')-.12,t=>{bg(t,1);const q=t-at('And then,'),z0=-RW-4;hands.forEach((h,j)=>{const a=at('And then,')+.12+j*.42,k=ss(a,a+.28,t);h.visible=k>0;h.position.set((j?1:-1)*56,HW-16+18*k,-RW+8);h.f.forEach((f,i)=>f.rotation.x=-.9*(1-ss(a+.1+i*.05,a+.3+i*.05,t)))});const r=ss(lookT-.1,lookT+1.15,t);S.sunG.position.set(150,150,-330);warm.intensity=1.5;on(gary,0,z0-76,0,lerp(-270,-152,r));gary.look({ly:.75,lx:.5*Math.sin(t*1.6),mouth:'smile',brow:.5});gary.head.rotation.x=.12;const a=at('And then,')+.4;shake=(t>a-.02&&t<a+.2)||(t>a+.4&&t<a+.62)?.5:0;const Z=-30;[[0,-3,Z],[1,2.6,Z-2],[2,-5.4,Z-5],[3,5,Z-8]].forEach(([i,x,y])=>{const c=on(ppl[i],x,y,Math.PI).idle(t,i);c.head.rotation.x=-.3;c.arms([-.2,0,.4],[-.2,0,.4])});C(mix([1.5,4.2,-14],[1,3.6,-19],ss(0,2.6,q)),[0,lerp(38,48,r),-RW],84,70)}],
/* Gary */
[gT-.12,t=>{bg(t,1);const q=t-gT;hands.forEach((h,j)=>{h.visible=true;h.position.set((j?1:-1)*58,HW+2,-RW+8)});S.sunG.position.set(200,200,-330);warm.intensity=1.7;on(gary,0,-RW-80,0,-126);const bl=q>1.02&&q<1.16;gary.head.rotation.z=.16*ss(.3,.9,q);gary.head.rotation.x=.1;gary.look({ly:.55,lx:0,lid:bl?1:0,mouth:q>.42?'grin':'smile',brow:1});if(q>.55)hands[1].f.forEach((f,i)=>f.rotation.x=-.45*Math.max(0,Math.sin((t-i*.05)*9)));C(mix([0,72,-8],[0,80,-38],ss(0,1.6,q)),[0,104,-RW-60],70,90)}],
];
S.ambient=k=>{};
{const hemi=S.children.find(o=>o.isHemisphereLight);S.ambient=k=>{if(!k)return;hemi.color.set(k==2?'#c9c4ff':'#fff3df');hemi.groundColor.set(k==2?'#8a6a5a':'#d9a878');hemi.intensity=k==2?2.0:1.8;S.sun.color.set(k==2?'#ffc98a':'#fff0d0');S.sun.intensity=k==2?1.5:2.3};
 const N=S.night;let mode='';S.night2=()=>{S.dome.material.map=S.T.n};S.force=()=>{S.nk=-1}}
const st=story({S,C,mix,at,wat,bg,on,milo,kev,ppl,gary,hands,cam,warm,sg,birds,shake:v=>{shake=v}});
const early=shots.length;for(const x of shots){const f=x[1];x[1]=t=>{st.reset();f(t)}}shots.push(...st.shots);
const PP=POPS(at,wat);
function pops(t){for(const[a,d,s,x,y,z,c]of PP){const u=t-a;if(u<0||u>d)continue;const k=pop(a,t,.22)*W*z;g2.save();g2.translate(W*x,H*y);g2.rotate(-.05);g2.font=`900 ${k}px Mont`;g2.textAlign='center';g2.textBaseline='middle';g2.lineJoin='round';g2.lineWidth=k*.24;g2.strokeStyle='#0a0a0a';g2.strokeText(s,0,k*.04);g2.fillStyle=c;g2.fillText(s,0,0);g2.restore()}}
/* one yellow word at a time */
function captions(t){let i=-1;for(let k=0;k<WD.length;k++)if(t>=WD[k][1]-.03)i=k;if(i<0||t>WD[i][2]+.45)return;const w=WD[i][0].toLowerCase().replace(/[.,!?"]/g,''),a=WD[i][1]-.03,k=lerp(.55,1,clamp((t-a)/.1)),z=W*.105*k;g2.font=`700 ${z}px Fred`;g2.textAlign='center';g2.textBaseline='middle';g2.lineJoin='round';const x=W/2,y=H*.665;g2.lineWidth=z*.24;g2.strokeStyle='#0a0a0a';g2.strokeText(w,x,y+z*.05);g2.lineWidth=z*.2;g2.strokeText(w,x,y);g2.fillStyle='#ffee2e';g2.fillText(w,x,y)}
window.shotTimes=shots.map(s=>s[0]);window.dur=+(Q.get('dur')||92.2);
window.draw=t=>{let s=shots[0];for(const x of shots)if(t>=x[0]-1e-4)s=x;sc=S;shake=0;now=t;s[1](t);R.render(sc,cam);
 g2.globalCompositeOperation='source-over';g2.globalAlpha=1;g2.filter=S.nk?'saturate(1.15) brightness(1.08)':'saturate(1.14) contrast(1.05)';g2.drawImage(R.domElement,0,0);g2.filter='none';gl.filter='brightness(.72) contrast(2.1) blur(5px)';gl.drawImage(R.domElement,0,0,lo.width,lo.height);gl.filter='none';g2.globalCompositeOperation='screen';g2.globalAlpha=S.nk?.6:.3;g2.imageSmoothingQuality='high';g2.drawImage(lo,0,0,W,H);g2.globalCompositeOperation='source-over';g2.globalAlpha=1;captions(t);pops(t)};
window.grab=async(t,q=.95)=>{draw(t);return new Promise(r=>cv.toBlob(r,'image/jpeg',q))};window.ready=true;
