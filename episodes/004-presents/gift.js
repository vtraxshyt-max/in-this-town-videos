import {THREE,box,cyl,ball,grp,mat,glow,lerp,clamp} from './lib.js';
const ink='#1b1622';
export class Gift{constructor(p,o={}){this.o=o;this.root=grp(p);const b=this.b=grp(this.root),c=mat(o.c||'#e0323c',{emissive:o.e||'#30080a'}),r=mat(o.r||'#ffd23e',{emissive:'#4a3500'});
 for(const[x,z,w,d]of[[0,.96,2,.08],[0,-.96,2,.08],[.96,0,.08,2],[-.96,0,.08,2]])box(b,w,1.7,d,c,x,.85,z,.02);box(b,1.95,.1,1.95,c,0,.05,0,.02);box(b,1.8,.04,1.8,'#7a4a2b',0,.12,0,0);
 this.rib=[box(b,.3,1.72,.03,r,.62,.85,1.005,.01),box(b,.03,1.72,.36,r,1.005,.85,0,.01),box(b,.03,1.72,.36,r,-1.005,.85,0,.01)];
 const L=this.lid=grp(b,0,1.68,-1.0);const l=grp(L,0,0,1.0);box(l,2.2,.42,2.2,c,0,.18,0,.08);box(l,2.24,.44,.36,r,0,.185,0,.05);box(l,.36,.44,2.24,r,0,.185,0,.05);
 this.bow=grp(l,0,.42,0);for(const s of[-1,1]){const t=new THREE.Mesh(new THREE.TorusGeometry(.36,.13,10,22),r);t.position.set(s*.42,.2,0);t.rotation.z=s*.35;t.scale.set(1.2,.8,1.6);t.castShadow=true;this.bow.add(t)}ball(this.bow,.2,r,0,.12,0);
 this.hatP=grp(l,0,.4,0);
 const F=this.f=grp(b,0,1.0,1.02);this.eye=[-1,1].map(s=>{const e=grp(F,s*.4,.12,0);const w=ball(e,.25,mat('#fff',{emissive:'#666'}));w.scale.z=.4;const q=ball(e,.16,ink,0,0,.05);q.scale.z=.55;ball(q,.06,glow('#fff'),-.05,.07,.13);ball(q,.03,glow('#fff'),.05,-.05,.13);e.p=q;return e});
 this.cl=[-1,1].map(s=>{const m=new THREE.Mesh(new THREE.TorusGeometry(.19,.045,8,18,Math.PI),mat(ink));m.position.set(s*.4,.08,.06);F.add(m);return m});
 this.sm=new THREE.Mesh(new THREE.TorusGeometry(.17,.045,8,18,Math.PI),mat(ink));this.sm.position.set(0,-.24,.06);F.add(this.sm);
 this.op=ball(F,.2,mat('#5a1018'),0,-.36,.02);this.op.scale.z=.35;this.tg=box(F,.24,.36,.08,mat('#ff7f9a',{emissive:'#4a1520'}),0,-.52,.1,.04);
 for(const s of[-1,1]){const k=ball(F,.13,mat('#ff9aa8',{emissive:'#50202a'}),s*.72,-.18,0);k.scale.z=.2}
 this.leg=[-1,1].map(s=>{const g=grp(b,s*.5,.08,0);cyl(g,.13,.13,.6,'#2b2f3a',0,-.28,0,10);box(g,.42,.24,.62,'#fff',0,-.55,.1,.09);return g});
 this.arm=[-1,1].map(s=>{const g=grp(b,s*1.02,.95,.35);cyl(g,.09,.09,.8,'#2b2f3a',0,-.38,0,8);ball(g,.19,'#fff',0,-.82,0);return g});
 this.tail=grp(b,0,.6,-1.0);const t=box(this.tail,.26,.95,.08,r,0,.4,-.15,.03);t.rotation.x=-.4;
 this.tag=grp(b,-.75,1.45,1.08);const q=box(this.tag,.5,.32,.04,'#fff6dc',0,-.2,0,.03);q.rotation.z=.2;
 this.at(0,0)}
 at(x,z,ry=0,y=0,leg=1){this.root.visible=true;this.root.position.set(x,y,z);this.root.rotation.set(0,ry,0);this.root.scale.setScalar(this.o.s||1);this.lg=leg;this.b.position.set(0,.6*leg,0);this.b.rotation.set(0,0,0);this.b.scale.set(1,1,1);this.leg.forEach(l=>{l.visible=leg>.02;l.scale.setScalar(Math.max(.01,leg));l.rotation.set(0,0,0)});this.arm.forEach((a,i)=>{a.visible=leg>.02;a.scale.setScalar(Math.max(.01,leg));a.rotation.set(0,0,(i?1:-1)*.35)});this.lid.rotation.x=0;this.lid.position.y=1.68;this.tail.rotation.z=0;return this.face('happy')}
 face(e,look=0,up=0){const c=e=='sleep'||e=='joy';this.eye.forEach(x=>{x.visible=!c;x.scale.setScalar(e=='shock'?1.25:1);x.p.position.x=look*.08;x.p.position.y=up*.07});this.cl.forEach(m=>{m.visible=c;m.rotation.z=e=='sleep'?Math.PI:0});const o=e=='open'||e=='shock'||e=='pant'||e=='joy';this.op.visible=o;this.op.scale.y=e=='shock'?.8:1;this.tg.visible=e=='pant';this.sm.visible=!o;this.sm.rotation.z=e=='sad'?0:Math.PI;this.sm.position.y=e=='sad'?-.42:-.24;return this}
 run(t,f=15,h=.32){const s=Math.sin(t*f);this.leg[0].rotation.x=s*1.0;this.leg[1].rotation.x=-s*1.0;this.arm[0].rotation.x=-s;this.arm[1].rotation.x=s;const u=Math.abs(Math.cos(t*f));this.b.position.y+=u*h;this.b.rotation.z=s*.07;this.b.scale.set(1-.05*u,1+.08*u,1-.05*u);this.lid.position.y=1.68+.1*u;return this}
 idle(t,k=0){const q=1+.025*Math.sin(t*4+k);this.b.scale.set(1/q,q,1/q);this.b.rotation.z=.03*Math.sin(t*2.3+k);return this}
 shiver(t,a=1){this.b.position.x=Math.sin(t*52)*.035*a;this.b.rotation.z=Math.sin(t*47)*.02*a;return this}
 arms(l,r){this.arm[0].rotation.set(l[0],0,-l[1]);this.arm[1].rotation.set(r[0],0,r[1]);return this}
 wag(t,f=17){this.tail.rotation.z=Math.sin(t*f)*.7;return this}}
