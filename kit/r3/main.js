import {THREE,Char,box,cyl,ball,grp,tex,plane,text,mat,glow,clamp,lerp,ss,pop,bootMesh,sneakMesh,dog} from './lib.js';
import {street,church,resto,outside,sign,heli} from './sets.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||1080),H=W*16/9;
const TM=await (await fetch('timing.json')).json();const E=t=>t-TM.cuts.reduce((s,[a,b])=>s+clamp(t-a,0,b-a),0);
const ff=new FontFace('Mont','url(node_modules/@fontsource/montserrat/files/montserrat-latin-900-normal.woff2)');await ff.load();document.fonts.add(ff);
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.NoToneMapping;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;document.body.append(cv);const g2=cv.getContext('2d');
const cam=new THREE.PerspectiveCamera(65,9/16,.1,600);let sc,shake=0;
const C=(p,t,f=65,roll=0)=>{cam.position.set(...p);cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.fov=f;cam.lookAt(...t);cam.updateProjectionMatrix();if(sc.sun){sc.sun.target.position.set(t[0],0,t[2]);sc.sun.position.set(t[0]+sc.sunOff[0],sc.sunOff[1],t[2]+sc.sunOff[2])}};
const mix=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
/* cast */
const tee=(g)=>{g.strokeStyle='#c9c4b8';g.lineWidth=10;g.beginPath();g.arc(192,-20,90,0,3.2);g.stroke()};
const drape=(g)=>{g.fillStyle='#34343c';g.beginPath();g.moveTo(110,0);g.lineTo(192,170);g.lineTo(274,0);g.fill();g.strokeStyle='#0c0c10';g.lineWidth=9;g.beginPath();g.moveTo(110,0);g.lineTo(192,170);g.lineTo(274,0);g.moveTo(192,170);g.lineTo(230,384);g.stroke();g.strokeStyle='#d9d9e0';g.lineWidth=7;g.setLineDash([12,8]);g.beginPath();g.moveTo(203,180);g.lineTo(241,384);g.stroke()};
const D={hero:{skin:'#8a5534',hair:'dreads',hairC:'#1f1411',shirt:'#24242b',front:drape,pants:'#3a3a44'},
 f1:{skin:'#f1c49b',hair:'spiky',hairC:'#d8632a',shirt:'#f3f0e8',short:1,front:tee,pants:'#9aa3b2'},
 f2:{skin:'#5f3a26',hair:'afro',hairC:'#17100d',shirt:'#f3f0e8',short:1,front:tee,pants:'#9aa3b2',beard:1},
 f3:{skin:'#e2a878',hair:'flat',hairC:'#f0cf62',browC:'#a37a22',shirt:'#f3f0e8',short:1,front:tee,pants:'#9aa3b2'},
 gran:{skin:'#a06a45',hair:'bun',hairC:'#e4e4ea',browC:'#b9b9c4',old:1,shirt:'#7a5cc0',pants:'#5a4391',legs:'sneak',front:g=>{for(let i=0;i<26;i++){const x=(i*97)%370+8,y=(i*61)%370+8;g.fillStyle=['#ffd1e8','#fff','#ffe27a'][i%3];for(let k=0;k<5;k++){g.beginPath();g.arc(x+Math.cos(k*1.26)*9,y+Math.sin(k*1.26)*9,7,0,7);g.fill()}}g.fillStyle='#fff';for(let i=0;i<9;i++){g.beginPath();g.arc(100+i*23,40+Math.sin(i/8*3.14)*42,13,0,7);g.fill()}}},
 mom:{skin:'#94603d',hair:'long',hairC:'#2a1710',shirt:'#f3f0e8',pants:'#4a4f6b',blush:1},
 dad:{skin:'#7b4a2d',hair:'short',hairC:'#1b1210',shirt:'#f3f0e8',front:tee,pants:'#4a4f6b',beard:1},
 pastor:{skin:'#e9b78e',hair:'short',hairC:'#8d8d95',shirt:'#17171c',pants:'#17171c',old:1,front:g=>{g.fillStyle='#fff';g.fillRect(150,0,84,40);g.fillStyle='#7a2fb0';g.fillRect(70,0,50,384);g.fillRect(264,0,50,384);g.fillStyle='#ffcf4a';for(const x of[84,278]){g.fillRect(x+7,250,8,60);g.fillRect(x-7,268,36,8)}}},
 mail:{skin:'#f0c39a',hair:'cap',hairC:'#2f66c4',browC:'#6a4426',beard:1,shirt:'#5b93e6',short:1,pants:'#2c4a86',front:g=>{g.fillStyle='#fff';g.fillRect(225,80,110,60);text(g,'MAIL',280,112,36,'#2c4a86');g.fillStyle='#2f5fae';g.fillRect(186,0,12,384)}},
 date:{skin:'#d99a6c',hair:'curly',hairC:'#6b2f1c',shirt:'#fff',pants:'#2f3350',blush:1}};
const mk=(s,k,x={})=>new Char(s,{...D[k],...x});
const extra=(s,i,x={})=>new Char(s,{skin:['#f1c49b','#8a5534','#d99a6c','#5f3a26'][i%4],hair:['short','curly','long','flat','spiky','bun','afro'][i%7],hairC:['#2a1a12','#6b2f1c','#e0b04a','#17100d','#b8482a'][i%5],...x});
/* STREET */
const S=street();const sh=mk(S,'hero'),s1=mk(S,'f1'),s2=mk(S,'f2'),s3=mk(S,'f3'),four=[sh,s1,s2,s3];four.forEach(c=>c.setLegs('stub'));
function garment(n,c1,c2,seed){const g=grp(S),cs=[];for(let i=0;i<n;i++){const c=extra(g,seed+i,{shirt:c1,pants:['#3b4252','#6b4a3a','#4a6b5a'][i%3]});cs.push(c);c.arm[0].visible=i==0;c.arm[1].visible=i==n-1}
 const b=grp(g);const w=n*2.15+.1;for(let i=0;i<5;i++)box(b,w,.48,1.3,i%2?c2:c1,0,2.2+i*.42,0,.12);const L=tex(1024,256,x=>{x.lineWidth=34;x.lineJoin='round';x.strokeStyle='#fff';x.font='900 160px Mont';x.textAlign='center';x.textBaseline='middle';x.strokeText('WE SHARE',512,134);text(x,'WE SHARE',512,134,160,'#1b2550');});plane(b,w*.62,1.1,L,0,3.1,.68,{lit:1});
 return{g,cs,go(x,z,ry,t,mv=1){g.position.set(x,0,z);g.rotation.y=ry;cs.forEach((c,i)=>{c.at((i-(n-1)/2)*2.15,0);if(mv)c.walk(t,8,.55);c.head.rotation.z=Math.sin(t*5+i*1.4)*.09;c.arm[0].rotation.z=-.3;c.arm[1].rotation.z=.3});b.position.y=mv?Math.abs(Math.cos(t*8))*.16-.05:0;b.rotation.z=Math.sin(t*8)*.012}}}
const G1=garment(4,'#ff5a4d','#ffffff',0),G2=garment(2,'#2f7de8','#ffe23b',4),G3=garment(3,'#22b573','#d9ffe9',7);
// one shared hat
const hatG=grp(S),hatC=[0,1,2].map(i=>extra(hatG,i+2,{shirt:'#ffb52e',pants:'#6d4bd1',hair:'short'}));cyl(hatG,4.1,4.4,.25,'#6d4bd1',0,6.05,0,36);cyl(hatG,2.5,2.9,1.8,'#6d4bd1',0,7,0,36);cyl(hatG,2.95,2.95,.4,'#ffb52e',0,6.4,0,36);hatG.children.forEach(m=>{if(m.isMesh)m.castShadow=false});
sign(S,-6.7,-3,.25,4.4,4.4,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#2454c8';g.beginPath();g.moveTo(150,110);g.lineTo(215,85);g.quadraticCurveTo(256,125,297,85);g.lineTo(362,110);g.lineTo(410,190);g.lineTo(350,220);g.lineTo(340,185);g.lineTo(340,340);g.lineTo(172,340);g.lineTo(172,185);g.lineTo(162,220);g.lineTo(102,190);g.fill();text(g,'MINE',256,240,56,'#fff');g.strokeStyle='#e0252b';g.lineWidth=36;g.beginPath();g.arc(256,215,175,0,7);g.moveTo(132,339);g.lineTo(380,91);g.stroke();g.fillStyle='#e0252b';g.fillRect(0,412,w,100);text(g,'GROUP CLOTHES ONLY',256,464,40,'#fff',480)},7.2);
const rule=sign(S,-3.4,-29,0,6.2,5.2,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#e0252b';g.fillRect(0,0,w,92);text(g,'BOOT SCHEDULE',256,48,52,'#fff',480);[['MON','FRIEND 2'],['TUE','FRIEND 1'],['WED','FRIEND 3'],['THU','ME']].forEach((r,i)=>{g.fillStyle=i%2?'#e8eefc':'#fff';g.fillRect(0,92+i*62,w,62);text(g,r[0],100,125+i*62,40,'#2454c8');text(g,r[1],330,125+i*62,40,'#1b1d28')});g.fillStyle='#ffd21f';g.fillRect(0,342,w,100);text(g,'GIVE IT BACK!',256,390,60,'#1b1d28',480)},7.4);
const mail=mk(S,'mail'),dg=dog(S);const bag=box(mail.tilt,.7,1.5,1.7,'#8a5a35',1.15,.1,.1,.1);bag.visible=true;const strap=box(mail.tilt,.22,2.9,1.08,'#6b3f22',0,1,0,.03);strap.rotation.z=.75;strap.scale.z=1.02;
const leash=cyl(S,.05,.05,1,'#e2b23c');function link(m,a,b){const v=new THREE.Vector3().subVectors(b,a);m.position.copy(a).addScaledVector(v,.5);m.scale.y=v.length();m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),v.normalize())}
const stars=[0,1,2,3,4].map(()=>{const m=new THREE.Mesh(new THREE.OctahedronGeometry(.2),glow('#fff7b0'));S.add(m);return m});
const bg=[0,1,2,3].map(i=>extra(S,i+3,{shirt:i<2?'#ff8ac4':'#ffd84a',pants:i<2?'#ff8ac4':'#ffd84a'}));
/* CHURCH */
const K=church();const kg=mk(K,'gran'),km=mk(K,'mom').jacket(),kd=mk(K,'dad'),kp=mk(K,'pastor'),kh=mk(K,'hero');kd.shades(.72);
const cong=[];for(let r=0;r<6;r++)for(const x of[-9.6,-7,-4.6,4.6,7,9.6]){if((r*3+x*10|0)%4==0)continue;const i=cong.length,cl=['#3f8fd8','#e0843a','#43a66a','#c04f7c'][(r+(x>0))%4];const c=extra(K,i*3+r,{shirt:cl,pants:'#3b4252'});c.x0=x;c.z0=-12+r*4.6;cong.push(c)}
const sq=[0,1,2].map(i=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(2.6,1),new THREE.MeshBasicMaterial({map:tex(520,200,g=>{g.lineJoin='round';g.font='900 120px Mont';g.textAlign='center';g.lineWidth=26;g.strokeStyle='#1b1020';g.strokeText('squeak!',260,130);g.fillStyle='#ffe23b';g.fillText('squeak!',260,130)}),transparent:true,depthTest:false}));m.renderOrder=9;K.add(m);return m});
/* RESTAURANT */
const N=resto();const nh=mk(N,'hero').setLegs('boots'),nd=mk(N,'date').jacket(),n1=mk(N,'f1',{hair:'towel',hairC:'#a9d6f2',browC:'#d8632a',shirt:'#f1c49b',front:null}),n2=mk(N,'f2',{hair:'towel',hairC:'#a9d6f2',browC:'#17100d',shirt:'#5f3a26',front:null}),n3=mk(N,'f3',{hair:'towel',hairC:'#a9d6f2',shirt:'#e2a878',front:null});
const tow=[n1,n2,n3];tow.forEach(c=>{c.towel();c.setLegs('stub')});
const diners=[[-9,-6.6,0],[9,-6.6,0]].map((p,i)=>{const c=extra(N,i*2+1,{shirt:'#4fa3a5',pants:'#4fa3a5'});c.p=p;return c});
const nhe=heli(N);const dustN=[],mkDust=(s,a,n,c='#e9dcc8')=>{for(let i=0;i<n;i++){const m=ball(s,.7,new THREE.MeshLambertMaterial({color:c,transparent:true,opacity:.8}),0,0,0);m.castShadow=false;a.push(m)}};mkDust(N,dustN,18);
const dust=(a,x,z,t,t0,r=5)=>a.forEach((m,i)=>{const k=(t-t0)/1.1,an=i/a.length*6.283+.3*(i%3);m.visible=k>0&&k<1;if(!m.visible)return;const e=1-(1-k)**3,q=r*(.6+.4*(i%3)/2);m.position.set(x+Math.cos(an)*q*e,.4+e*(1+i%3*.6),z+Math.sin(an)*q*e*.8);m.scale.setScalar((.6+e*1.3));m.material.opacity=.75*(1-k)});
/* OUTSIDE */
const O=outside();const oh=mk(O,'hero').setLegs('boots'),od=mk(O,'date').jacket(),og=mk(O,'gran');og.shades(.72);const dustO=[];mkDust(O,dustO,26,'#cfcbe0');
const shd=new THREE.Mesh(new THREE.CircleGeometry(1,48),new THREE.MeshBasicMaterial({color:'#05040f',transparent:true,opacity:.7,depthWrite:false}));shd.rotation.x=-Math.PI/2;shd.position.y=.14;O.add(shd);
const ot=['f1','f2','f3'].map(k=>{const c=mk(O,k,{hair:'towel',hairC:'#a9d6f2',browC:D[k].hairC,shirt:D[k].skin,front:null});c.towel();c.setLegs('stub');return c});
const skD=new THREE.Color(D.date.skin),skP=new THREE.Color('#f4f6ff');

const spk=(a,b)=>t=>t>E(a)&&t<E(b);
const bgStreet=t=>{S.car.position.set(7,0,-90+t*9%130);S.car2.position.set(13.5,0,30-(t*8+40)%130);S.car2.rotation.y=Math.PI;S.clouds.forEach((c,i)=>c.position.x=-70+i*22+t*.6);
 bg[0].at(-5.5,-44+t*.8).walk(t,6,.5).face('happy');bg[1].at(-3,-44+t*.8).walk(t+.2,6,.5).face('happy');bg[2].at(20,-10+t).walk(t,6,.5);bg[3].at(22.5,-10+t).walk(t+.3,6,.5);stars.forEach(s=>s.visible=false);mail.root.visible=dg.g.visible=leash.visible=false;bg[0].root.visible=bg[1].root.visible=true;FW.visible=false;four.forEach(c=>c.root.visible=false);G1.g.visible=G2.g.visible=G3.g.visible=hatG.visible=false};
const FW=grp(S);box(FW,10.4,4,2,'#c8694f',-3,2,-.6,.05);box(FW,10.8,.4,2.4,'#f1e2cf',-3,4,-.6,.08);for(let y=0;y<4;y++)for(let x=0;x<6;x++)box(FW,1.5,.06,.05,'#e6a48f',-7.2+x*1.75+(y%2)*.6,.6+y*.9,.42,0);
const fourUp=(z,t)=>{FW.visible=true;four.forEach((c,i)=>{c.root.visible=true;c.at([-5.15,-.85,-5.15,-.85][i],i<2?2.6:-.4,0,i<2?0:4.2).idle(t,i*2)})};
const swap=(t,seq)=>{let who=0,ta=-9;for(const[a,i]of seq)if(t>=a){who=i;ta=a}four.forEach((c,i)=>{c.setLegs(i==who?'boots':'stub');c.body.position.y=c.lift;if(i==who){const k=pop(ta,t,.32);c.body.position.y=lerp(-1,.55,k)+Math.sin(clamp((t-ta)/.32)*3.14)*.5;c.arms([-2.7*k,0,.3],[-2.7*k,0,.3]).face('happy')}else c.face(i==(who+3)%4&&t-ta<.5?'sad':'neutral',Math.sign(who-i)*.8)});return who};
const restoBase=t=>{N.red.intensity=N.blue.intensity=0;N.win0.material.color.set('#1d2a5c');N.win1.material.color.set('#1d2a5c');N.door.rotation.set(0,0,0);N.door.position.set(0,0,-8.9);tow.forEach(c=>c.root.visible=false);nhe.visible=false;dustN.forEach(m=>m.visible=false);N.clock.visible=false;N.key.intensity=60;N.sun.intensity=1.5;N.night.visible=true;nh.root.visible=nd.root.visible=true;
 nh.at(-3.15,.75,.72,-.35).sit().idle(t);nd.at(3.15,.75,-.72,.2).sit().idle(t,2);nh.legs.forEach((l,i)=>{l.rotation.x=-1.25;l.rotation.z=(i?1:-1)*.1});nh.arms([-.9,0,-.2],[-.9,0,-.2]);nd.arms([-.9,0,-.2],[-.9,0,-.2]);nh.face('happy',.5);nd.face('happy',-.5);
 diners.forEach((c,i)=>c.at(c.p[0],c.p[1],0,.1).sit().idle(t,i).arms([-1,0,-.1],[-1,0,-.1]))};
const cA=new THREE.Color(),police=(t,k=1)=>{const f=.5+.5*Math.sin(t*9.4);N.red.intensity=lerp(30,190,f)*k;N.blue.intensity=lerp(240,30,f)*k;N.win0.material.color.set('#2a2050').lerp(cA.set('#ff3040'),f);N.win1.material.color.set('#3060ff').lerp(cA.set('#2a2050'),f);N.key.intensity=36;N.sun.intensity=1.05};
const clock=(t,a,v)=>{N.clock.visible=true;N.clock.position.set(0,40,0);N.setClock(v,'#ff3b48');const k=pop(a,t,.25);C([Math.sin(t*50)*.05*(1-clamp((t-a)*4)),40,lerp(8.6,10.6,k)],[0,40,0],62)};
const outBase=t=>{shd.visible=false;og.root.visible=false;ot.forEach((c,i)=>{c.root.visible=false});dustO.forEach(m=>m.visible=false);od.root.visible=false;oh.root.visible=true;od.skinM.color.copy(skD);od.o.skin=D.date.skin;O.mark.visible=true};
const fallen=(t,look=0)=>{oh.at(0,3.4);oh.body.rotation.x=1.45;oh.body.position.set(0,.75,0);oh.head.rotation.x=-1.55;oh.head.rotation.y=look;oh.arms([-2.7,0,.5],[-2.7,0,.5]);oh.legs[0].rotation.z=-.12;oh.legs[1].rotation.z=.12};
const dateDoor=(t,x=-2.6,z=2.2)=>{od.root.visible=true;od.at(x,z,.25).idle(t,1).face('worry')};
const granStand=(t)=>{og.root.visible=true;og.at(0,11.6,Math.PI).idle(t*.5);og.face('stern')};
const towelsDoor=t=>ot.forEach((c,i)=>{c.root.visible=true;c.at(5.4+i*2.3,2.0,-.45).idle(t,i).face('worry',-.6)});

const shots=[
[0,S,(t,u)=>{G1.g.visible=G2.g.visible=G3.g.visible=true;const z=-6+t*2.6;G1.go(-3,z,0,t);G1.cs.forEach((c,i)=>c.face(t<.9?['happy','neutral','happy','smirk'][i]:['happy','happyclosed','neutral','happy'][i],[.5,0,0,-.5][i]));G2.go(-4.6,z-13,0,t+.3);G2.cs.forEach(c=>c.face('happy'));G3.go(-2.6,z-24,0,t+.5);
  const p=mix([-2.6,3.6,z+10.6],[-1.5,6.0,z+12.8],ss(0,2.2,t));C(p,[-2.9,lerp(4.1,4.2,ss(0,1.9,t)),z],70)}],
[E(4.5),S,(t,u)=>{hatG.visible=G2.g.visible=G3.g.visible=true;const q=t-E(4.5);hatG.position.set(-3.2,Math.abs(Math.sin(t*7))*.14,4);hatC.forEach((c,i)=>{c.at((i-1)*2.35,0).idle(t,i).face(['happyclosed','happy','smirk'][i],[.6,0,-.6][i]);c.arms(i==0?[-2.9,0,.1]:0,i==2?[-2.9,0,.1]:0)});G2.go(4.9-9.7,-7+q*1.5,.1,t);G2.cs.forEach(c=>c.face('happy'));G3.go(-1.2,-15+q*2,0,t);
  C(mix([-6.8,6.6,15.4],[1,6.2,13.6],ss(0,1.7,q)),[-3.1,4.6,3],70)}],
[E(6.2),S,(t)=>{fourUp(2,t);swap(t,[[0,0]]);sh.arms([-.3,0,.2],[-2.6,0,.2]);sh.face('happy');s1.face('happy');s2.face('smirk');s3.face('happy');const k=ss(E(6.2),E(9.3),t);C(mix([-4.6,5.4,10.4],[-3,6.0,14.9],k),mix([-4.8,4.4,2],[-3,4.9,1],k),66)}],
[E(9.4),S,(t)=>{fourUp(2,t);swap(t,[[0,0]]);sh.face('smirk');[s1,s2,s3].forEach(c=>{c.face('neutral',-.9);c.head.rotation.x=.35});const k=ss(E(10.1),E(10.7),t);C(mix([-3,6,14.7],[-3.4,2.1,8.6],k),mix([-3,4.9,1],[-5.0,.75,2.6],k),66)}],
[E(11.45),S,(t)=>{fourUp(2,t);swap(t,[[0,0],[E(11.65),1],[E(12.05),2],[E(12.45),3],[E(12.85),0]]);C([-3,6.2,lerp(15.4,14.6,ss(E(11.4),E(13.4),t))],[-3,5,1],66)}],
[E(14.6),K,(t)=>{kF(t,'fam');const k=ss(E(14.6),E(16.3),t);C(mix([0,8.2,13.5],[0,5.8,5.8],k),mix([0,3.8,-8],[0,3.6,-6],k),66)}],
[E(16.3),K,(t)=>{kF(t,'fam');const a=ss(E(17.05),E(17.35),t),b=ss(E(17.85),E(18.15),t),c=ss(E(18.55),E(18.95),t);let x=lerp(lerp(-2.9,0,a),2.9,b);C(mix([x*.9,4.7,-.4],[0,4.3,5.4],c),mix([x,4.0,-6],[0,3.5,-6],c),66)}],
[E(20.25),K,(t)=>{kF(t,'walk');const z=kg.root.position.z;const k=ss(E(21.2),E(21.9),t);C(mix([1.2,4.9,z-7.6],[1.5,1.3,z-5.2],k),mix([0,3.9,z],[0,.9,z],k),68)}],
[E(23.0),K,(t)=>{kF(t,'pastor');C([lerp(1.1,.5,ss(E(23),E(24.4),t)),6.0,lerp(-10.8,-12.6,ss(E(23),E(24.4),t))],[0,5.7,-20],62)}],
[E(24.35),K,(t)=>{kF(t,'freeze');C([.9,3.3,-6.3],[0,3.3,0],64)}],
[E(25.7),S,(t)=>{mail.root.visible=dg.g.visible=leash.visible=true;const q=t-E(26.75),z=-2+q*2.4;mail.at(-4.4,z).walk(t,7,.55).face(q>1.1?'sad':'happy',q>1.1?.7:0);mail.arm[1].rotation.x=-.5;mail.arm[1].rotation.z=.25;dogP(t,-1.5,z+.6,8);C(mix([-1.2,5.2,z+8.5],[-1.8,4.4,z+9.4],ss(0,2.4,q)),[-3,3.1,z],66)}],
[E(29.3),S,(t)=>{mail.root.visible=dg.g.visible=leash.visible=true;const q=t-E(29.3);mail.at(-4.6,4).idle(t).face('sad',.8);dogP(t,-1.5,5.6,0);dg.h.rotation.y=Math.sin(q*2)*.25;dg.h.rotation.x=-.12;stars.forEach((s,i)=>{const k=((q*1.4+i*.37)%1);s.visible=true;s.position.set(-1.5+Math.cos(i*2.2)*1.7,2.6+Math.sin(i*1.9)*1.1,6.8);s.scale.setScalar(Math.sin(k*3.14)*1.2+.01);s.rotation.y=t*4});C(mix([-.3,3.0,12.4],[-1.0,2.5,10.6],ss(0,1.4,q)),[-1.7,2.55,5.6],58)}],
[E(30.95),S,(t)=>{bg[0].root.visible=bg[1].root.visible=false;sh.root.visible=true;sh.setLegs('boots');sh.at(-1.2,-25.6,.05).idle(t);const q=t-E(30.95);sh.talk(t,true,'talk','neutral');const p=ss(0,.3,q);sh.arms([-1.2-1.5*p,0,.35],[-.1,0,.1]);if(t>E(32.5)){sh.talk(t,t<E(34.5),'talkangry','stern');sh.arms([-2.7,0,.35],[-1.5-.15*Math.sin(t*14),-.2,-.1])}const k=ss(E(32.35),E(32.75),t);C(mix([-2.6,5.6,-15.2],[-1.9,5.3,-18.4],k),mix([-2.7,5.2,-27],[-2.1,5.3,-27],k),66)}],
[E(36.7),N,(t)=>{restoBase(t);nd.talk(t,t<E(37.8),'talk','happy',-.5);const k=ss(E(36.7),E(38.7),t);C(mix([0,7.4,12.4],[0,5.7,10.6],k),[0,4.0,0],74)}],
[E(38.85),N,(t)=>{restoBase(t);nh.face('smirk',.3);const k=ss(E(39.4),E(40.2),t);C(mix([-1.0,4.9,6.9],[-3.2,2.9,9.2],k),mix([-2.7,4.5,.7],[-1.9,.9,2.6],k),60)}],
[E(41.6),N,(t)=>{restoBase(t);const q=t-E(41.9);nh.face(q<.25?'happy':'worry',0);nh.head.rotation.y=-.55;C([-1.9,4.75,lerp(5.4,4.3,ss(-.2,.9,q))],[-2.95,4.55,.7],56)}],
[E(43.0),N,(t)=>{restoBase(t);clock(t,E(43.0),'8:01')}],
[E(44.2),N,(t)=>{restoBase(t);police(t);nh.face('shock',.4).head.rotation.y=-.2;nd.face('shock',-.4).head.rotation.y=.2;C([0,5.3,lerp(10.8,10.0,ss(E(44.2),E(45.1),t))],[0,4.3,0],72)}],
[E(45.05),N,(t)=>{restoBase(t);clock(t,E(45.05),'8:02')}],
[E(46.2),O,(t)=>{outBase(t);oh.root.visible=false;const q=t-E(46.2);ohel.visible=ohel2.visible=true;ohel.position.set(lerp(-9,-2.4,ss(0,1.2,q)),19+Math.sin(t*3)*.3,3);ohel.rotation.set(.1,.5,-.12);ohel2.position.set(lerp(15,6,ss(0,1.3,q)),27,-3);ohel2.rotation.set(.1,-.5,.12);ohel.rotor.rotation.y=t*31;ohel2.rotor.rotation.y=t*29;C([lerp(1,-.5,q),2.2,24],[0,15,0],72)}],
[E(47.3),N,(t)=>{restoBase(t);police(t);clock(t,E(47.3),'8:03')}],
[E(48.45),N,(t)=>{restoBase(t);police(t,.8);const tk=E(49.5),q=t-tk;nh.face(q>0?'shock':'worry',0);nd.face(q>0?'shock':'worry',0);nh.root.rotation.y=q>0?.35:.72;nd.root.rotation.y=q>0?-.35:-.72;
  if(q<0){const b=Math.max(0,Math.sin(t*18))*.05;N.door.rotation.x=b}else{const k=clamp(q/.42);N.door.rotation.x=k*k*1.52;N.door.position.set(0,.2+Math.sin(k*3.14)*.8,-8.9+k*1.4);shake=.35*Math.max(0,1-q/.6)}
  dust(dustN,0,-5.5,t,tk+.3,5);tow.forEach((c,i)=>{c.root.visible=q>-.1;const m=ss(.45,1.6,q);c.at([0,-2.4,2.4][i]*lerp(.45,1,m),lerp(-10.6,[-4.6,-5.6,-5.6][i],m),0,Math.abs(Math.sin(q*9+i))*.5*(1-ss(1.5,1.9,q)));c.face('angry');c.arms([-.4,0,.55],[-.4,0,.55]);if(i==0&&q<.5)c.legs[1].rotation.x=-1.5});
  const k=ss(.5,1.7,q);C(mix([0,6.4,10.2],[0,8.0,4.6],k),mix([0,4.3,-6],[0,1.6,-5],k),lerp(70,66,k))}],
[E(53.7),N,(t)=>{resB(t);n1.talk(t,spk(53.8,55.75)(t),'talkangry','angry');n1.arms([-.5,0,.6],[-1.55+Math.sin(t*16)*.12,0,-.1]);C([lerp(.9,.5,ss(E(53.7),E(55.7),t)),4.3,lerp(.6,-.2,ss(E(53.7),E(55.7),t))],[0,3.7,-4.6],60)}],
[E(56.5),N,(t)=>{resB(t);standH(t);N.sun.intensity=2.8;N.key.intensity=95;nh.talk(t,spk(56.8,58.0)(t),'talk','worry');nh.arms([-1.0,0,.75],[-1.0,0,.75]);C([.7,5.3,-3.4],[-.9,4.9,2.2],62)}],
[E(58.9),N,(t)=>{resB(t);const q=t-E(59.35);n1.talk(t,spk(59.36,61.5)(t),'talkangry','angry');const tg=t>E(59.9)?1:0;n1.arms([-.85*tg-.2,0,-.35*tg+.1],[-.85*tg-.2,0,-.35*tg+.1]);n1.tilt.rotation.z=Math.sin(t*11)*.05;const z=ss(E(60.75),E(60.95),t);C(mix([-.6,4.3,.7],[-.2,4.2,-.9],z),mix([0,3.3,-4.6],[0,3.3,-4.6],z),60);shake=z*.05}],
[E(61.85),O,(t)=>{outBase(t);const q=t-E(63.6);const zz=.2+clamp((q)/3.2,0,1)*3.0;const f=5.2;oh.at(0,zz).walk(t,f,.62).face(q<.9?'shock':'worry');oh.tilt.rotation.x=.28;oh.arms([Math.sin(t*f)*1-.6,0,.2],[-Math.sin(t*f)*1-.6,0,.2]);C(mix([1.5,3.1,8.4],[2.6,2.2,9.6],ss(0,3,q)),mix([0,4.3,.5],[.3,3.2,3],ss(.5,3,q)),68)}],
[E(66.8),O,(t)=>{outBase(t);const q=t-E(67.25),k=clamp(q/.5),z0=3.2;if(q<.5){oh.at(0,z0);oh.face('shock');oh.body.rotation.x=1.45*k*k;oh.body.position.y=lerp(.55,.75,k)+Math.sin(k*3.14)*.7;oh.body.position.z=k*.2;oh.arms([-2.7*k,0,.5],[-2.7*k,0,.5]);oh.head.rotation.x=-1.55*k}else{fallen(t);oh.face(q<1?'blink':'sad')}shake=q>.5?.28*Math.max(0,1-(q-.5)/.4):0;dust(dustO,0,6,t,E(67.25)+.48,3.4);dateDoor(t,-2.8,1.6);C(mix([3.4,5.6,15.4],[2.4,5.0,14.6],ss(0,1.8,q)),[.9,1.7,5],62)}],
[E(69.0),O,(t)=>{outBase(t);fallen(t);const q=t-E(69.7),L=E(70.73);oh.face(q>.1?'shock':'worry');dateDoor(t,-2.8,1.6);od.face('shock');shd.visible=true;const k=ss(E(69.6),L,t);shd.position.set(0,.14,11-k*.6);shd.scale.set(.5+k*4.2,.5+k*4.2,1);shd.material.opacity=.75*k;
  if(t<L-.0){C(mix([1.7,6.8,18],[1.2,6,17],k),[.2,1.4,8],62)}else{const e=t-L;granStand(t);const sq2=Math.max(0,1-e/.35);og.root.scale.set(1+sq2*.25,1-sq2*.3,1+sq2*.25);og.arms([-.2,0,.9-.6*ss(0,.5,e)],[-.2,0,.9-.6*ss(0,.5,e)]);shd.position.z=11.6;shd.scale.setScalar(2.4);shd.material.opacity=.45;dust(dustO,0,11.6,t,L,6);shake=.5*Math.max(0,1-e/.5);oh.face('shock');C([3.5,3.0,1.2+ss(0,1,e)*.6],[-.2,3.3,11.6],66)}}],
[E(72.05),O,(t)=>{outBase(t);granStand(t);oh.root.visible=false;const q=t-E(72.05);og.legs[1].rotation.x=-Math.max(0,Math.sin(q*9))*.22;C(mix([1.6,1.3,5.6],[1.1,1.2,6.8],ss(0,1.4,q)),[0,.7,11.4],58)}],
[E(73.45),O,(t)=>{outBase(t);granStand(t);oh.root.visible=false;const q=t-E(73.45);C([.25,5.35,lerp(6.9,7.7,ss(0,1.2,q))],[0,5.05,11.6],48);const sh2=og.sh;sh2.position.y=.1+Math.sin(ss(.1,.5,q)*3.14)*.0}],
[E(74.95),O,(t)=>{outBase(t);granStand(t);oh.root.visible=false;const q=t-E(74.95);og.arms([.1,0,.85],[.1,0,.85]);C(mix([-1.6,.9,4.4],[1.3,1.1,4.0],ss(0,1.6,q)),[0,4.0,11.6],64)}],
[E(76.1),O,(t)=>{outBase(t);fallen(t);oh.face('worry');granStand(t);og.head.rotation.y=.45;og.face('stern');const q=t-E(77.0);towelsDoor(t);if(q<-.12){oh.root.visible=false;C([-.8,5.2,6.0],[0,4.9,11.6],56)}else{dateDoor(t,-2.4,2.4);od.face('shock');C([-1.3,5.3,lerp(9.8,8.8,ss(0,.7,q))],[-2.2,4.7,2.4],58)}}],
[E(77.7),O,(t)=>{outBase(t);granStand(t);const q=t-E(78.35);if(q<-.1){oh.root.visible=false;og.head.rotation.x=.3;C([.5,2.2,6.2],[0,4.6,11.6],58)}else{fallen(t);oh.face('worry');og.root.visible=false;dateDoor(t,-3,1.4);C([.7,5.0,lerp(15.4,14.4,ss(0,.6,q))],[0,1.3,7.4],56)}}],
[E(78.9),O,(t)=>{outBase(t);granStand(t);oh.root.visible=false;const q=t-E(79.5),k=pop(0,q,.3);og.face('angry');og.arms([.0,0,.15],[-1.55*k,-.0,.12*k]);if(t<E(80.55)){C(mix([2.3,4.7,5.4],[-1.7,4.5,5.6],ss(-.3,.9,q)),[-.3,4.4,11.4],62)}else{dateDoor(t,-2.4,2.4);od.face('shock');const z=pop(0,t-E(80.6),.3);C([-1.9,4.2,lerp(9.5,7.2,z)],[-2.35,3.75,2.4],56)}}],
[E(82.2),O,(t)=>{outBase(t);granStand(t);oh.root.visible=false;og.talk(t,spk(82.33,83.9)(t),'talkangry','stern');og.arms([0,0,.15],[-1.5,0,.1]);C([-.6,5.0,lerp(6.4,7.4,ss(E(82.2),E(83.9),t))],[0,4.9,11.6],52)}],
[E(84.15),O,(t)=>{outBase(t);oh.root.visible=false;dateDoor(t,-2.4,2.4);const k=ss(E(84.9),E(85.9),t);od.skinM.color.copy(skD).lerp(skP,k);od.o.skin='#'+od.skinM.color.getHexString();od.face('pale');od.body.position.x=Math.sin(t*46)*.03*k;C([-2.0,5.1,lerp(8.0,6.6,k)],[-2.35,4.75,2.4],50)}],
[E(86.6),O,(t)=>{outBase(t);oh.root.visible=false;towelsDoor(t);dateDoor(t,-2.4,2.4);od.skinM.color.copy(skP);od.o.skin='#f4f6ff';const a=E(87.1),k=ss(a-.1,a+.25,t);od.face(t>a&&t<E(88.05)?((t*7%1)<.5?'talk':'pale'):'pale');od.arms([-.1,0,.1],[-2.5*k,0,.25+Math.sin(t*15)*.22*k]);C([-1.7,5.1,9.4],[-2.0,4.3,2.4],62)}],
];
const ohel=heli(O),ohel2=heli(O);
function dogP(t,x,z,f){dg.g.position.set(x,0,z);dg.b.position.y=1+(f?Math.abs(Math.cos(t*f))*.12:Math.sin(t*3)*.03);dg.L.forEach((l,i)=>l.rotation.x=f?Math.sin(t*f+(i==0||i==3?0:3.14))*.6:0);dg.t.rotation.z=Math.sin(t*16)*.5;dg.h.rotation.set(f?Math.sin(t*f)*.06:0,0,0);
 mail.root.updateMatrixWorld(true);dg.g.updateMatrixWorld(true);const a=mail.arm[1].localToWorld(new THREE.Vector3(0,-1.7,0)),b=dg.b.localToWorld(new THREE.Vector3(0,.95,.6));link(leash,a,b)}
function resB(t){restoBase(t);police(t,.22);N.key.intensity=60;N.sun.intensity=1.3;N.door.visible=true;N.door.rotation.x=1.52;N.door.position.set(0,.2,-7.5);tow.forEach((c,i)=>{c.root.visible=true;c.at([0,-2.4,2.4][i],[-4.6,-5.6,-5.6][i]).idle(t,i).face('angry');c.arms([-.4,0,.55],[-.4,0,.55])})}
function standH(t){nh.at(-.9,2.2,Math.PI).idle(t);N.table.position.set(-.2,0,5.4);nd.at(2.2,4.0,Math.PI+.3).idle(t).face('worry');N.ch1.visible=N.ch2.visible=false}
function kF(t,m){cong.forEach((c,i)=>{c.at(c.x0,c.z0,m=='pastor'?Math.PI:0,.0).sit().idle(t,i);c.root.visible=m!='pastor'||c.z0>-14;if(m=='pastor')c.root.visible=false;c.face(m=='walk'?'neutral':'happy',c.x0<0?.9:-.9);c.head.rotation.y=c.x0<0?.4:-.4;if(m=='walk'||m=='freeze'){c.root.rotation.y=Math.PI*1;c.head.rotation.y=0;c.face(m=='freeze'?'angry':'worry',c.x0<0?-.8:.8)}});
 sq.forEach(s=>s.visible=false);kh.root.visible=false;km.root.visible=kd.root.visible=m=='fam';kg.root.visible=m!='pastor';kp.root.visible=m!='freeze'&&m!='walk';kp.at(0,-20.6,0,1).idle(t).face('neutral');
 if(m=='fam'){kg.at(-2.9,-6,.1).idle(t).face('happy');km.at(0,-6).idle(t,2).face('happy');kd.at(2.9,-6,-.1).idle(t,4).face('smirk');const q=x=>pop(0,t-E(x),.3);kg.legs[1].rotation.x=-.55*q(16.6)*(1-ss(E(17.2),E(17.5),t));km.arms([-.3,0,.9*q(17.4)],[-.3,0,.9*q(17.4)]);kd.arms([-.2,0,.1],[-2.35*q(18.2),0,-.55*q(18.2)])}
 if(m=='walk'){const w=t-E(20.25),f=7.2;kg.at(0,8-w*3.1,Math.PI).walk(t,f,.6).face(w%1.6<.8?'happy':'happyclosed');const n=Math.floor(t*f/Math.PI);sq.forEach((s,i)=>{if((n%3+3)%3!=i)return;const p=(t*f/Math.PI)%1;s.visible=true;s.position.set(n%2?1.1:-.2,2.3+p*.7,kg.root.position.z-1.6);s.rotation.set(0,Math.PI,n%2?.2:-.2);s.scale.setScalar(.45+.35*pop(0,p,.4));s.material.opacity=1-p*p})}
 if(m=='pastor'){const k=pop(0,t-E(23.6),.3);kp.talk(t,t<E(24.4),'talkangry','stern');kp.arms([-1.2*k,0,.2],[-1.6*k+Math.sin(t*15)*.15*k,0,-.1]);kp.tilt.rotation.x=.18*k}
 if(m=='freeze'){kg.at(0,0,Math.PI);kg.lift;kg.face(t<E(24.95)?'shock':'worry',Math.sin(t*5)*.9);kg.legs[1].rotation.x=-.75;kg.arms([-.6,0,.7],[.5,0,.7]);const b=t-E(24.75);kg.body.rotation.z=Math.sin(t*9)*.03;if(b>0&&b<.8){sq[0].visible=true;sq[0].position.set(-.2,2.7+b*.5,-2.4);sq[0].rotation.set(0,Math.PI,.15);sq[0].scale.setScalar(.6*pop(0,b,.2));sq[0].material.opacity=1-b*.9}}}
/* captions */
const col={'':'#ffe23b',f:'#ff9d3c',m:'#5fd0ff',g:'#ff6fc0',d:'#8dffb0'};
function captions(t){let c=null;TM.ch.forEach((x,i)=>{const a=x.w[0][1]-.04,n=TM.ch[i+1],b=n?Math.min(n.w[0][1]-.04,x.w.at(-1)[1]+1.15):TM.end;if(t>=a&&t<b)c=x});if(!c)return;
 const a=c.w[0][1]-.04,k=.82+.18*pop(0,t-a,.16);let sz=W*.088;g2.font=`900 ${sz}px Mont`;const sp=sz*.28;let ws=c.w.map(w=>g2.measureText(w[0].toUpperCase()).width),tot=ws.reduce((x,y)=>x+y)+sp*(ws.length-1);const lines=[[]];if(tot>W*.86&&ws.length>1){lines.length=0;const h=Math.ceil(ws.length/2);lines.push([...Array(h).keys()],[...Array(ws.length-h).keys()].map(i=>i+h))}else lines[0]=[...ws.keys()];
 g2.save();g2.translate(W/2,H*.715);g2.scale(k,k);g2.textBaseline='middle';g2.textAlign='left';g2.lineJoin='round';lines.forEach((l,li)=>{const w=l.reduce((s,i)=>s+ws[i],0)+sp*(l.length-1),f=Math.min(1,W*.88/w);g2.save();g2.scale(f,f);let x=-w/2;const y=(li-(lines.length-1)/2)*sz*1.12;for(const i of l){const on=t>=c.w[i][1]-.04&&(i==c.w.length-1||t<c.w[i+1][1]-.04);g2.lineWidth=sz*.26;g2.strokeStyle='#0a0a12';const s=c.w[i][0].toUpperCase();g2.strokeText(s,x,y+sz*.03);g2.fillStyle=on?col[c.c]:(c.c?'#fff':'#fff');g2.fillText(s,x,y);x+=ws[i]+sp}g2.restore()});g2.restore()}
window.shotTimes=shots.map(s=>s[0]);window.dur=TM.end+1.0;
window.draw=t=>{if(t>=TM.end+.12){g2.fillStyle='#000';g2.fillRect(0,0,W,H);return}
 let s=shots[0];for(const x of shots)if(t>=x[0]-1e-4)s=x;sc=s[1];shake=0;
 if(sc==S){bgStreet(t)}if(sc==N){N.table.position.set(0,0,1);N.ch1.visible=N.ch2.visible=true}if(sc==O)ohel.visible=ohel2.visible=false;if(sc==O)og.root.scale.setScalar(1);
 s[2](t,t-s[0]);if(shake){cam.position.x+=Math.sin(t*71)*shake;cam.position.y+=Math.sin(t*93+1)*shake*.7}
 R.render(sc,cam);g2.drawImage(R.domElement,0,0);captions(t)};
window.grab=async(t,q=.95)=>{draw(t);const b=await new Promise(r=>cv.toBlob(r,'image/jpeg',q));return b};
window.ready=true;
