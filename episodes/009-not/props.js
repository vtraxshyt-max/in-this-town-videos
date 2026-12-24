import {THREE,box,cyl,ball,grp,tex,plane,mat,glow,clamp,lerp} from './lib.js';
import {Avatar} from './avatars.js';
export const T3=THREE;
/* toaster: toast(u) 0=inside, 1=popped */
export class Toaster{constructor(p,s=1){const g=this.root=grp(p);g.scale.setScalar(s);const b=this.b=grp(g);box(b,2.7,.2,1.6,'#2b2b31',0,.1,0,.08);box(b,2.6,1.6,1.5,mat('#e8392f',{emissive:'#3a0a08'}),0,.95,0,.3);box(b,2.64,.3,1.54,'#f2f3f3',0,.55,0,.1);
  for(const z of[-.32,.32])box(b,1.7,.06,.32,'#15151a',0,1.74,z,.02);this.lev=box(b,.3,.2,.5,'#17171c',1.42,1.2,0,.06);cyl(b,.2,.2,.1,'#ffd23e',.8,.55,.78,16).rotation.x=1.57;
  this.t=[-.32,.32].map(z=>{const q=grp(b,0,0,z);box(q,1.45,1.4,.24,'#b9742f',0,0,0,.1);box(q,1.2,1.15,.27,'#eebf78',0,0,0,.08);return q});this.toast(0)}
 at(x,y,z,ry=0){this.root.visible=true;this.root.position.set(x,y,z);this.root.rotation.y=ry;this.b.position.set(0,0,0);this.b.rotation.set(0,0,0);this.b.scale.set(1,1,1);return this}
 toast(u,v=u,r=0){[u,v].forEach((k,i)=>{this.t[i].position.y=.98+k*1.6;this.t[i].rotation.z=r*(i?1:-1)});this.lev.position.y=lerp(.7,1.35,clamp(u));return this}}
export class Hamster{constructor(p,s=1,band=1){const g=this.root=grp(p);this.s=s;const b=this.b=grp(g),F=mat('#e39a45',{emissive:'#2a1604'}),W=mat('#fff3e0',{emissive:'#222'});
  box(b,1.25,1.2,1.05,F,0,.72,0,.4);box(b,.85,.75,.3,W,0,.55,.45,.14);const h=this.hd=grp(b,0,1.45,.08);box(h,1.4,1.1,1.1,F,0,.1,0,.42);for(const k of[-1,1]){ball(h,.32,W,k*.38,-.16,.42);const e=ball(h,.26,F,k*.52,.7,-.05);e.scale.z=.5;const f=ball(h,.16,mat('#ff9eb0'),k*.52,.7,.08);f.scale.z=.4}
  this.eye=[-1,1].map(k=>{const e=grp(h,k*.34,.2,.56);const m=ball(e,.17,'#0e0c10');m.scale.z=.5;ball(e,.06,glow('#fff'),-.05,.07,.08);return e});this.lid=[-1,1].map(k=>{const l=box(h,.44,.2,.06,mat('#c47c2c'),k*.34,.31,.66,.03);return l});
  ball(h,.09,'#ff7f8c',0,.02,.63);this.mo=ball(h,.13,'#5a1420',0,-.17,.6);this.mo.scale.z=.4;this.tooth=box(h,.13,.13,.06,glow('#fff'),0,-.12,.68,.01);
  if(band){cyl(h,.735,.735,.2,'#d8323f',0,.47,0,24).scale.z=.82}
  this.arm=[-1,1].map(k=>{const a=grp(b,k*.62,1.0,.2);box(a,.28,.62,.28,F,0,-.22,0,.12);return a});for(const k of[-1,1])box(b,.42,.22,.6,'#ffb9a0',k*.34,.1,.25,.1);
  this.bread=grp(b,0,.85,.85);box(this.bread,.75,.7,.14,'#b9742f',0,0,0,.05);box(this.bread,.6,.55,.17,'#eebf78',0,0,0,.04);this.bread.visible=false}
 at(x,y,z,ry=0){this.root.visible=true;this.root.position.set(x,y,z);this.root.rotation.set(0,ry,0);this.root.scale.setScalar(this.s);this.b.position.set(0,0,0);this.b.scale.set(1,1,1);this.b.rotation.set(0,0,0);this.hd.rotation.set(0,0,0);this.arm.forEach(a=>a.rotation.set(0,0,0));this.bread.visible=false;return this.mood('idle')}
 mood(k){const L={idle:0,squint:1,mad:1,laugh:0,wide:0}[k];this.lid.forEach((l,i)=>{l.visible=!!L;l.rotation.z=k=='mad'?(i?.35:-.35):0});this.eye.forEach(e=>{e.scale.set(1,k=='laugh'?.22:1,1);if(k=='wide')e.scale.set(1.35,1.35,1)});this.mo.scale.set(1,k=='laugh'?1.5:k=='wide'?1:.35,.4);return this}
 arms(l,r=l){this.arm[0].rotation.set(l,0,-.2);this.arm[1].rotation.set(r,0,.2);return this}
 laugh(t){this.mood('laugh');this.b.position.y+=Math.abs(Math.sin(t*13))*.14;this.hd.rotation.x=-.2+.1*Math.sin(t*26);return this}
 chew(t){this.bread.visible=true;this.arms(-1.2);this.mo.scale.y=.4+.7*Math.abs(Math.sin(t*18));this.hd.position.y=1.45+.04*Math.sin(t*36);return this}}
export class Chicken{constructor(p,hat,hc,s=1){const g=this.root=grp(p);this.s=s;const b=this.b=grp(g),W=mat('#ffffff',{emissive:'#26262a'});box(b,1.5,1.4,1.9,W,0,1.35,0,.35);box(b,.9,.9,.5,W,0,1.9,-1.0,.15).rotation.x=-.5;
  const h=this.hd=grp(b,0,2.35,.75);box(h,1.0,1.4,.95,W,0,.25,0,.25);box(h,.42,.26,.5,'#ffa01f',0,.25,.65,.06);box(h,.24,.4,.16,'#d8323f',0,-.06,.6,.06);for(const k of[-1,1]){const e=ball(h,.2,glow('#fff'),k*.3,.55,.44);e.scale.z=.4;ball(h,.09,'#0c0a0c',k*.27,.55,.53)}
  const H=grp(h,0,.33,0);H.scale.setScalar(.82);Avatar.prototype.hat.call({hd:H},hat,hc);
  this.w=[-1,1].map(k=>{const w=grp(b,k*.78,1.75,.1);box(w,.2,.85,1.3,'#eceff5',k*.05,-.4,-.1,.1);return w});this.l=[-1,1].map(k=>{const l=grp(b,k*.35,.75,0);box(l,.14,.75,.14,'#ffa01f',0,-.35,0,.03);box(l,.44,.1,.6,'#ffa01f',0,-.7,.15,.03);return l})}
 at(x,y,z,ry=0){this.root.visible=true;this.root.position.set(x,y,z);this.root.rotation.set(0,ry,0);this.root.scale.setScalar(this.s);this.b.position.set(0,0,0);this.b.rotation.set(0,0,0);this.hd.rotation.set(0,0,0);this.w.forEach(w=>w.rotation.set(0,0,0));return this}
 idle(t){this.hd.rotation.y=Math.round(Math.sin(t*2.3)*1.4)*.35;this.hd.rotation.z=Math.round(Math.sin(t*3.1))*.12;return this}
 flap(t){this.w.forEach((w,i)=>w.rotation.z=(i?1:-1)*(.7+.7*Math.sin(t*32)));this.b.position.y+=Math.abs(Math.sin(t*11))*.5;return this}}
/* traffic light, faces +z; set(0 red,1 green,-1 off) */
export function traffic(p,x,z){const g=grp(p,x,0,z);cyl(g,.18,.24,6,'#2c3038',0,3,0,12);const h=grp(g,0,7.4,0);box(h,2,5,1.3,'#22252c',0,0,0,.2);const on=['#ff3030','#ffc22e','#35e06a'],L=on.map((c,i)=>{const y=1.5-i*1.5;cyl(h,.72,.72,.3,'#0f1014',0,y,.62,24).rotation.x=1.57;const m=cyl(h,.6,.6,.34,new THREE.MeshBasicMaterial({color:'#222'}),0,y,.66,24);m.rotation.x=1.57;m.castShadow=false;return m});
  g.h=h;g.L=L;g.set=k=>{L.forEach((m,i)=>{m.visible=true;m.material.color.set(k==0&&i==0||k==1&&i==2?on[i]:['#4a1414','#4a3a10','#123f20'][i])})};g.set(0);return g}
export function toilet(p,x,z){const g=grp(p,x,0,z),W='#ffffff';cyl(g,.75,.6,1.4,W,0,.7,.4,24);cyl(g,1.2,.85,.8,W,0,1.7,.6,28);cyl(g,1.24,1.24,.16,'#e9eef5',0,2.15,.6,28);cyl(g,.9,.9,.18,glow('#4fc3ff'),0,2.16,.6,24);box(g,2.5,2.2,.9,W,0,3.0,-.9,.15);g.tank=grp(g,0,4.15,-.9);box(g.tank,2.7,.24,1.1,'#e9eef5',0,0,0,.08);const l=cyl(g,1.2,1.2,.14,W,0,3.35,-.35,28);l.rotation.x=1.4;box(g,.5,.14,.16,'#c9ccd4',-.8,3.6,-.4,.04);return g}
export function room(o){const s=new THREE.Scene();s.background=new THREE.Color(o.wall);s.add(new THREE.HemisphereLight('#fff6e8',o.gnd||'#b99a80',1.9));const d=new THREE.DirectionalLight('#fff0d8',2.1);s.sunOff=[7,17,13];d.position.set(...s.sunOff);d.castShadow=true;d.shadow.mapSize.set(2048,2048);const c=d.shadow.camera;c.left=c.bottom=-15;c.right=c.top=15;c.far=70;d.shadow.bias=-.0006;d.shadow.normalBias=.04;s.add(d,d.target);s.sun=d;
  const f=tex(512,512,g=>{for(let y=0;y<8;y++)for(let x=0;x<8;x++){g.fillStyle=(x+y)%2?o.f1:o.f2;g.fillRect(x*64,y*64,64,64)}});f.wrapS=f.wrapT=1000;f.repeat.set(2,2);const m=new THREE.Mesh(new THREE.PlaneGeometry(36,36),new THREE.MeshLambertMaterial({map:f}));m.rotation.x=-1.5708;m.receiveShadow=true;s.add(m);
  const w=box(s,36,18,.5,o.wall,0,9,-5.5,0);w.castShadow=false;for(const x of[-11,11]){const q=box(s,.5,18,36,o.wall,x,9,6,0);q.castShadow=false}
  if(o.tile){const t=tex(256,256,g=>{g.fillStyle=o.tile;g.fillRect(0,0,256,256);g.strokeStyle='#fff';g.lineWidth=8;g.strokeRect(0,0,256,256)});t.wrapS=t.wrapT=1000;t.repeat.set(14,5);plane(s,22,8,t,0,4,-5.2,{lit:1,solid:1})}return s}
export function kitchen(){const s=room({wall:'#ffd98a',f1:'#ffffff',f2:'#5cc6c0'});const C='#3f8fd0',D='#2f74ad';
  box(s,15,3,2.4,C,2.8,1.5,-4,.05);box(s,15.2,.3,2.7,'#fff',2.8,3.1,-3.9,.05);for(let i=0;i<6;i++){box(s,2.1,2.3,.12,D,-3.4+i*2.5,1.5,-2.76,.06);ball(s,.12,'#ffd23e',-2.6+i*2.5,2.2,-2.65)}
  s.cup=[];for(const x of[-3.1,5.3]){box(s,3.6,3,1.6,C,x,8.6,-4.4,.05);for(const k of[-.9,.9]){box(s,1.65,2.7,.12,D,x+k,8.6,-3.56,.06);ball(s,.11,'#ffd23e',x+k*.3,7.7,-3.45)}}
  box(s,4,4,.3,'#fff',1.1,7.6,-5.2,.05);box(s,3.5,3.5,.34,glow('#a5e2ff'),1.1,7.6,-5.2,0);box(s,.16,3.5,.4,'#fff',1.1,7.6,-5.15,0);box(s,3.5,.16,.4,'#fff',1.1,7.6,-5.15,0);
  s.fr=grp(s,-7.2,0,-3.7);box(s.fr,3.6,8.4,3,'#f2f3f3',0,4.2,0,.2);box(s.fr,3.62,.1,3.04,'#b9bec8',0,5.6,0,0);for(const y of[4.6,6.6])box(s.fr,.18,1.2,.25,'#8d94a1',1.3,y,1.6,.05);
  cyl(s,.8,.7,1,'#d8323f',4.7,3.75,-3.9,24);cyl(s,.84,.84,.12,'#fff',4.7,4.3,-3.9,24);cyl(s,.35,.3,.7,'#ffd23e',7,3.6,-3.9);ball(s,.6,'#35b35a',7,4.4,-3.9,2);
  const isl=s.isl=grp(s,0,0,3);box(isl,8.4,2.3,2.4,'#e2574c',0,1.15,0,.06);box(isl,8.8,.3,2.9,'#fff7ea',0,2.45,0,.08);for(let i=0;i<4;i++)box(isl,1.8,1.7,.1,'#c4433a',-3+i*2,1.15,1.22,.05);
  const l=cyl(s,.3,1.3,.8,'#ffd23e',0,12,1);cyl(s,.05,.05,6,'#222',0,15,1);return s}
