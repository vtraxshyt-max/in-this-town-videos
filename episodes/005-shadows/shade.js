import {THREE,Char,box,cyl,ball,grp,tex,plane,mat,glow,clamp,lerp} from './lib.js';
/* living shadows: a Char painted black and pressed flat, with a face of light */
const FC={};
export const sface=(e,look=0)=>FC[e+look.toFixed(1)]??=tex(512,440,g=>{const W='#fff6d8',I='#17102e';g.lineCap='round';g.lineJoin='round';
 const op=(x,r=1,py=0)=>{g.fillStyle=W;g.beginPath();g.ellipse(x,170,50*r,60*r,0,0,7);g.fill();g.fillStyle=I;g.beginPath();g.arc(x+look*20,176+py,25,0,7);g.fill()};
 const cl=(x,up)=>{g.strokeStyle=W;g.lineWidth=20;g.beginPath();up?g.arc(x,196,42,Math.PI*1.1,Math.PI*1.9):g.arc(x,150,42,Math.PI*.1,Math.PI*.9);g.stroke()};
 const half=(x)=>{op(x,1,8);g.fillStyle=I;g.fillRect(x-60,100,120,62);g.strokeStyle=W;g.lineWidth=12;g.beginPath();g.moveTo(x-50,164);g.lineTo(x+50,164);g.stroke()};
 for(const x of[150,362]){if(e=='sleep')cl(x);else if(e=='joy'||e=='yawn')cl(x,1);else if(e=='sleepy')half(x);else if(e=='one')x>200?op(x):cl(x);else op(x,e=='shock'?1.25:1)}
 const m=(w,h)=>{g.fillStyle='#ff8fa3';g.strokeStyle=W;g.lineWidth=12;g.beginPath();g.ellipse(256,325,w,h,0,0,7);g.fill();g.stroke()};
 g.strokeStyle=W;g.lineWidth=16;g.beginPath();
 if(e=='yawn')m(62,84);else if(e=='shock')m(34,44);else if(e=='sleepy'){g.moveTo(216,326);g.lineTo(296,326);g.stroke()}else if(e=='sleep'){g.arc(256,300,26,.3,2.8);g.stroke()}else{g.arc(256,276,62,.35,2.79);g.stroke()}});
export const INK=glow('#20184a');
export const ink=(o,m=INK)=>{o.traverse(q=>{if(q.isMesh){q.material=m;q.castShadow=q.receiveShadow=false}})};
export function nightcap(H){const g=grp(H,0,.5,0),c=glow('#7a63e8'),c2=glow('#fff6d8');{const d=new THREE.Mesh(new THREE.SphereGeometry(.88,26,12,0,7,0,Math.PI/2),c);d.position.set(0,.05,.1);g.add(d)}for(let i=1;i<6;i++){const b=ball(g,.86-i*.13,c,i*i*.045,.3+i*.28-i*i*.022,.1);b.castShadow=false}const r=box(g,1.9,.34,1.8,c2,0,-.02,.1,.14);r.castShadow=false;ball(g,.3,c2,1.45,.95,.3).castShadow=false;return g}
export class Shade{constructor(p,o,cap=1){this.root=grp(p);this.root.rotation.order='YXZ';this.pl=grp(this.root);this.fl=grp(this.pl);this.fl.scale.z=.03;const c=this.c=new Char(this.fl,{...o,front:null,scale:1});ink(c.root);c.hd.children[1].visible=false;if(cap)this.cap=nightcap(c.hd);
  this.f=plane(this.fl,1.35,1.16,sface('open'),0,4.7,3.5);this.fm=this.f.material;this.fm.fog=false;
  this.pool=new THREE.Mesh(new THREE.CircleGeometry(1,28),INK);this.pool.rotation.x=-Math.PI/2;p.add(this.pool);this.pool.visible=false}
 in(s){s.add(this.root);s.add(this.pool);return this}
 // k: 0 stands, 1 lies on the ground. a: heading on the ground
 at(x,z,k=0,a=0,s=1,y=.11){this.root.visible=true;this.pool.visible=false;this.root.position.set(x,y,z);this.root.rotation.set(-Math.PI/2*k,0,0);this.pl.rotation.z=a;this.root.scale.setScalar(s);this.c.at(0,0);return this}
 tie(ch){const a=ch.root.position,b=this.root.position;this.pool.visible=true;this.pool.position.set((a.x+b.x)/2,.085,(a.z+b.z)/2);const d=Math.hypot(a.x-b.x,a.z-b.z);this.pool.rotation.z=Math.atan2(a.z-b.z,b.x-a.x);this.pool.scale.set(d/2+1.1,.75,1);return this}
 face(e,l=0){this.root.updateMatrixWorld(true);const v=this.c.hd.getWorldPosition(new THREE.Vector3());this.fl.worldToLocal(v);this.f.position.set(v.x,v.y,3.5);this.f.rotation.z=this.c.tilt.rotation.z+this.c.head.rotation.z;this.fm.map=sface(e,l);this.fm.needsUpdate=true;return this}}
/* kitten */
export class Kitten{constructor(p,s=1){this.root=grp(p);this.sc=s;const b=this.b=grp(this.root),o=mat('#f59a3c',{emissive:'#4a2000'}),w=mat('#fff3df',{emissive:'#4a4030'}),d=mat('#c96a1c',{emissive:'#3a1800'});
  const t=ball(b,.55,o,0,.62,0);t.scale.set(1,1.15,.9);ball(b,.4,w,0,.6,.24).scale.set(.95,1.15,.8);
  this.leg=[-1,1].map(k=>{const l=ball(b,.24,w,k*.3,.16,.3);l.scale.set(1,.75,1.35);return l});
  this.arm=[-1,1].map(k=>{const g=grp(b,k*.42,.95,.12);const m=cyl(g,.15,.16,.55,o,0,-.25,0,12);ball(g,.2,w,0,-.55,.02);return g});
  const T=this.tail=grp(b,0,.35,-.4);for(let i=0;i<7;i++)ball(T,.15,i>5?w:i%2?d:o,Math.sin(i*.4)*.35,i*.17,-.25-i*.03);
  const H=this.hd=grp(b,0,1.55,.08);const h=ball(H,.72,o);h.scale.set(1.12,.95,.95);
  for(const k of[-1,1]){const e=cyl(H,0,.3,.55,o,k*.48,.66,0,4);e.rotation.z=-k*.25;const i=cyl(H,0,.17,.36,mat('#ff9db0',{emissive:'#5a2030'}),k*.47,.63,.14,4);i.rotation.z=-k*.25}
  for(const x of[-.2,0,.2]){const q=box(H,.09,.32,.1,d,x,.52,.42,.03);q.rotation.x=-.75}
  ball(H,.27,w,0,-.24,.52).scale.set(1.35,.8,.8);
  this.eye=[-1,1].map(k=>{const g=grp(H,k*.3,.03,.6);const e=ball(g,.2,glow('#1b1230'));e.scale.z=.5;e.castShadow=false;ball(g,.075,glow('#fff'),-.05,.08,.09);ball(g,.035,glow('#fff'),.06,-.06,.1);return g});
  this.shut=[-1,1].map(k=>{const m=new THREE.Mesh(new THREE.TorusGeometry(.15,.035,8,16,Math.PI),glow('#1b1230'));m.position.set(k*.3,.06,.67);m.rotation.z=Math.PI;H.add(m);return m});
  ball(H,.07,mat('#ff7f95',{emissive:'#5a2030'}),0,-.13,.76);this.mo=ball(H,.1,glow('#7a1e30'),0,-.32,.72);this.mo.scale.z=.5;
  for(const k of[-1,1])for(const y of[-.2,-.3]){const q=box(H,.5,.025,.025,glow('#fff'),k*.72,y,.5,0);q.rotation.z=k*(y+.25)*2;q.castShadow=false}
  const c=new THREE.Mesh(new THREE.TorusGeometry(.4,.07,8,22),mat('#3fa9ff',{emissive:'#0a3050'}));c.rotation.x=Math.PI/2;c.position.y=1.03;b.add(c);ball(b,.12,mat('#ffd23e',{emissive:'#6a4a00'}),0,.95,.44);this.root.traverse(m=>m.castShadow=false)}
 in(s){s.add(this.root);return this}
 at(x,z,ry=0,y=0){this.root.visible=true;this.root.position.set(x,y,z);this.root.rotation.set(0,ry,0);this.root.scale.setScalar(this.sc);this.b.position.set(0,0,0);this.b.rotation.set(0,0,0);this.hd.rotation.set(0,0,0);this.arm.forEach((a,i)=>a.rotation.set(-.25,0,0));this.tail.rotation.set(0,0,0);return this.face(0,0)}
 face(shut,open=0){this.eye.forEach(e=>e.visible=!shut);this.shut.forEach(e=>e.visible=!!shut);this.mo.visible=open>0;this.mo.scale.set(1,.3+open,.5);return this}
 arms(l,r){this.arm[0].rotation.set(-.3,0,-l);this.arm[1].rotation.set(-.3,0,r);return this}
 idle(t){this.tail.rotation.z=.35*Math.sin(t*3);this.hd.rotation.z=.08*Math.sin(t*1.9);return this}}
/* the huge shadow: the same kitten, very big and very flat */
export class Huge{constructor(p){this.root=grp(p);const M=this.M=new THREE.MeshBasicMaterial({color:'#120b2c',fog:false});const b=this.b=grp(this.root);
  const circ=(q,r,x,y,sx=1,sy=1)=>{const m=new THREE.Mesh(new THREE.CircleGeometry(r,40),M);m.position.set(x,y,0);m.scale.set(sx,sy,1);q.add(m);return m};
  const poly=(q,a)=>{const m=new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape(a.map(v=>new THREE.Vector2(...v)))),M);m.material.side=2;q.add(m);return m};
  circ(b,2.2,0,2.6,1,1.25);for(const k of[-1,1])circ(b,.95,k*1.2,.45,1.25,.6);
  const T=this.tail=grp(b,1.4,.9,0);for(let i=0;i<16;i++)circ(T,.42,Math.sin(i*.3)*1.6+i*.07,i*.3);
  const H=this.hd=grp(b,0,6.2,0);circ(H,2.2,0,0,1.18,.95);for(const k of[-1,1])poly(H,[[k*2.45,.4],[k*2.35,3.3],[k*.6,1.7]]);
  this.arm=[-1,1].map(k=>{const g=grp(b,k*1.6,4.0,0);const q=poly(g,[[-.5,0],[.5,0],[.62,2.7],[-.62,2.7]]);circ(g,.95,0,2.9);g.claw=[-1,0,1].map(i=>{const c=grp(g,i*.6,3.55-Math.abs(i)*.18,0);poly(c,[[-.25,-.2],[.25,-.2],[0,1.15]]);c.rotation.z=-i*.3;return c});return g});
  const ey=(fn)=>tex(256,256,fn);this.mean=ey(g=>{g.fillStyle='#ffd23e';g.beginPath();g.moveTo(14,90);g.quadraticCurveTo(120,110,242,170);g.quadraticCurveTo(110,226,14,90);g.fill()});this.cute=ey(g=>{g.fillStyle='#fff6d8';g.beginPath();g.arc(128,128,104,0,7);g.fill();g.fillStyle='#17102e';g.beginPath();g.arc(128,136,70,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(100,104,24,0,7);g.fill()});
  this.eye=[-1,1].map(k=>{const m=plane(H,1.25,1.25,this.mean,k*1.0,.1,.03,{side:2});m.material.fog=false;m.k=k;return m})}
 in(s){s.add(this.root);return this}
 at(x,z,s=1,y=0){this.root.visible=true;this.root.position.set(x,y,z);this.root.scale.set(s,s,1);this.b.position.set(0,0,0);this.b.rotation.z=0;this.hd.rotation.z=0;this.tail.rotation.z=0;return this}
 pose(t,l=.45,r=.45,claw=1,cute=0){this.arm[0].rotation.z=l;this.arm[1].rotation.z=-r;this.arm.forEach(a=>a.claw.forEach(c=>c.scale.y=Math.max(.01,claw)));this.tail.rotation.z=.15*Math.sin(t*3);this.eye.forEach(e=>{e.material.map=cute?this.cute:this.mean;e.scale.x=cute?1:-e.k});return this}}
/* plain little dog */
export function pooch(p,black){const g=grp(p),b=grp(g,0,1,0),f='#f4ead8',s='#8a5a35';box(b,.95,.95,1.9,f,0,.35,0,.22);box(b,.99,.6,.7,s,0,.55,-.3,.2);const L=[];for(const[x,z]of[[-.28,.65],[.28,.65],[-.28,-.65],[.28,-.65]]){const l=grp(b,x,0,z);box(l,.32,1,.32,f,0,-.4,0,.08);L.push(l)}
 const h=grp(b,0,.95,1.05);box(h,1.1,1,.95,f,0,.35,0,.24);box(h,.62,.45,.55,'#fff',0,.15,.6,.14);box(h,.26,.18,.14,'#1a1210',0,.33,.9,.06);for(const k of[-1,1]){const e=box(h,.24,.75,.45,s,k*.62,.3,-.05,.1);e.rotation.z=k*.2;ball(h,.17,glow('#fff'),k*.28,.55,.43);ball(h,.09,glow('#1a1210'),k*.28,.55,.56)}
 const c=box(b,1.0,.2,.5,'#e0323c',0,.72,.85,.06);c.rotation.x=.5;const t=grp(b,0,.7,-.95);box(t,.2,.2,.8,f,0,.2,-.3,.08);t.rotation.x=.7;if(black)ink(g);return{g,b,h,L,t}}
