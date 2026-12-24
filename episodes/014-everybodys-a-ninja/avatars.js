/* Random Roblox-looking avatars: blocky bodies, flat printed faces, printed shirts, silly hats and back items.
   new Avatar(scene,seed)                      -> random look, always the same for the same seed
   new Avatar(scene,seed,{hat:'cone',...})     -> random look with some parts fixed (see the lists below)
   Same methods as Char: at, idle, walk, sit, arms, face, talk. All designs are our own. */
import {THREE,Char,box,cyl,ball,grp,tex,plane,mat,glow} from './lib.js';
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const SKIN=['#f5cd30','#f5cd30','#f1c49b','#d99a6c','#8a5534','#5f3a22','#ffffff','#a3a2a5','#6fd0ff','#7bdc6a','#ff9ecb','#b58cff'];
const BRIGHT=['#0d69ac','#c4281c','#4b974b','#f5cd30','#da7a1e','#6b327c','#1b2a35','#f2f3f3','#12b5b0','#ff66cc','#2b2b31','#8b5a2b'];
const HC=['#1b1310','#3a2115','#7a3a1c','#b0522a','#f0d060','#e8e8ee','#ff5fb0','#3f8bff','#35c96a','#c0262d'];
export const HAIR=['none','swoop','strands','messy','spiky','short','flat','long','pony','afro','buns'];
export const HAT=['none','none','none','cone','tophat','crown','beanie','cap','phones','bucket','propeller','cat','horns','pan','duck','halo','box'];
export const PRINT=['plain','hoodie','suit','stripes','checker','star','bolt','pizza','overalls','jersey','tux','smile','flannel','galaxy'];
export const BACK=['none','none','none','pack','cape','wings','balloon'];
export const FACE=['classic','classic','chill','grin','lash','beady','freckle','cat','shades','derp'];
const FC={};
function rface(e,o){const k=[e,o.fs,o.look,o.skin].join();return FC[k]??=tex(512,440,g=>{
  const K='#0c0a0c',fs=o.fs,X=256,Y=190,M=318,D=fs=='derp',lx=(o.look||0)*20;g.lineCap='round';g.lineJoin='round';g.strokeStyle=K;
  const el=(x,y,a,b,c)=>{g.fillStyle=c;g.beginPath();g.ellipse(x,y,a,b,0,0,7);g.fill()};
  const line=(w,...p)=>{g.lineWidth=w;g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.stroke()};
  const curve=(w,a,b,c,d,x,y)=>{g.lineWidth=w;g.beginPath();g.moveTo(a,b);g.quadraticCurveTo(c,d,x,y);g.stroke()};
  const low=['sad','worry','pale'].includes(e),mad=['angry','talkangry','stern'].includes(e),wide=['shock','pale'].includes(e);
  for(const s of[-1,1]){const x=X+s*(fs=='beady'?66:88);
    if(fs=='shades'){continue}
    if(e=='blink')line(16,x-32,Y+8,x+32,Y+8);
    else if(e=='happyclosed')curve(17,x-34,Y+22,x,Y-34,x+34,Y+22);
    else if(wide||D){const r=wide?54:46;el(x,Y,r+7,r+13,K);el(x,Y,r,r+6,'#fff');const p=wide?15:20;el(x+lx+(D?-s*0+s*16:0),Y+(D?s*12:0),p,p+3,K)}
    else{const w=fs=='beady'?17:fs=='chill'?30:25,h=fs=='beady'?21:fs=='chill'?30:44;el(x+lx,Y,w,h,K);if(fs!='beady')el(x+lx-w*.3,Y-h*.42,w*.32,h*.26,'#fff');
      if(fs=='chill'){g.fillStyle=o.skin;g.fillRect(x-60,Y-46,120,34);line(12,x-40+lx*.5,Y-11,x+40+lx*.5,Y-11)}
      if(fs=='lash')for(const q of[0,1,2])line(9,x+lx+s*(12+q*7),Y-34+q*13,x+lx+s*(34+q*8),Y-54+q*17)}
    if(mad)line(20,x-s*46,Y-46,x+s*42,Y-84);else if(low)line(16,x-s*40,Y-92,x+s*42,Y-66);else if(wide)curve(15,x-36,Y-88,x,Y-112,x+36,Y-88);
    if(fs=='freckle')for(const[a,b]of[[-20,66],[0,78],[20,66]])el(x+a,Y+b,6,6,'rgba(120,50,20,.55)');
    if(fs=='cat'){for(const q of[-1,0,1])line(7,X+s*120,M-24+q*16,X+s*186,M-30+q*26)}}
  if(fs=='shades'){g.fillStyle=K;g.beginPath();g.moveTo(66,Y-44);g.lineTo(446,Y-44);g.lineTo(428,Y+34);g.quadraticCurveTo(350,Y+66,286,Y+20);g.lineTo(256,Y-8);g.lineTo(226,Y+20);g.quadraticCurveTo(162,Y+66,84,Y+34);g.fill();for(const x of[110,310])line(9,x,Y-20,x+44,Y+14);if(wide||low)for(const s of[-1,1])curve(15,X+s*88-36,Y-74,X+s*88,Y-104,X+s*88+36,Y-74)}
  const mouth=(w,h,t)=>{el(X,M,w+8,h+8,K);el(X,M,w,h,'#6d1420');g.save();g.beginPath();g.ellipse(X,M,w,h,0,0,7);g.clip();if(t){g.fillStyle='#fff';g.fillRect(X-w,M-h,2*w,h*.6)}el(X,M+h,w*.7,h*.55,'#e8606c');g.restore()};
  const grin=(w,h)=>{g.beginPath();g.moveTo(X-w,M-20);g.quadraticCurveTo(X,M+2,X+w,M-20);g.quadraticCurveTo(X+w*.6,M+h,X,M+h);g.quadraticCurveTo(X-w*.6,M+h,X-w,M-20);g.closePath();g.fillStyle='#fff';g.fill();g.lineWidth=13;g.stroke();line(6,X-w*.75,M+h*.32,X+w*.75,M+h*.32)};
  if(e=='talk')mouth(46,30,1);else if(e=='talkangry')mouth(72,44,1);else if(e=='shock')mouth(38,52,0);else if(e=='huss')mouth(30,34,0);
  else if(e=='pale')line(13,X-66,M,X-44,M-14,X-22,M+12,X,M-12,X+22,M+12,X+44,M-14,X+66,M);
  else if(low||e=='angry'||e=='stern')curve(15,X-58,M+20,X,M-26,X+58,M+20);
  else if(e=='happy'||e=='happyclosed')grin(96,50);
  else if(e=='smirk')curve(15,X-40,M+4,X+28,M+30,X+72,M-24);
  else if(fs=='grin')grin(80,36);
  else if(fs=='cat'){curve(13,X-52,M-10,X-28,M+24,X,M-8);curve(13,X,M-8,X+28,M+24,X+52,M-10);el(X,M-28,14,10,'#ff7f9c')}
  else if(D){curve(15,X-56,M-8,X,M+18,X+56,M-8);el(X+26,M+22,20,24,K);el(X+26,M+18,14,20,'#ff7f8c')}
  else curve(15,X-66,M-18,X,M+34,X+66,M-18);
})}
const prints={
 plain:()=>0,
 hoodie:(g,a,b)=>{g.fillStyle='rgba(0,0,0,.22)';g.beginPath();g.moveTo(90,384);g.lineTo(120,240);g.lineTo(264,240);g.lineTo(294,384);g.fill();g.strokeStyle='#fff';g.lineWidth=9;for(const x of[150,234]){g.beginPath();g.moveTo(x,0);g.lineTo(x,130);g.stroke()}},
 suit:(g,a,b)=>{g.fillStyle='#fff';g.beginPath();g.moveTo(110,0);g.lineTo(274,0);g.lineTo(192,220);g.fill();g.fillStyle=b;g.beginPath();g.moveTo(172,0);g.lineTo(212,0);g.lineTo(222,150);g.lineTo(192,200);g.lineTo(162,150);g.fill();g.fillStyle='#ffd23e';for(const y of[260,320]){g.beginPath();g.arc(192,y,10,0,7);g.fill()}},
 stripes:(g,a,b)=>{g.fillStyle=b;for(let y=30;y<384;y+=90)g.fillRect(0,y,384,45)},
 checker:(g,a,b)=>{g.fillStyle=b;for(let y=0;y<6;y++)for(let x=0;x<6;x++)if((x+y)%2)g.fillRect(x*64,y*64,64,64)},
 star:(g,a,b)=>{g.fillStyle=b;g.beginPath();for(let i=0;i<10;i++){const r=i%2?52:125,q=-1.57+i*.628;g.lineTo(192+Math.cos(q)*r,195+Math.sin(q)*r)}g.fill()},
 bolt:(g,a,b)=>{g.fillStyle=b;g.beginPath();for(const p of[[230,30],[95,215],[180,215],[140,355],[290,160],[205,160]])g.lineTo(...p);g.fill()},
 pizza:g=>{g.fillStyle='#d9913f';g.beginPath();g.moveTo(70,80);g.quadraticCurveTo(192,20,314,80);g.lineTo(192,350);g.fill();g.fillStyle='#ffd34f';g.beginPath();g.moveTo(92,108);g.lineTo(292,108);g.lineTo(192,330);g.fill();g.fillStyle='#d8323f';for(const[x,y]of[[150,140],[230,150],[190,225]]){g.beginPath();g.arc(x,y,23,0,7);g.fill()}},
 overalls:(g,a,b)=>{g.fillStyle='#2f62b8';g.fillRect(72,150,240,234);g.fillRect(72,0,44,160);g.fillRect(268,0,44,160);g.fillStyle='#ffd23e';for(const x of[94,290]){g.beginPath();g.arc(x,172,17,0,7);g.fill()}g.strokeStyle='#1d438a';g.lineWidth=7;g.strokeRect(140,220,104,90)},
 jersey:(g,a,b,r)=>{g.fillStyle=b;g.fillRect(0,0,384,42);g.font='900 230px Mont';g.textAlign='center';g.textBaseline='middle';g.fillText(String(10+(r*89|0)),192,215)},
 tux:g=>{g.fillStyle='#fff';g.beginPath();g.moveTo(100,0);g.lineTo(284,0);g.lineTo(192,330);g.fill();g.fillStyle='#d8323f';g.beginPath();for(const p of[[192,48],[125,12],[125,92],[192,58],[259,92],[259,12]])g.lineTo(...p);g.fill()},
 smile:(g,a,b)=>{g.fillStyle='#ffd93b';g.beginPath();g.arc(192,195,120,0,7);g.fill();g.fillStyle='#14101c';for(const x of[150,234]){g.beginPath();g.ellipse(x,160,14,26,0,0,7);g.fill()}g.strokeStyle='#14101c';g.lineWidth=14;g.beginPath();g.arc(192,195,72,.35,2.8);g.stroke()},
 flannel:(g,a,b)=>{g.globalAlpha=.55;g.fillStyle=b;for(let i=0;i<4;i++){g.fillRect(i*96+20,0,40,384);g.fillRect(0,i*96+20,384,40)}g.globalAlpha=1;g.fillStyle='#fff';g.fillRect(150,0,84,384)},
 galaxy:g=>{const q=g.createLinearGradient(0,0,384,384);q.addColorStop(0,'#2b1a6b');q.addColorStop(.5,'#b03ad0');q.addColorStop(1,'#1d5fd0');g.fillStyle=q;g.fillRect(0,0,384,384);g.fillStyle='#fff';for(let i=0;i<60;i++){g.beginPath();g.arc(i*97%384,i*61%384,2+i%4,0,7);g.fill()}}};
export class Avatar extends Char{
 constructor(p,seed=1,o={}){
  const r=rng(seed*7919+13),P=a=>a[r()*a.length|0];
  const L={skin:P(SKIN),fs:P(FACE),shirt:P(BRIGHT),b:P(BRIGHT),pants:P(BRIGHT),hairC:P(HC),hair:P(HAIR),hat:P(HAT),print:P(PRINT),back:P(BACK),short:r()<.4,hatC:P(BRIGHT),n:r(),...o};
  if(L.b==L.shirt)L.b=L.shirt=='#f2f3f3'?'#c4281c':'#f2f3f3';if(L.pants==L.shirt)L.pants=L.shirt=='#1b2a35'?'#a3a2a5':'#1b2a35';
  if(L.print=='tux')L.shirt='#17171c';if(L.print=='galaxy')L.shirt='#4a2a9c';
  if(!['none','phones','halo','crown','horns','cat','cap'].includes(L.hat)&&['afro','spiky','buns','messy','flat','swoop','strands'].includes(L.hair))L.hair='short';
  if(L.hat=='cap'||L.hat=='box')L.hair='none';
  if(L.hair=='none'&&L.hat=='none')L.hat='cone';
  const bg=L.shirt;L.front=g=>{g.fillStyle=bg;g.fillRect(0,0,384,384);prints[L.print](g,bg,L.b,L.n)};
  super(p,{...L,hair:'none'});this.L=L;
  // plain block legs with a painted shoe line, like a classic avatar
  this.legs.forEach(l=>{const g=l.V.normal;g.clear();box(g,.97,1.62,.97,mat(L.pants),0,-.8,0,.05);box(g,.98,.4,.98,L.shoe||L.b,0,-1.8,0,.05)});
  this.rhair(L.hair,L.hairC);this.hat(L.hat,L.hatC);this.backItem(L.back,L.b)}
 face(e,look=0){const o=this.o;this.faceM.map=rface(e,{fs:o.fs,look:Math.round(look*4)/4,skin:o.skin});this.faceM.needsUpdate=true;return this}
 rhair(k,c){const H=this.hd,m=mat(c),d=mat('#'+new THREE.Color(c).multiplyScalar(.72).getHexString());
  const cap=()=>{box(H,1.5,.4,1.46,m,0,.64,-.03,.16);box(H,1.5,.95,.72,m,0,.2,-.42,.14)};
  if(['spiky','short','flat','long','afro'].includes(k))return this.hair(k,c);
  if(k=='swoop'){cap();for(let i=0;i<4;i++){const q=box(H,.52,.3,.62,i%2?d:m,-.52+i*.36,.62-i*.05,.56,.1);q.rotation.z=-.45;q.rotation.x=.25}}
  if(k=='strands'){cap();for(let i=0;i<7;i++){const q=box(H,.2,.66+(i%3)*.16,.16,i%2?d:m,-.62+i*.207,.52,.66-Math.abs(i-3)*.045,.06);q.rotation.z=(i-3)*.09}for(const s of[-1,1])for(let i=0;i<3;i++)box(H,.16,1.0+(i%2)*.2,.24,i%2?d:m,s*.74,.12,.25-i*.3,.06)}
  if(k=='messy'){cap();for(let i=0;i<16;i++){const a=i*2.4,q=box(H,.44,.36,.44,i%2?d:m,Math.cos(a)*.5,.8+(i%3)*.12,Math.sin(a)*.48,.08);q.rotation.set(a,a*2,a)}}
  if(k=='pony'){cap();ball(H,.24,mat('#ff5a7a'),0,.62,-.86);const q=box(H,.44,1.7,.4,m,0,-.2,-1.06,.18);q.rotation.x=.18}
  if(k=='buns'){cap();for(const s of[-1,1]){ball(H,.4,m,s*.62,1.0,-.1);cyl(H,.24,.24,.1,mat('#ffd23e'),s*.5,.82,-.08)}}}
 hat(k,c){const g=this.hatG=grp(this.hd,0,.62,0),m=mat(c),K='#17171c';
  if(k=='cone'){box(g,1.7,.14,1.7,'#ff7a1a',0,.1,0,.05);cyl(g,.12,.62,1.7,'#ff7a1a',0,1.0,0,24);cyl(g,.37,.47,.34,'#fff',0,.85,0,24)}
  if(k=='tophat'){cyl(g,1.12,1.12,.12,K,0,.1,0,30);cyl(g,.76,.7,1.25,K,0,.75,0,30);cyl(g,.73,.72,.26,m,0,.3,0,30)}
  if(k=='crown'){const y=mat('#ffd23e',{emissive:'#5a3c00'});cyl(g,.8,.74,.42,y,0,.24,0,24);for(let i=0;i<7;i++){const a=i*.8976;cyl(g,0,.2,.46,y,Math.cos(a)*.64,.62,Math.sin(a)*.64,4);ball(g,.09,['#ff3f5e','#3fc6ff','#57e08a'][i%3],Math.cos(a)*.79,.26,Math.sin(a)*.79)}}
  if(k=='beanie'){ball(g,.82,m,0,.0,0).scale.set(1,.85,1);cyl(g,.8,.8,.32,mat('#f2f3f3'),0,-.05,0,30);ball(g,.24,'#f2f3f3',0,.78,0)}
  if(k=='cap'){ball(g,.79,m,0,-.08,0).scale.set(1,.8,1);const b=box(g,1.2,.1,.95,m,0,-.05,.95,.04);b.rotation.x=.1;ball(g,.09,m,0,.56,0)}
  if(k=='phones'){const t=new THREE.Mesh(new THREE.TorusGeometry(.86,.1,10,28,Math.PI),mat(K));t.position.y=-.55;t.scale.y=1.12;g.add(t);for(const s of[-1,1]){const q=cyl(g,.36,.36,.3,m,s*.86,-.6,0,24);q.rotation.z=1.57;const w=cyl(g,.2,.2,.32,glow('#fff'),s*.87,-.6,0,20);w.rotation.z=1.57}}
  if(k=='bucket'){cyl(g,.7,.8,.62,m,0,.2,0,28);cyl(g,.8,1.15,.26,m,0,-.14,0,28);cyl(g,.79,.81,.1,'#fff',0,.02,0,28)}
  if(k=='propeller'){for(let i=0;i<4;i++){const q=new THREE.Mesh(new THREE.SphereGeometry(.8,10,10,i*1.571,1.571,0,1.6),mat(['#e8392f','#ffd23e','#2f7de8','#35c96a'][i]));q.position.y=-.02;q.scale.y=.8;q.castShadow=true;g.add(q)}cyl(g,.05,.05,.4,K,0,.75,0,8);this.prop=grp(g,0,.96,0);for(const s of[-1,1])box(this.prop,.8,.06,.24,s>0?'#ffd23e':'#e8392f',s*.42,0,0,.02).rotation.x=s*.3}
  if(k=='cat')for(const s of[-1,1]){const q=cyl(g,0,.32,.56,m,s*.46,.42,0,4);q.rotation.z=-s*.2;cyl(g,0,.18,.36,mat('#ff9ecb'),s*.46,.38,.13,4).rotation.z=-s*.2}
  if(k=='horns')for(const s of[-1,1]){const a=cyl(g,.13,.2,.5,'#d8323f',s*.6,.25,.1,12);a.rotation.z=-s*.6;const b=cyl(g,0,.13,.5,'#d8323f',s*.82,.62,.1,12);b.rotation.z=s*.1}
  if(k=='pan'){cyl(g,.95,.8,.24,'#3a3d45',0,.2,0,28);box(g,1.5,.13,.24,K,1.5,.24,0,.05);cyl(g,.5,.56,.06,'#fff',0,.35,0,20);ball(g,.2,'#ffc62e',0,.38,0).scale.y=.6}
  if(k=='duck'){const y='#ffd93b';ball(g,.62,y,0,.45,-.1).scale.set(1,.75,1.2);ball(g,.4,y,0,1.1,.3);const b=box(g,.32,.12,.36,'#ff8a1a',0,1.05,.72,.05);for(const s of[-1,1])ball(g,.07,K,s*.18,1.2,.62)}
  if(k=='halo'){const t=new THREE.Mesh(new THREE.TorusGeometry(.62,.09,10,32),glow('#ffe98a'));t.rotation.x=1.4;t.position.y=.85;g.add(t)}
  if(k=='box'){const b=box(g,1.75,1.0,1.7,'#c79a63',0,.35,0,.03);box(g,.3,1.02,1.72,'#e8d3a2',0,.35,0,.01);for(const s of[-1,1]){const f=box(g,.7,.06,1.6,'#b5884f',s*1.1,.95,0,.02);f.rotation.z=s*.5}}}
 backItem(k,c){const T=this.tilt,m=mat(c);
  if(k=='pack'){box(T,1.5,1.6,.7,m,0,1.05,-.86,.18);box(T,1.1,.7,.25,'#17171c',0,.75,-1.28,.1);for(const s of[-1,1])box(T,.24,1.9,.06,'#17171c',s*.62,1.05,.54,.02)}
  if(k=='cape'){const q=box(T,1.9,2.9,.08,m,0,.55,-.72,.03);q.rotation.x=.12;box(T,1.95,.24,.4,'#ffd23e',0,1.95,-.45,.08)}
  if(k=='wings')for(const s of[-1,1])for(let i=0;i<4;i++){const q=box(T,1.5-i*.22,.34,.1,'#ffffff',s*(1.45-i*.12),2.0-i*.34,-.75,.12);q.rotation.z=s*(.5-i*.16)}
  if(k=='balloon'){ball(T,.75,mat(c,{emissive:'#222'}),1.0,4.9,-.8).scale.y=1.15;cyl(T,.025,.025,2.6,'#fff',.8,2.9,-.7,6)}}
}
