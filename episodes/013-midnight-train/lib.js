import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export {THREE};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t;
export const ss=(a,b,t)=>{t=clamp((t-a)/(b-a));return t*t*(3-2*t)};
export const pop=(a,t,d=.3)=>{let x=clamp((t-a)/d);return x<=0?0:x>=1?1:1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2)};
const mc={};
export const mat=(c,o)=>{const k=c+JSON.stringify(o||0);return mc[k]??=new THREE.MeshLambertMaterial({color:c,...o})};
export const glow=c=>mc['g'+c]??=new THREE.MeshBasicMaterial({color:c});
const gc={};
export function box(p,w,h,d,c,x=0,y=0,z=0,r=.05){
  const k=[w,h,d,r].join();const g=gc[k]??=(r?new RoundedBoxGeometry(w,h,d,2,Math.min(r,w/2.01,h/2.01,d/2.01)):new THREE.BoxGeometry(w,h,d));
  const m=new THREE.Mesh(g,c.isMaterial?c:mat(c));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p.add(m);return m}
export function cyl(p,r1,r2,h,c,x=0,y=0,z=0,n=20){const m=new THREE.Mesh(gc['c'+[r1,r2,h,n]]??=new THREE.CylinderGeometry(r1,r2,h,n),c.isMaterial?c:mat(c));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p.add(m);return m}
export function ball(p,r,c,x=0,y=0,z=0,d=0){const m=new THREE.Mesh(d?new THREE.IcosahedronGeometry(r,d-1):(gc['s'+r]??=new THREE.SphereGeometry(r,20,14)),c.isMaterial?c:mat(c,d?{flatShading:true}:undefined));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p.add(m);return m}
export function grp(p,x=0,y=0,z=0,ry=0){const g=new THREE.Group();g.position.set(x,y,z);g.rotation.y=ry;p.add(g);return g}
export function tex(w,h,fn){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');fn(g,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
export function plane(p,w,h,t,x,y,z,o={}){const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new (o.lit?THREE.MeshLambertMaterial:THREE.MeshBasicMaterial)({map:t,transparent:!o.solid,side:o.side||0,depthWrite:!!o.solid}));m.position.set(x,y,z);p.add(m);return m}
export function text(g,s,x,y,size,c,maxw){g.font=`900 ${size}px Mont`;g.textAlign='center';g.textBaseline='middle';g.fillStyle=c;g.fillText(s,x,y,maxw)}

/* ---------- faces ---------- */
const faceCache={};
function face(e,o){const k=e+JSON.stringify(o);return faceCache[k]??=tex(512,440,(g)=>{
  const L=150,R=362,Y=185,ink='#17110f';g.lineCap='round';g.lineJoin='round';
  const eye=(x,s)=>{ if(e=='blink'||e=='happyclosed'){g.strokeStyle=ink;g.lineWidth=15;g.beginPath();e=='blink'?(g.moveTo(x-34,Y+6),g.lineTo(x+34,Y+6)):g.arc(x,Y+20,34,Math.PI*1.1,Math.PI*1.9);g.stroke();return}
    const big={shock:1.35,worry:1.15,pale:1.4}[e]||1;
    g.fillStyle='#fff';g.beginPath();g.ellipse(x,Y,40*big,48*big,0,0,7);g.fill();g.strokeStyle=ink;g.lineWidth=7;g.stroke();
    const px=(o.look||0)*18,pr={shock:15,pale:11}[e]||27;g.fillStyle=ink;g.beginPath();g.arc(x+px,Y+3,pr,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+px-pr*.35,Y-pr*.4+3,pr*.32,0,7);g.fill();
    if(e=='angry'||e=='talkangry'||e=='smirk'||e=='stern'){g.fillStyle=o.skin;g.beginPath();const a=e=='smirk'?0:20*s;g.moveTo(x-60,Y-70);g.lineTo(x+60,Y-70);g.lineTo(x+60,Y-18-a);g.lineTo(x-60,Y-18+a);g.fill();g.strokeStyle=ink;g.lineWidth=8;g.beginPath();g.moveTo(x-40,Y-18+a*.66);g.lineTo(x+40,Y-18-a*.66);g.stroke()}
  };eye(L,-1);eye(R,1);
  g.strokeStyle=o.brow||ink;g.lineWidth=o.oldbrow?22:19;
  const bw=(x,s)=>{const t={angry:28,talkangry:30,stern:24,shock:-10,worry:-26,pale:-26,sad:-26}[e]||0,up={shock:-34,happy:-8,talk:-8,pale:-34,worry:-14}[e]||0,by=Y-82+up+(t>0?26:0);g.beginPath();g.moveTo(x-42*s,by-t*.7);g.quadraticCurveTo(x,by-(t?0:14),x+42*s,by+t*.7);g.stroke()};bw(L,1);bw(R,-1);
  const X=256,M=332;g.strokeStyle=ink;g.lineWidth=13;g.beginPath();
  const open=(w,h,teeth)=>{g.fillStyle='#4a1015';g.beginPath();g.ellipse(X,M,w,h,0,0,7);g.fill();g.save();g.clip();g.fillStyle='#fff';if(teeth)g.fillRect(X-w,M-h,2*w,h*.55);g.fillStyle='#d8545c';g.beginPath();g.ellipse(X,M+h,w*.7,h*.5,0,0,7);g.fill();g.restore();g.strokeStyle=ink;g.lineWidth=9;g.beginPath();g.ellipse(X,M,w,h,0,0,7);g.stroke()};
  if(e=='happy'||e=='happyclosed'){g.fillStyle='#4a1015';g.beginPath();g.moveTo(X-72,M-24);g.quadraticCurveTo(X,M-10,X+72,M-24);g.quadraticCurveTo(X+50,M+48,X,M+50);g.quadraticCurveTo(X-50,M+48,X-72,M-24);g.fill();g.save();g.clip();g.fillStyle='#fff';g.fillRect(X-90,M-40,180,38);g.restore();g.lineWidth=9;g.stroke()}
  else if(e=='talk')open(44,30,1);else if(e=='talkangry')open(62,42,1);else if(e=='shock')open(36,50,0);
  else if(e=='pale'){g.moveTo(X-60,M);for(let i=0;i<=6;i++)g.lineTo(X-60+i*20,M+(i%2?12:-12));g.stroke()}
  else if(e=='smirk'){g.moveTo(X-48,M+4);g.quadraticCurveTo(X+20,M+26,X+62,M-20);g.stroke()}
  else if(e=='angry'||e=='stern'||e=='worry'||e=='sad'){g.moveTo(X-50,M+14);g.quadraticCurveTo(X,M-18,X+50,M+14);g.stroke()}
  else{g.moveTo(X-46,M-4);g.quadraticCurveTo(X,M+16,X+46,M-4);g.stroke()}
  if(o.beard){g.globalAlpha=.9;g.strokeStyle=o.brow;g.lineWidth=16;g.beginPath();g.moveTo(X-70,M-34);g.quadraticCurveTo(X,M-62,X+70,M-34);g.stroke();g.globalAlpha=1}
  if(o.old){g.strokeStyle='rgba(90,40,30,.45)';g.lineWidth=6;for(const s of[-1,1]){g.beginPath();g.moveTo(X+s*88,M-50);g.quadraticCurveTo(X+s*112,M-20,X+s*96,M+18);g.stroke()}}
  if(o.blush){g.fillStyle='rgba(240,90,100,.28)';for(const x of[L-42,R+42]){g.beginPath();g.ellipse(x,Y+78,34,20,0,0,7);g.fill()}}
})}
const headGeo=(()=>{const p=[[0,-.62],[.46,-.62],[.55,-.59],[.61,-.53],[.64,-.44],[.64,.44],[.61,.53],[.55,.59],[.46,.62],[0,.62]].map(a=>new THREE.Vector2(a[0]*1.08,a[1]*1.08));return new THREE.LatheGeometry(p,40)})();
const faceGeo=new THREE.CylinderGeometry(.702,.702,1.18,32,1,true,-1.0,2.0);

/* ---------- characters ---------- */
export class Char{
 constructor(p,o){this.o=o;this.root=grp(p);this.body=grp(this.root);const b=this.body;
  const sk=mat(o.skin),shirt=mat(o.shirt||'#e9e6df'),sl=mat(o.sleeve||o.shirt||'#e9e6df');this.skinM=new THREE.MeshLambertMaterial({color:o.skin});
  this.tilt=grp(b,0,2,0);const T=this.tilt;
  this.torso=box(T,2,2,1,shirt,0,1,0,.07);
  if(o.front)plane(T,1.92,1.92,tex(384,384,o.front),0,1,.512,{lit:1});
  this.arm=[-1,1].map(s=>{const a=grp(T,s*1.5,1.65,0);box(a,.98,o.short?.9:1.55,.98,sl,0,o.short?-.1:-.42,0,.07);box(a,.93,o.short?1.15:.5,.93,this.skinM,0,o.short?-1.07:-1.4,0,.07);return a});
  this.head=grp(T,0,2,0);const H=this.hd=grp(this.head,0,.67,0);const hm=new THREE.Mesh(headGeo,this.skinM);hm.castShadow=hm.receiveShadow=true;H.add(hm);
  this.faceM=new THREE.MeshLambertMaterial({transparent:true,depthWrite:false});const f=new THREE.Mesh(faceGeo,this.faceM);f.position.y=-.02;H.add(f);
  this.hair(o.hair,o.hairC||'#2a1a12');
  this.legs=[-1,1].map(s=>{const l=grp(b,s*.5,2,0),V={};const pc=mat(o.pants||'#3b4252');
    let g=V.normal=grp(l);box(g,.97,1.55,.97,pc,0,-.77,0);box(g,1.02,.48,1.25,o.shoe||'#efefef',0,-1.76,.12,.1);
    g=V.stub=grp(l);box(g,.97,1.0,.97,pc,0,-.5,0);
    g=V.boots=grp(l);box(g,.97,1.3,.97,pc,0,-.65,0);this.boot(g);
    g=V.sneak=grp(l);box(g,.97,1.2,.97,pc,0,-.6,0);this.sneak(g);return Object.assign(l,{V})});
  this.setLegs(o.legs||'normal');this.face('neutral')}
 setLegs(k){this.legK=k;this.lift={normal:0,stub:-1,boots:.55,sneak:.5}[k];for(const l of this.legs)for(const n in l.V)l.V[n].visible=n==k;return this}
 boot(g){bootMesh(g,0,-2.55,0)}
 sneak(g){sneakMesh(g,0,-2.5,0)}
 face(e,look=0){const o=this.o;this.faceM.map=face(e,{look,skin:o.skin,brow:o.browC||o.hairC||'#2a1a12',beard:o.beard,old:o.old,oldbrow:o.old,blush:o.blush});this.faceM.needsUpdate=true;return this}
 hair(k,c){const H=this.hd;const m=mat(c);
  if(k=='dreads'){ball(H,.76,m,0,.22,-.1).scale.set(1,.85,1);for(let i=0;i<15;i++){const a=Math.PI*(.86+i/14*1.28)+Math.PI*0;const x=Math.cos(a+0)*.74,z=Math.sin(a)*.7;const d=cyl(H,.11,.08,.95+(i%3)*.12,m,x,-.12,z-.02,8);d.rotation.z=-x*.16}for(let i=0;i<7;i++){const q=cyl(H,.1,.08,.42,m,-.54+i*.18,.62-Math.abs(i-3)*.03,.58-Math.abs(i-3)*.07,8);q.rotation.x=.5;q.rotation.z=(i-3)*-.12}}
  if(k=='spiky'){box(H,1.3,.5,1.25,m,0,.62,-.05,.15);for(let i=0;i<9;i++){const q=cyl(H,0,.24,.62,m,-.45+(i%3)*.45,.98,-.42+(i/3|0)*.42,6);q.rotation.z=(1-(i%3))*.4;q.rotation.x=((i/3|0)-1)*.4}}
  if(k=='afro'){ball(H,1.0,mat(c,{flatShading:true}),0,.55,-.28,3)}
  if(k=='flat'){box(H,1.42,.62,1.36,m,0,.76,-.04,.12);box(H,1.42,.7,.7,m,0,.25,-.4,.1)}
  if(k=='bun'){ball(H,.78,m,0,.2,-.12).scale.set(1,.88,1);ball(H,.42,m,0,1.0,-.2)}
  if(k=='long'){ball(H,.8,m,0,.24,-.12).scale.set(1,.85,1);box(H,1.5,1.5,.6,m,0,-.35,-.45,.2);for(const s of[-1,1])box(H,.26,1.35,.55,m,s*.7,-.3,-.05,.12)}
  if(k=='curly'){for(let i=0;i<34;i++){const a=i*2.4,y=1-i/22,r=Math.sqrt(Math.max(.12,1-y*y*.9));const x=Math.cos(a)*r*.75,z=Math.sin(a)*r*.7-.12;if(z>.28&&y<.62)continue;ball(H,.27,m,x,y*.72+.12,z)}}
  if(k=='short'){box(H,1.44,.42,1.4,m,0,.6,-.04,.18);box(H,1.44,.7,.8,m,0,.3,-.36,.16)}
  if(k=='towel'){const w=mat(c);ball(H,.86,w,0,.45,-.05).scale.set(1,.72,1);const q=ball(H,.5,w,.1,1.08,-.1);q.scale.set(1.2,.8,1);q.rotation.z=.4;const r=new THREE.Mesh(new THREE.TorusGeometry(.7,.14,10,28),mat('#cfe6f5'));r.rotation.x=1.45;r.position.y=.4;H.add(r)}
  if(k=='cap'){box(H,1.46,.5,1.42,m,0,.62,0,.2);box(H,1.3,.1,.8,m,0,.42,.85,.04)}}
 towel(){const w='#4fb4f0';box(this.tilt,2.12,1.7,1.14,w,0,.72,0,.08);const sk=box(this.body,2.2,.95,1.2,w,0,1.72,0,.1);box(this.body,2.23,.14,1.23,'#fff',0,1.42,0,.03);box(this.tilt,2.16,.22,1.18,'#fff',0,1.46,0,.05);return this}
 jacket(){puffer(this.tilt);for(const a of this.arm){const g=grp(a);for(let i=0;i<3;i++)box(g,1.18,.56,1.18,i%2?'#ffe23b':'#ec1f8b',0,.12-i*.52,0,.2)}return this}
 shades(sc=1){const g=grp(this.hd,0,.1,.7);for(const s of[-1,1]){box(g,.42*sc,.26*sc,.1,'#0b0b10',s*.27*sc,0,.03,.06);box(g,.14*sc,.04,.02,glow('#9fd0ff'),s*.27*sc-.06,.05*sc,.09,0)}box(g,.2*sc,.06,.08,'#0b0b10',0,.04,.03,.02);return this.sh=g}
 at(x,z,ry=0,y=0){this.root.position.set(x,y,z);this.root.rotation.set(0,ry,0);
  this.body.position.set(0,this.lift,0);this.body.rotation.set(0,0,0);this.tilt.rotation.set(0,0,0);this.head.rotation.set(0,0,0);
  this.arm.forEach((a,i)=>a.rotation.set(0,0,i?.06:-.06));this.legs.forEach(l=>l.rotation.set(0,0,0));this.root.scale.setScalar(this.o.scale||1);return this}
 idle(t,k=0){const s=Math.sin(t*2.6+k);this.body.position.y+=0;this.tilt.rotation.z=s*.025;this.arm[0].rotation.x=s*.08;this.arm[1].rotation.x=-s*.08;this.head.rotation.z=Math.sin(t*1.7+k)*.05;return this}
 walk(t,f=8,a=.75){const s=Math.sin(t*f);this.legs[0].rotation.x=s*a;this.legs[1].rotation.x=-s*a;this.arm[0].rotation.x=-s*a;this.arm[1].rotation.x=s*a;this.body.position.y+=Math.abs(Math.cos(t*f))*.16-.05;this.tilt.rotation.z=s*.05;return this}
 sit(){this.legs.forEach(l=>l.rotation.x=-1.5);return this}
 arms(l,r){const S=(a,v,s)=>v&&a.rotation.set(v[0],v[1]||0,(v[2]||0)*s);S(this.arm[0],l,-1);S(this.arm[1],r,1);return this}
 talk(t,on,e='talk',c='neutral',look=0){return this.face(on&&(t*7%1)<.55?e:c,look)}
}
export function bootMesh(p,x,y,z,s=1){const g=grp(p,x,y,z);g.scale.setScalar(s);const k='#1d1d22';
  box(g,1.36,.5,2.35,'#e9e4d6',0,.25,.32,.12);for(let i=0;i<6;i++)box(g,1.42,.3,.16,'#c9c2b0',0,.14,-.62+i*.38,.03);
  box(g,1.26,.75,1.9,k,0,.78,.28,.22);box(g,1.28,.5,.75,'#f4f0e4',0,.7,1.02,.2);box(g,1.22,1.5,1.2,k,0,1.5,-.12,.14);
  for(let i=0;i<4;i++)box(g,.8,.1,.12,'#f4f0e4',0,1.0+i*.3,.5+(i?0:.1),.04);box(g,.16,1.45,.1,'#b9bcc4',.63,1.5,-.1,.03);return g}
export function sneakMesh(p,x,y,z,s=1){const g=grp(p,x,y,z);g.scale.setScalar(s);
  box(g,1.5,.34,3.1,'#2b2b31',0,.2,.42,.14);box(g,1.56,.26,3.0,'#ffe23b',0,.46,.4,.12);box(g,1.46,.2,2.9,'#2b2b31',0,.66,.38,.1);
  box(g,1.32,.72,2.5,'#17171c',0,1.0,.36,.3);box(g,1.34,.5,.8,'#222227',0,.92,1.36,.22);box(g,1.2,.9,1.25,'#17171c',0,1.5,-.2,.25);
  for(let i=0;i<3;i++)box(g,.85,.1,.16,'#ffe23b',0,1.42-i*.06,.45+i*.27,.04);for(const s2 of[-1,1]){const q=box(g,.06,.22,1.1,'#ffe23b',s2*.67,1.05,.1,.02);q.rotation.x=.5}return g}
function puffer(T){for(let i=0;i<4;i++)box(T,2.24,.58,1.26,i%2?'#ffe23b':'#ec1f8b',0,.28+i*.5,0,.22);box(T,.12,2,.06,'#fff',0,1.02,.65,.02);box(T,1.5,.4,1.3,'#ec1f8b',0,2.06,-.06,.18)}

/* ---------- world bits ---------- */
export function pine(p,x,z,s=1,c='#1f9d57'){const g=grp(p,x,0,z,x*3);g.scale.setScalar(s);cyl(g,.35,.45,2,'#7a4a2b',0,1,0,8);for(let i=0;i<4;i++){const m=cyl(g,.15,2.3-i*.45,2.6,mat(i%2?c:'#27ae63',{flatShading:true}),0,2.8+i*1.5,0,7);m.rotation.y=i}return g}
export function tree(p,x,z,s=1){const g=grp(p,x,0,z,z);g.scale.setScalar(s);cyl(g,.25,.32,2.4,'#8a5a35',0,1.2,0,8);ball(g,1.7,'#35b35a',0,3.4,0,2);ball(g,1.15,'#46c56a',.9,4.2,.4,2);ball(g,1.1,'#2fa552',-1,3.9,-.3,2);return g}
export function dog(p){const g=grp(p),b=grp(g,0,1,0),f='#c98a4b';box(b,1,.95,1.9,f,0,.35,0,.2);const L=[];for(const[x,z]of[[-.3,.65],[.3,.65],[-.3,-.65],[.3,-.65]]){const l=grp(b,x,0,z);box(l,.32,1,.32,f,0,-.5,0,.08);box(l,.38,.3,.5,'#d9a531',0,-.87,.06,.08);L.push(l)}
 const h=grp(b,0,1.0,1.0);box(h,1.1,1,.95,f,0,.35,0,.22);box(h,.62,.45,.6,'#f0d3a8',0,.15,.62,.14);box(h,.26,.18,.14,'#1a1210',0,.33,.93,.06);for(const s of[-1,1]){const e=box(h,.24,.75,.45,'#8a5527',s*.62,.3,-.05,.1);e.rotation.z=s*.2}
 // group gucci: green/gold coat, bucket hat, chain, shades
 box(b,1.14,.82,1.35,'#17633a',0,.46,-.05,.18);for(const z of[-.4,0,.4])box(b,1.17,.84,.12,'#e2b23c',0,.46,z,.04);
 cyl(h,.52,.62,.5,'#17633a',0,1.05,0);cyl(h,.6,.95,.18,'#e2b23c',0,.82,0);
 for(const s of[-1,1])box(h,.44,.28,.1,'#0b0b10',s*.26,.5,.5,.08);box(h,.2,.07,.1,'#e2b23c',0,.52,.5,.02);
 const c=new THREE.Mesh(new THREE.TorusGeometry(.52,.09,8,24),mat('#ffcf3a',{emissive:'#6a4a00'}));c.position.set(0,.85,.78);c.rotation.x=.9;b.add(c);cyl(b,.22,.22,.1,mat('#ffcf3a',{emissive:'#6a4a00'}),0,.38,1.16).rotation.x=1.57;
 const t=grp(b,0,.7,-.95);box(t,.22,.22,.8,f,0,.2,-.3,.08);t.rotation.x=.6;return{g,b,h,L,t}}
