import {THREE,Char,box,cyl,ball,grp,tex,mat,glow,clamp,lerp,ss} from './lib.js';
/* floating power number: always faces the camera */
const NC={};const fmt=n=>n.toLocaleString('en-US');
export const numTex=(s,c,eyes='')=>NC[s+c+eyes]??=(()=>{const m=document.createElement('canvas').getContext('2d');m.font='900 170px Mont';const w=Math.ceil(m.measureText(s).width)+70,h=eyes?330:230,y=h-112;
 const t=tex(w,h,g=>{g.lineJoin='round';g.font='900 170px Mont';g.textAlign='center';g.textBaseline='middle';g.shadowColor=c;g.shadowBlur=26;g.lineWidth=34;g.strokeStyle='#14101c';g.strokeText(s,w/2,y);g.shadowBlur=0;const q=g.createLinearGradient(0,y-70,0,y+70);q.addColorStop(0,'#fff');q.addColorStop(.45,c);q.addColorStop(1,c);g.fillStyle=q;g.fillText(s,w/2,y);
  if(eyes)for(const k of[-1,1]){g.fillStyle='#fff';g.strokeStyle='#14101c';g.lineWidth=9;g.beginPath();g.ellipse(w/2+k*44,62,40,48,0,0,7);g.fill();g.stroke();g.fillStyle='#14101c';g.beginPath();g.arc(w/2+k*44+(eyes=='l'?-12:12),68,14,0,7);g.fill();g.lineWidth=13;g.lineCap='round';g.beginPath();g.moveTo(w/2+k*82,18);g.lineTo(w/2+k*22,2);g.stroke()}});
 return{t,w:w/230,h:h/230}})();
export class Num{constructor(s){this.m=new THREE.SpriteMaterial({transparent:true,depthWrite:false,fog:false});this.s=new THREE.Sprite(this.m);s.add(this.s);this.s.visible=false}
 set(n,c,x,y,z,h=1.5,eyes=''){const q=numTex(typeof n=='number'?fmt(n):n,c,eyes);this.m.map=q.t;this.s.visible=true;this.s.position.set(x,y+(q.h-1)*h/2,z);this.s.scale.set(q.w*h,q.h*h,1);return this}
 over(n,c,ch,h=1.5,dy=0,eyes=''){ch.root.updateMatrixWorld(true);const v=ch.hd.getWorldPosition(new THREE.Vector3());return this.set(n,c,v.x,v.y+1.25*(ch.o.scale||1)+h*.45+dy,v.z,h,eyes)}}
/* the pigeon */
const gm=c=>mat(c,{emissive:'#1c2030'});
export class Pigeon{constructor(p,s=1){this.root=grp(p);this.sc=s;const b=this.b=grp(this.root);
 const body=ball(b,.62,gm('#8d99ad'),0,1.0,-.05);body.scale.set(.95,.9,1.4);const ch=ball(b,.5,gm('#7a8699'),0,1.15,.4);ch.scale.set(1,1.05,.9);
 const tl=box(b,.6,.1,1.0,gm('#5e697c'),0,1.0,-1.15,.04);tl.rotation.x=-.2;const t2=box(b,.62,.11,.2,gm('#2f3644'),0,.92,-1.6,.04);t2.rotation.x=-.2;
 this.wing=[-1,1].map(k=>{const w=grp(b,k*.5,1.3,.1);const m=ball(w,.5,gm('#a5b0c2'),k*.1,-.28,-.3);m.scale.set(.3,.75,1.45);for(const z of[-.42,-.7]){const q=ball(w,.3,gm('#2f3644'),k*.17,-.3,z);q.scale.set(.38,1.0,.24)}const o=grp(w);const f=box(o,1.7,.1,1.0,gm('#a5b0c2'),k*.85,0,-.15,.05);for(let i=0;i<4;i++)box(o,.34,.09,.75,gm(i%2?'#5e697c':'#2f3644'),k*(.45+i*.38),-.02,-.75,.04);o.visible=false;w.f=[m,...w.children.slice(1,3)];w.o=o;return w});
 this.neck=grp(b,0,1.35,.5);const n1=cyl(this.neck,.3,.43,.7,gm('#2f9a7c'),0,.25,.04,16),n2=cyl(this.neck,.4,.47,.28,gm('#8a55b8'),0,-.02,.02,16);
 const H=this.hd=grp(this.neck,0,.85,.1);ball(H,.4,gm('#77839a'),0,0,0);const bk=cyl(H,.03,.13,.42,mat('#ffb03a',{emissive:'#5a3000'}),0,-.08,.52,10);bk.rotation.x=1.7;this.bk=bk;this.bk2=cyl(H,.02,.1,.32,mat('#e8902a',{emissive:'#5a3000'}),0,-.17,.46,10);this.bk2.rotation.x=1.75;ball(H,.1,mat('#fff',{emissive:'#555'}),0,.0,.4).scale.set(1.3,.7,.8);
 this.eye=[-1,1].map(k=>{const e=grp(H,k*.24,.14,.27,k*.35);ball(e,.17,mat('#fff',{emissive:'#666'})).scale.z=.6;const i=ball(e,.115,mat('#ff8a2a',{emissive:'#6a2600'}),0,0,.06);i.scale.z=.6;const q=ball(e,.05,'#0e0c14',0,0,.12);ball(q,.02,glow('#fff'),-.02,.025,.04);e.p=q;return e});
 this.lid=[-1,1].map(k=>{const g=grp(H,k*.24,.14,.27,k*.35);const m=new THREE.Mesh(new THREE.SphereGeometry(.205,18,10,0,7,0,Math.PI/2),gm('#66728a'));m.castShadow=false;g.add(m);g.m=m;return g});
 this.leg=[-1,1].map(k=>{const l=grp(b,k*.22,.55,0),c=mat('#ff7f8c',{emissive:'#4a1018'});cyl(l,.05,.05,.55,c,0,-.26,0,8);for(const r of[-.5,0,.5]){const q=box(l,.07,.05,.34,c,Math.sin(r)*.15,-.52,.13,.02);q.rotation.y=r}return l});this.at(0,0)}
 at(x,z,ry=0,y=0){this.root.visible=true;this.root.position.set(x,y,z);this.root.rotation.set(0,ry,0);this.root.scale.setScalar(this.sc);this.b.position.set(0,0,0);this.b.rotation.set(0,0,0);this.neck.rotation.set(0,0,0);this.neck.position.z=.5;this.hd.rotation.set(0,0,0);this.leg.forEach(l=>l.rotation.set(0,0,0));this.wing.forEach(w=>{w.o.visible=false;w.f.forEach(m=>m.visible=true);w.rotation.set(0,0,0)});this.bk2.rotation.x=1.75;return this.blink(.32)}
 blink(k){this.lid.forEach(l=>{l.m.rotation.x=lerp(-1.0,1.4,k)});return this}
 look(x){this.eye.forEach(e=>e.p.position.x=x*.05);return this}
 idle(t){this.hd.rotation.z=Math.round(Math.sin(t*1.9))*.12;return this}
 walk(t,f=9){const s=Math.sin(t*f);this.leg[0].rotation.x=s*.6;this.leg[1].rotation.x=-s*.6;this.neck.position.z=.5+.13*Math.sin(t*f*2);this.b.position.y=.04*Math.abs(s);return this}
 fly(t,f=16){this.wing.forEach((w,i)=>{w.o.visible=true;w.f.forEach(m=>m.visible=false);w.rotation.z=(i?1:-1)*(.15+.8*Math.sin(t*f))});return this}
 talk(t,on){this.bk2.rotation.x=on&&(t*7%1)<.55?2.25:1.75;return this}}
/* people */
export const brick=s=>{const c=new Char(s,{skin:'#e8a878',hair:'flat',hairC:'#d9531e',browC:'#a83a10',shirt:'#5b2a8c',sleeve:'#e8a878',pants:'#26262e',shoe:'#e0323c',scale:1.55,front:g=>{g.fillStyle='#ffd23e';g.beginPath();g.moveTo(220,40);g.lineTo(110,210);g.lineTo(185,210);g.lineTo(150,350);g.lineTo(280,160);g.lineTo(205,160);g.closePath();g.fill()}});
 for(const a of c.arm){ball(a,.68,c.skinM,0,.08,0).scale.set(1.05,1,1);ball(a,.6,c.skinM,0,-.55,.08);box(a,1.06,.3,1.06,'#e0323c',0,-1.12,0,.08)}box(c.tilt,2.5,.7,1.15,'#5b2a8c',0,1.62,0,.2);box(c.body,2.1,.25,1.08,'#ffd23e',0,2.02,0,.05);return c};
export const gym=s=>{const c=new Char(s,{skin:'#c98a5c',hair:'short',hairC:'#2a1a12',shirt:'#d8323f',pants:'#d8323f',scale:1.18,front:g=>{g.fillStyle='#fff';g.fillRect(184,0,16,384);g.font='900 74px Mont';g.textAlign='center';g.fillText('GYM',292,120)}});
 for(const a of c.arm)for(const x of[-.5,.5])box(a,.03,1.4,.2,'#fff',x,-.42,0,0);cyl(c.hd,.735,.735,.2,'#fff',0,.4,0,30);const w=grp(c.tilt,0,1.0,.62);cyl(w,.16,.16,.14,'#ffd23e',0,0,0,14).rotation.z=1.57;box(w,.12,.12,.22,'#ffd23e',0,.1,.12,.02);return c};
export const baby=(s,i)=>{const c=new Char(s,{skin:['#f1c49b','#8a5534','#d99a6c'][i%3],hair:'none',shirt:['#9fdcff','#ffd76e','#ffb3cf'][i%3],pants:'#ffffff',shoe:['#9fdcff','#ffd76e','#ffb3cf'][i%3],scale:.42,blush:1});c.hd.scale.setScalar(1.6);c.hd.position.y=1.05;const q=cyl(c.hd,.03,.09,.4,['#e0a04a','#1f1411','#6b2f1c'][i%3],0,.8,.1,8);q.rotation.x=.6;const p=cyl(c.hd,.2,.2,.08,['#ff6b8a','#4fb0ff','#57c98a'][i%3],0,-.2,.76,16);p.rotation.x=1.57;ball(c.hd,.09,'#fff',0,-.2,.84);return c};
export const sandwich=p=>{const g=grp(p),B='#d99a4e',b='#f6dcae';for(const y of[-.17,.17]){box(g,1.15,.16,.95,B,0,y,0,.06);box(g,1.05,.17,.85,b,0,y,0,.05)}const l=box(g,1.28,.06,1.08,'#58c04a',0,.06,0,.02);l.rotation.y=.06;box(g,1.1,.07,.95,'#ffcf3a',0,0,0,.01);box(g,1.12,.07,.92,'#e0453a',0,-.06,0,.02);return g};
