import {THREE,box,cyl,ball,grp,tex,plane,text,mat,glow,pine,tree} from './lib.js';
export const sky=(a,b,c)=>tex(8,512,(g)=>{const q=g.createLinearGradient(0,0,0,512);q.addColorStop(0,a);q.addColorStop(.5,b);q.addColorStop(1,c||b);g.fillStyle=q;g.fillRect(0,0,8,512)});
export function lights(s,o){s.add(new THREE.HemisphereLight(o.sky,o.gnd,o.hi));const d=new THREE.DirectionalLight(o.sun,o.si);d.position.set(...o.pos);d.castShadow=true;d.shadow.mapSize.set(2048,2048);const c=d.shadow.camera,k=o.r||24;c.left=-k;c.right=k;c.top=k;c.bottom=-k;c.far=120;d.shadow.bias=-.0006;d.shadow.normalBias=.04;s.add(d,d.target);s.sun=d;s.sunOff=o.pos;return d}
export function sign(p,x,z,ry,w,h,fn,y=6){const g=grp(p,x,0,z,ry);cyl(g,.13,.13,y,'#8b95a1',0,y/2,-.1,10);box(g,w,h,.16,'#f4f6fa',0,y,0,.05);plane(g,w*.97,h*.97,tex(512,Math.round(512*h/w),fn),0,y,.09,{lit:1});return g}
export function house(p,x,z,c,rc,ry){const g=grp(p,x,0,z,ry);box(g,11,9,9,c,0,4.5,0,.05);
  const sh=new THREE.Shape([[-5.9,0],[5.9,0],[0,4]].map(a=>new THREE.Vector2(...a)));
  const r=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:12.2,bevelEnabled:false}),mat(rc,{flatShading:true}));r.rotation.y=Math.PI/2;r.position.set(-6.1,9,0);r.scale.z=1;r.castShadow=true;g.add(r);
  box(g,1,2.4,1,'#a8483a',3,12.2,-1);
  for(const[a,b]of[[-3,6.6],[3,6.6],[3,2.8]]){box(g,2.4,2.4,.2,'#fff',a,b,4.55,.03);box(g,2,2,.24,mat('#8fe0f5',{emissive:'#1b5a70'}),a,b,4.56,.02);box(g,.12,2,.3,'#fff',a,b,4.57,0);box(g,2,.12,.3,'#fff',a,b,4.57,0)}
  box(g,2.3,4.1,.2,'#fff',-2.6,2.05,4.55,.03);box(g,1.9,3.8,.3,rc,-2.6,1.9,4.56,.04);ball(g,.12,'#ffd24a',-1.95,1.9,4.76);box(g,3,.3,1.6,rc,-2.6,4.4,5.1,.05);
  for(let i=0;i<4;i++)ball(g,.6,i%2?'#3fbf63':'#2fa552',1.2+i*1.1,.4,5.2,2);for(let i=0;i<4;i++)ball(g,.18,['#ff5a7a','#ffd24a','#fff','#c06bff'][i],1.3+i*1.05,.95,5.6)}
export function street(){const s=new THREE.Scene();s.background=sky('#3f9be8','#a9dcf7','#dff3fb');s.fog=new THREE.Fog('#bfe3f5',70,240);
  lights(s,{sky:'#d8efff',gnd:'#a8b890',hi:1.75,sun:'#fff0d2',si:2.5,pos:[16,26,20],r:26});
  box(s,400,.2,400,'#6cc56a',0,-.35,-60,0);box(s,10,.3,260,'#dfe3e8',-3,-.15,-60,0);box(s,.7,.4,260,'#c3c9d1',2.3,-.15,-60,0);box(s,15,.12,260,'#4a4f5c',10,-.22,-60,0);box(s,9,.3,260,'#dfe3e8',22,-.15,-60,0);
  for(let i=0;i<26;i++){box(s,.5,.02,3.4,'#ffd21f',10,-.14,50-i*8,0);box(s,10,.02,.08,'#b9c0c9',-3,.01,48-i*5,0)}
  const C=[['#ffd84a','#e23b36'],['#f6efd6','#7a5238'],['#b48af0','#3a62d8'],['#ff9a8a','#2f9e62'],['#8fe3c0','#e23b36'],['#8cc7ff','#5a3f8f'],['#ffc27a','#2c7fb8']];
  for(let i=0;i<11;i++){const c=C[i%7];house(s,-17,32-i*14,c[0],c[1],Math.PI/2);const d=C[(i+3)%7];house(s,34,32-i*14,d[0],d[1],-Math.PI/2)}
  for(let i=0;i<70;i++){if(i%8==5)continue;const z=40-i*1.1;box(s,.18,1.5,.55,'#fff',-8.2,.75,z,.04)}for(const y of[.55,1.1])box(s,.1,.16,78,'#fff',-8.3,y,1.5,0);
  for(let i=0;i<9;i++){tree(s,-10.3,25-i*14,1.05);tree(s,24.5,30-i*13,1.15);pine(s,-28,30-i*13,2);pine(s,46,30-i*13,2.1)}
  for(let i=0;i<6;i++){const g=grp(s,1.4,0,20-i*18);cyl(g,.12,.16,8,'#2c3038',0,4,0,10);box(g,2.2,.2,.4,'#2c3038',.9,8,0,.05);box(g,.9,.12,.36,'#fff6d0',1.4,7.86,0,.03)}
  for(let i=0;i<9;i++){const h=34+(i*37%22),x=-110+i*27;const m=cyl(s,0,h*.75,h*1.5,mat('#7f97b8',{flatShading:true}),x,h*.7,-170-(i%3)*14,6);const q=cyl(s,0,h*.375,h*.75,mat('#f4fbff',{flatShading:true}),x,h*1.08,-170-(i%3)*14+.4,6);m.rotation.y=q.rotation.y=i;m.castShadow=q.castShadow=false}
  const win=tex(128,256,(g)=>{g.fillStyle='#4b9be0';g.fillRect(0,0,128,256);g.fillStyle='#c6ecff';for(let y=0;y<16;y++)for(let x=0;x<8;x++)g.fillRect(x*16+3,y*16+3,10,10)});
  for(const[x,z,h]of[[-48,-90,70],[-62,-70,48],[-40,-120,58]])box(s,14,h,14,new THREE.MeshLambertMaterial({map:win}),x,h/2,z,0);
  s.clouds=[];for(let i=0;i<8;i++){const g=grp(s,-70+i*22,38+(i*7%16),-110+(i%3)*20);for(let k=0;k<4;k++){const b=ball(g,4-Math.abs(k-1.4),mat('#fff',{emissive:'#8899aa'}),k*4-6,(k%2),0);b.castShadow=false}s.clouds.push(g)}
  s.car=car(s,'#e8392f');s.car2=car(s,'#2f7de8');return s}
function car(p,c){const g=grp(p);box(g,3.6,1.3,7.4,c,0,1.2,0,.3);box(g,3.2,1.3,3.8,c,0,2.4,-.3,.3);box(g,3.24,.9,3.2,'#aee6ff',0,2.45,-.3,.1);box(g,2.7,.9,3.86,'#aee6ff',0,2.45,-.3,.1);for(const x of[-1.7,1.7])for(const z of[-2.3,2.3]){const w=cyl(g,.75,.75,.5,'#1c1d22',x,.75,z);w.rotation.z=1.57}for(const x of[-1.2,1.2])box(g,.6,.35,.1,glow('#fff6c8'),x,1.35,3.7,.04);return g}
export function church(){const s=new THREE.Scene();s.background=new THREE.Color('#e8d3ae');lights(s,{sky:'#fff3dc',gnd:'#a8815a',hi:2.1,sun:'#ffe2ac',si:2.1,pos:[10,22,12],r:26});
  box(s,26,.3,64,'#b57a47',0,-.15,0,0);for(let i=0;i<32;i++)box(s,26,.02,.06,'#94602f',0,.01,-31+i*2,0);box(s,5.4,.06,60,'#b3202e',0,.03,0,0);for(const x of[-2.55,2.55])box(s,.2,.07,60,'#ffcf4a',x,.035,0,0);
  const wall='#f3e6cd';for(const x of[-13,13]){const w=box(s,.6,20,64,wall,x,10,0,0);w.castShadow=false}for(const z of[-27,27]){const w=box(s,26,22,.6,wall,0,11,z,0);w.castShadow=false}
  const glass=k=>tex(128,320,(g)=>{const c=['#ff5a5f','#ffc83d','#36b3ff','#36d07f','#b06bff','#ff8f3a'];for(let y=0;y<10;y++)for(let x=0;x<4;x++){g.fillStyle=c[(x*3+y*5+k)%6];g.fillRect(x*32,y*32,32,32);g.strokeStyle='#33251a';g.lineWidth=4;g.strokeRect(x*32,y*32,32,32);g.beginPath();g.moveTo(x*32,y*32);g.lineTo(x*32+32,y*32+32);g.stroke()}});
  for(const sd of[-1,1])for(let i=0;i<5;i++){const q=grp(s,sd*12.65,0,-19+i*9.5,-sd*Math.PI/2);box(q,3.6,8.6,.2,'#8a5a35',0,8.2,0,.05);plane(q,3,8,glass(i),0,8.2,.13,{solid:1});box(q,.9,20,.9,'#fff6e2',4.7,10,.2,.05)}
  for(const z of[-26.6,26.6]){const q=grp(s,0,0,z,z>0?Math.PI:0);cyl(q,4,4,.2,'#8a5a35',0,13,0,28).rotation.x=1.57;const c=new THREE.Mesh(new THREE.CircleGeometry(3.6,28),new THREE.MeshBasicMaterial({map:glass(3)}));c.position.set(0,13,.15);q.add(c)}
  const d=grp(s,0,0,26.6,Math.PI);box(d,6,8,.3,'#6b3f22',0,4,0,.1);box(d,.1,8,.4,'#3c2212',0,4,0,0);
  box(s,18,1,9,'#c98f58',0,.5,-22,.05);const pu=grp(s,0,1,-19.5);box(pu,3,3.1,1.4,'#8a5030',0,1.55,0,.08);box(pu,3.4,.3,1.8,'#6b3a20',0,3.2,0,.06);box(pu,.3,1.6,.1,'#ffcf4a',0,1.7,.73,.02);box(pu,1,.28,.1,'#ffcf4a',0,2,.73,.02);
  for(let i=0;i<8;i++)for(const x of[-7.6,7.6]){const z=-12+i*4.6;box(s,8,.35,1.7,'#9a6236',x,1.45,z,.06);box(s,8,2,.3,'#85512a',x,2.4,z+.9,.06);for(const k of[-3.9,3.9])box(s,.35,3.4,2.1,'#744422',x+k,1.7,z+.05,.08)}
  for(const x of[-5,5]){cyl(s,.2,.4,4,'#d9a531',x,3,-20);for(let k=-1;k<2;k++){cyl(s,.12,.12,.9,'#fff',x+k*.55,5.4,-20);ball(s,.13,glow('#ffd45e'),x+k*.55,5.98,-20)}}
  return s}
export function resto(){const s=new THREE.Scene();s.background=new THREE.Color('#1a1433');s.hemi=null;lights(s,{sky:'#ffd9b0',gnd:'#5a2c3a',hi:1.55,sun:'#ffcf94',si:1.5,pos:[5,16,9],r:18});
  const fl=tex(512,512,(g)=>{for(let y=0;y<8;y++)for(let x=0;x<8;x++){g.fillStyle=(x+y)%2?'#7c2f38':'#efd9b8';g.fillRect(x*64,y*64,64,64)}});fl.wrapS=fl.wrapT=1000;fl.repeat.set(1.5,1.5);
  const f=new THREE.Mesh(new THREE.PlaneGeometry(26,26),new THREE.MeshLambertMaterial({map:fl}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;s.add(f);
  const W=(...a)=>{const m=box(s,...a);m.castShadow=false;return m};const wc='#8c3a45',wd='#4e2a22';
  // back wall with door hole x -2..2
  W(11,12,.5,wc,-7.5,6,-9,0);W(11,12,.5,wc,7.5,6,-9,0);W(4,5.2,.5,wc,0,9.4,-9,0);for(const x of[-13,13])W(.5,12,26,wc,x,6,0,0);W(26,12,.5,wc,0,6,13,0);
  W(11,3,.7,wd,-7.5,1.5,-9,0);W(11,3,.7,wd,7.5,1.5,-9,0);for(const x of[-13,13])W(.7,3,26,wd,x,1.5,0,0);W(26,3,.7,wd,0,1.5,13,0);
  for(const x of[-7,7]){W(5.4,4.6,.6,'#d9a531',x,6.4,-9,.05);s['win'+(x>0?1:0)]=W(4.9,4.1,.7,new THREE.MeshBasicMaterial({color:'#1d2a5c'}),x,6.4,-9,0);W(.16,4.1,.8,'#d9a531',x,6.4,-9,0)}
  s.night=W(12,14,.2,new THREE.MeshBasicMaterial({color:'#18214a'}),0,5,-13,0);W(26,.2,5,'#4a4f5c',0,-.12,-11.4,0);
  W(.35,7,.9,'#d9a531',-2.1,3.5,-9,.04);W(.35,7,.9,'#d9a531',2.1,3.5,-9,.04);W(4.5,.35,.9,'#d9a531',0,7,-9,.04);
  s.door=grp(s,0,0,-8.9);box(s.door,3.8,6.8,.35,'#2f7a5a',0,3.4,0,.05);box(s.door,2.6,2.4,.4,mat('#ffe9a8',{emissive:'#7a5a20'}),0,4.9,0,.04);ball(s.door,.2,'#ffd24a',1.45,3,.3);
  const T=(x,z)=>{const g=grp(s,x,0,z);cyl(g,.25,.25,2.7,'#3a2320',0,1.35,0);cyl(g,1,1.1,.2,'#3a2320',0,.1,0);cyl(g,2.1,2.1,.2,'#fff8ec',0,2.8,0,32);cyl(g,2.15,2.35,.9,'#fff',0,2.42,0,32);cyl(g,.18,.2,.7,'#d23b45',0,3.25,0);ball(g,.13,glow('#ffd45e'),0,3.75,0);for(const q of[-1,1]){cyl(g,.6,.5,.07,'#dfe7f2',q*1.25,2.94,.3);ball(g,.27,q>0?'#e2553d':'#ffd15a',q*1.25,3.08,.3)}return g};
  const ch=(x,z,r)=>{const g=grp(s,x,0,z,r);box(g,2.2,.3,2,'#d23b45',0,1.75,0,.1);box(g,2.2,3,.3,'#d23b45',0,3.3,-1,.1);for(const a of[-.9,.9])for(const b of[-.8,.8])box(g,.2,1.7,.2,'#3a2320',a,.85,b,.03);return g};
  s.table=T(0,1);s.ch1=ch(-3.3,.6,.75);s.ch2=ch(3.3,.6,-.75);T(-9,-4);ch(-9,-6.8,0);T(9,-4);ch(9,-6.8,0);T(-9,7);T(9,7);
  for(const[x,z]of[[0,2],[-8,-3],[8,-3],[-8,7],[8,7]]){cyl(s,.04,.04,3,'#222',x,10.6,z);cyl(s,.3,1.1,.8,'#d9a531',x,9,z).castShadow=false;ball(s,.4,glow('#fff0c0'),x,8.65,z).castShadow=false}
  const p=new THREE.PointLight('#ffb765',60,22,1.7);p.position.set(0,8,3);s.add(p);s.key=p;
  s.red=new THREE.PointLight('#ff2030',0,40,1.2);s.red.position.set(-6,7,-3);s.blue=new THREE.PointLight('#2050ff',0,40,1.2);s.blue.position.set(6,7,-3);s.add(s.red,s.blue);
  // clock
  const ck=grp(s,0,0,0);s.clock=ck;box(ck,40,40,.2,mat('#6d2a36',{emissive:'#2a0d14'}),0,0,-1,0);for(let i=0;i<14;i++)box(ck,.5,40,.1,mat('#7d3440',{emissive:'#2a0d14'}),-13+i*2,0,-.88,0);box(ck,7.6,4.6,.5,'#d9a531',0,0,-.1,.3);box(ck,7,4,.6,'#15151c',0,0,0,.3);const cv=document.createElement('canvas');cv.width=700;cv.height=400;const ct=new THREE.CanvasTexture(cv);ct.colorSpace=THREE.SRGBColorSpace;plane(ck,6.6,3.6,ct,0,0,.32,{solid:1});s.setClock=(v,c)=>{if(s.cv==v+c)return;s.cv=v+c;const g=cv.getContext('2d');g.fillStyle='#160508';g.fillRect(0,0,700,400);g.shadowColor=c;g.shadowBlur=40;text(g,v,350,190,250,c);g.shadowBlur=0;text(g,'FRIDAY',350,345,46,c);ct.needsUpdate=true};
  const pot=(x,z)=>{cyl(s,.9,.7,1.4,'#e0a04a',x,.7,z);ball(s,1.3,'#2f8f52',x,2.4,z,2);ball(s,.9,'#3fae66',x+.3,3.5,z,2)};pot(-11,-7.4);pot(11,-7.4);pot(-3.8,-7.6);pot(3.8,-7.6);return s}
export function outside(){const s=new THREE.Scene();s.background=sky('#0c1036','#2b2a6b','#6a3f86');s.fog=new THREE.Fog('#33306b',50,170);lights(s,{sky:'#8f9cff',gnd:'#4a3a5a',hi:1.7,sun:'#c5d2ff',si:1.7,pos:[-9,24,16],r:24});
  box(s,200,.2,200,'#4a4d63',0,-.1,40,0);box(s,200,.3,17,'#8b8fa8',0,-.05,8,0);for(let i=0;i<24;i++)box(s,.07,.02,17,'#6f7390',-46+i*4,.11,8,0);for(let i=0;i<4;i++)box(s,90,.02,.07,'#6f7390',0,.11,1.5+i*4,0);for(let i=0;i<14;i++)box(s,4,.04,.5,'#ffd21f',-50+i*8,.02,28,0);
  const w='#a3424e';box(s,17,14,2,w,-10.4,7,-1.2,0);box(s,17,14,2,w,10.4,7,-1.2,0);box(s,4.2,7,2,w,0,10.5,-1.2,0);box(s,4,7,.2,'#ffcf80',0,3.5,-2.1,0).material=glow('#ffc46b');
  for(const x of[-7,7]){box(s,6.6,5,.3,'#f2c04a',x,4.6,-.15,.05);box(s,6,4.4,.4,glow('#ffd98a'),x,4.6,-.12,0);box(s,.2,4.4,.5,'#f2c04a',x,4.6,-.1,0)}
  for(let i=0;i<19;i++){const a=box(s,2,.25,3,i%2?'#fff':'#d8323f',-18+i*2,8,1.1,.02);a.rotation.x=.45}
  box(s,12,2.8,.4,'#1c1430',0,10.9,.2,.2);plane(s,11.6,2.6,tex(1024,230,(g)=>{g.shadowColor='#ff4fb0';g.shadowBlur=34;text(g,'CHEZ SHARE',512,120,140,'#ff9ad4',960)}),0,10.9,.45);
  const p=new THREE.PointLight('#ffb765',90,24,1.6);p.position.set(0,6,3);s.add(p);const q=new THREE.PointLight('#ff4fb0',30,18,1.6);q.position.set(0,10,4);s.add(q);
  const nw=k=>tex(128,256,(g)=>{g.fillStyle=['#2b2d5e','#3a2f66','#253a66'][k%3];g.fillRect(0,0,128,256);for(let y=0;y<12;y++)for(let x=0;x<6;x++){g.fillStyle=(x*7+y*3+k*5)%4?'#ffd98a':'#1b1c40';g.fillRect(x*21+5,y*21+5,11,12)}});
  for(let i=0;i<13;i++){const h=18+(i*13%17);box(s,10,h,10,new THREE.MeshLambertMaterial({map:nw(i),emissive:'#ffffff',emissiveMap:nw(i),emissiveIntensity:.45}),-66+i*11,h/2,48,0);if(i<4||i>8)box(s,10,h,10,new THREE.MeshLambertMaterial({map:nw(i+1),emissive:'#fff',emissiveMap:nw(i+1),emissiveIntensity:.45}),-66+i*11,h/2,-6,0)}
  for(const x of[-9.5,9.5]){cyl(s,.14,.2,9,'#23253a',x,4.5,14);ball(s,.7,glow('#fff0b8'),x,9.3,14);const l=new THREE.PointLight('#ffe3a0',40,18,1.6);l.position.set(x,8.6,13);s.add(l)}
  for(let i=0;i<60;i++){const a=i*2.399;ball(s,.18+.12*(i%3),glow('#fff'),Math.cos(a)*120,45+(i*17%60),Math.sin(a)*120).castShadow=false}ball(s,8,glow('#fff6d8'),40,70,110);
  for(const x of[-34,-17,17,34])tree(s,x,21,1.1);
  s.mark=grp(s,2.2,.13,0);for(let i=0;i<=6;i++)box(s.mark,i%6?1:2,.03,.12,'#ffe23b',0,0,1.4+i,0);const m=plane(s.mark,3.4,1.5,tex(340,150,(g)=>{text(g,'6 FEET',170,80,86,'#ffe23b')}),.4,.05,8.4);m.rotation.x=-1.57;return s}
export function heli(p){const g=grp(p);ball(g,1.7,'#26324f').scale.set(1,1,1.4);box(g,.6,.6,5,'#26324f',0,.4,-4,.2);box(g,.2,1.8,1,'#d8323f',0,1.1,-6.3,.05);ball(g,1.35,mat('#9fe3ff',{emissive:'#2a6a88'}),0,.15,1.2);for(const x of[-1.2,1.2]){box(g,.2,.2,4,'#111',x,-2.1,0,.05);box(g,.12,1,.12,'#111',x,-1.6,.8,0)}cyl(g,.12,.12,.9,'#111',0,1.9,0);g.rotor=box(g,11,.08,.5,'#0d0f18',0,2.4,0,0);const b=cyl(g,.35,5,22,new THREE.MeshBasicMaterial({color:'#fff6c0',transparent:true,opacity:.22,depthWrite:false}),0,-12.6,3,24);b.rotation.x=-.25;b.castShadow=b.receiveShadow=false;g.beam=b;return g}
