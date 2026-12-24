/* third-generation cast: soft-shaded block bodies matched to the owner's own Roblox avatar.
   Exactly ONE person per video may use {ava:1}. Everyone else shares the body shape, cloth folds and shading, never the look. */
import {THREE,tex,lerp,grp,clamp} from './lib.js';import {Fighter,part,rb,sp,cy} from './fighter.js';import {TOP,HAT,HR} from './blok.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
const PI=Math.PI,rnd=i=>{const h=Math.sin(i*127.1+11.7)*43758.5453;return h-Math.floor(h)},V=(x,y,z)=>new THREE.Vector3(x,y,z);
const IM={};await Promise.all(['torso','band','armL','armR','legL','legR','hair'].map(async n=>{const i=new Image();i.src=`av/${n}.png`;await i.decode();IM[n]=i}));
const std=o=>new THREE.MeshStandardMaterial({roughness:.82,metalness:0,...o});
/* cloth = colour + painted design, multiplied by the real folds of the avatar picture */
const TC={};const cloth=(c,f,paint,key='')=>TC[c+f+key]??=std({map:tex(512,f=='band'?96:768,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);if(paint){g.save();g.scale(1,h/512);paint(g);g.restore()}g.globalCompositeOperation='multiply';g.drawImage(IM[f],0,0,w,h);if(paint||c!='#f4f4f7'){g.globalAlpha=.55;g.drawImage(IM[f],0,0,w,h)}})});
const SC={};const skin=c=>SC[c]??=std({color:c,roughness:.62});
const block=(p,w,h,d,m,x,y,z,v0=0,v1=1,r=.045)=>{const g=new RoundedBoxGeometry(w,h,d,4,r),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setY(i,lerp(v0,v1,u.getY(i)));const q=new THREE.Mesh(g,m);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;p.add(q);return q};
/* head: straight sides, big soft rounding top and bottom */
const HG=(()=>{const R=.69,H=.71,c=.2,p=[[0,-H]];for(let i=0;i<=8;i++){const a=-PI/2+i/8*PI/2;p.push([R-c+Math.cos(a)*c,-H+c+Math.sin(a)*c])}for(let i=0;i<=8;i++){const a=i/8*PI/2;p.push([R-.1+Math.cos(a)*.1,H-.1+Math.sin(a)*.1])}p.push([0,H]);return new THREE.LatheGeometry(p.map(a=>new THREE.Vector2(...a)),48)})();
const FG=(()=>{const g=new THREE.PlaneGeometry(1.24,1.24,40,64),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=Math.abs(p.getY(i)),r=y>.51&&p.getY(i)<0?.49+Math.sqrt(Math.max(0,.04-(y-.51)**2)):y>.61?.59+Math.sqrt(Math.max(0,.01-(y-.61)**2)):.69;p.setZ(i,Math.sqrt(Math.max(.02,r*r-x*x))+.012)}g.computeVertexNormals();return g})();
/* ---- faces: thick black line art, red mouth ---- */
const K='#000000',RED='#f4170f',FC={};
function face(o){return FC[JSON.stringify(o)]??=tex(768,768,g=>{const{ava=0,lx=0,ly=0,open=1,ang=0,small=0,brow=0,mouth='flat',tear=0,sweat=0,fem=0,bc=K,freck=0,iris='#333'}=o;g.lineCap=g.lineJoin='round';g.strokeStyle=K;g.fillStyle=K;
 const E=ava?125:290,X0=ava?167:128,LW=ava?40:30,ln=(w,...p)=>{g.lineWidth=w;g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.stroke()};
 if(freck){g.fillStyle='rgba(150,70,40,.5)';for(const s of[-1,1])for(let i=0;i<3;i++){g.beginPath();g.arc(384+s*(150+i*26),410+(i%2)*18,8,0,7);g.fill()}g.fillStyle=K}
 for(const s of[-1,1]){const x=384+s*X0+lx*20,y=E+(ava?20:0)+ly*14;
  if(ava&&ang>.3&&open<.12)ln(LW,x+s*66,y-26,x-s*56,y+32,x+s*66,y+90);
  else if(ava&&ang<=.3&&!small){if(mouth=='flat'||mouth=='frown')ln(LW,x-62,y+30,x+62,y+30);else ln(LW,x-85,E+65,x,E-85,x+85,E+65)}
  else if(!ava&&open<.12)ln(LW,x-46,y+22,x,y-24,x+46,y+22);
  else if(open<.12&&ava)ln(LW,x-s*70,y-42+30,x+s*-(-60),y+30,x-s*70,y+80);
  else if(small){g.fillStyle='#fff';g.beginPath();g.ellipse(x,y+(ava?46:0),62,66,0,0,7);g.fill();g.lineWidth=ava?26:20;g.stroke();g.fillStyle=K;g.beginPath();g.arc(x+lx*14,y+(ava?46:0),17,0,7);g.fill()}
  else{const Y=y+(ava?56:0),h=70*Math.max(open,.2)*(ava?.85:1);g.fillStyle=K;g.beginPath();g.ellipse(x,Y,ava?40:36,h,0,0,7);g.fill();if(!ava){g.fillStyle=iris;g.beginPath();g.ellipse(x,Y+h*.45,22,h*.36,0,0,7);g.fill()}g.fillStyle='#fff';g.beginPath();g.ellipse(x-10,Y-h*.4,12,17,0,0,7);g.fill();if(fem)for(const u of[0,1])ln(12,x+s*30,Y-h*.45+u*20,x+s*58,Y-h*.45-18+u*24)}
  g.strokeStyle=ava?K:bc;if(ang>.3&&!(ava&&open<.12)){const k=Math.min(1.2,ang),Y=y+(ava?-6:-84);ln(ava?38:28,x-s*70,Y+34*k,x+s*78,Y-34*k)}else if(!ava&&open>.12)ln(24,x-46,y-112-brow*14+(brow<0?s*brow*24:0),x+46,y-112-brow*14-(brow<0?s*brow*24:0));g.strokeStyle=K;
  if(tear){g.fillStyle='#58c4ff';g.strokeStyle='#1c78c8';g.lineWidth=6;for(const u of[0,.5]){const r=(tear+u)%1;g.beginPath();g.ellipse(x+s*20,E+150+r*220,17,27,0,0,7);g.fill();g.stroke()}g.strokeStyle=K}}
 if(sweat){g.fillStyle='#58c4ff';g.strokeStyle='#1c78c8';g.lineWidth=7;g.beginPath();g.moveTo(690,300);g.quadraticCurveTo(735,385,690,398);g.quadraticCurveTo(645,385,690,300);g.fill();g.stroke();g.strokeStyle=K}
 /* mouth: flat top, round bottom, thick rim. ava numbers are measured from the picture */
 const mw=ava?46:28,T=ava?291:436,D=(hw,h,t=T)=>{const r=Math.min(26,h*.2),b=()=>{g.beginPath();g.moveTo(384-hw+r,t);g.lineTo(384+hw-r,t);g.quadraticCurveTo(384+hw,t,384+hw,t+r);g.bezierCurveTo(384+hw,t+h*.68,384+hw*.6,t+h,384,t+h);g.bezierCurveTo(384-hw*.6,t+h,384-hw,t+h*.68,384-hw,t+r);g.quadraticCurveTo(384-hw,t,384-hw+r,t);g.closePath()};b();g.fillStyle=RED;g.fill();g.lineWidth=mw;g.stroke()},M=T+80;
 if(mouth=='grin')D(ava?129:88,ava?229:130);if(mouth=='shout')D(ava?(ang>.3?150:129):100,ava?(ang>.3?262:229):170);if(mouth=='o')D(ava?78:46,ava?150:92,T+24);
 if(mouth=='flat')ln(mw*.85,384-62,M,384+62,M);if(mouth=='smirk')ln(mw*.85,384-60,M+10,384+20,M+14,384+80,M-26);
 const arc=(d)=>{g.lineWidth=mw*.85;g.beginPath();g.moveTo(384-92,M-d*.5);g.quadraticCurveTo(384,M+d,384+92,M-d*.5);g.stroke()};if(mouth=='smile')arc(64);if(mouth=='frown')arc(-56);
 if(mouth=='grit'){const w=ava?138:100,h=ava?120:84;g.beginPath();g.roundRect(384-w,M-h/2+14,2*w,h,34);g.fillStyle='#fff';g.fill();g.lineWidth=mw*.8;g.stroke();ln(14,384-w,M+14,384+w,M+14);for(const a of[-.5,0,.5])ln(14,384+a*w,M-h/2+16,384+a*w,M+h/2+12)}
})}
/* ---- the avatar's hair: layered, sharp, fine-stranded ---- */
const SM=(()=>{const t=tex(512,64,g=>{g.fillStyle='#f3f3f6';g.fillRect(0,0,512,64);for(let i=0;i<620;i++){const x=rnd(i)*512,k=rnd(i+900);g.strokeStyle=k<.55?`rgba(120,122,140,${.08+rnd(i+77)*.18})`:`rgba(255,255,255,${.3+rnd(i+77)*.5})`;g.lineWidth=.6+rnd(i+31)*1.5;g.beginPath();g.moveTo(x,0);g.lineTo(x+(rnd(i+5)-.5)*10,64);g.stroke()}});t.wrapS=THREE.RepeatWrapping;return std({map:t,vertexColors:true,side:2,roughness:.7})})();
function wisp(L,pts,w,th=.32,sh=1){w*=1.32;th*=.5;const cur=new THREE.CatmullRomCurve3(pts),R=16,N=8,ps=[],ns=[],cs=[],uv=[],ix=[],o=rnd(L.length*3.7);let s0=null;for(let i=0;i<=R;i++){const u=i/R,p=cur.getPointAt(u),t=cur.getTangentAt(u);let n=V(p.x,Math.max(0,p.y-.1),p.z);n.addScaledVector(t,-n.dot(t));if(n.lengthSq()<1e-4)n.set(0,0,1);n.normalize();let s=V().crossVectors(t,n).normalize();if(s0&&s.dot(s0)<0)s.negate();s0=s.clone();const W=w*(u<.4?lerp(.45,1,Math.sin(u/.4*PI/2)):Math.pow(Math.max(.0,1-(u-.4)/.6),.8));for(let k=0;k<=N;k++){const a=k/N*2*PI,q=p.clone().addScaledVector(s,Math.cos(a)*W).addScaledVector(n,Math.sin(a)*W*th);ps.push(q.x,q.y,q.z);const nn=n.clone().multiplyScalar(.55+.45*Math.abs(Math.sin(a))).addScaledVector(s,Math.cos(a)*.42).normalize();ns.push(nn.x,nn.y,nn.z);uv.push(o+k/N*1.0,u);const e=Math.abs(Math.cos(a)),c=sh*(1-.16*Math.pow(e,6))*(u<.15?.88+u*.8:1);cs.push(c*.985,c*.985,c)}}
 for(let i=0;i<R;i++)for(let k=0;k<N;k++){const a=i*(N+1)+k;ix.push(a,a+N+1,a+1,a+1,a+N+1,a+N+2)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(ps,3));g.setAttribute('color',new THREE.Float32BufferAttribute(cs,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setAttribute('normal',new THREE.Float32BufferAttribute(ns,3));g.setIndex(ix);L.push(g)}
/* front of the hair: the owner's real hair, wrapped round the head */
const hz=(x,y)=>.95*Math.sqrt(Math.max(.02,1-(x/1.3)**2))*(y>.45?Math.sqrt(Math.max(.03,1-((y-.45)/1.06)**2)):1);
const FH=(()=>{const g=new THREE.PlaneGeometry(1000*.00268,900*.00268,64,64),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i)+(500-483)*.00268,y=p.getY(i)+(565-450)*.00268;p.setXYZ(i,x,y,hz(x,y))}g.computeVertexNormals();return g})();
const HM=(()=>{const t=new THREE.Texture(IM.hair);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.needsUpdate=true;return std({map:t,transparent:true,alphaTest:.12,side:2,roughness:.75})})();
/* picture pixels (1000x900 head crop) -> head space */
const px=(x,y)=>[(x-483)*.00268,(565-y)*.00268];
export function avaHair(H){const L=[];const cap=new THREE.Mesh(new THREE.SphereGeometry(.80,32,18,0,7,0,1.02),std({color:'#dcdce2'}));cap.position.set(0,.18,-.07);cap.scale.set(1,.98,.98);cap.castShadow=cap.receiveShadow=true;H.add(cap);const top=V(0,1.12,.12);
 /* ring layers: angle a, shoulder radius, end radius, end height */
 const ring=(n,a0,R2,y2,w,sh,sd,jr=.10,jy=.12)=>{for(let i=0;i<n;i++){const a=a0+(i+.5+(rnd(i+sd)-.5)*.6)/n*(2*PI-2*a0),r2=R2+(rnd(i+sd+20)-.5)*jr,ye=y2+(rnd(i+sd+40)-.5)*2*jy,d=(rnd(i+sd+60)-.5)*.62,S=(b,r,y)=>V(Math.sin(b)*r,y,Math.cos(b)*r*.97-.06),long=clamp((.6-y2)/1.2);wisp(L,[S(a,.10,1.10),S(a,.50,1.10-.02*long),S(a+d*.4,Math.min(.93,lerp(.5,r2,.60)+.05+.05*long),lerp(1.10,ye,.46)+.10),S(a+d,r2,ye)],w*(.8+rnd(i+sd+80)*.45),.34,sh)}};
 ring(26,.98,.93,-.70,.19,.90,1,.10,.13);ring(28,.95,1.03,-.40,.19,.93,100,.12,.16);ring(26,.92,1.08,-.10,.18,.96,200,.12,.15);ring(24,.88,1.08,.20,.18,.98,300,.12,.14);ring(20,.80,1.0,.52,.18,1,400,.12,.12);ring(18,.45,.80,.88,.18,1,500,.08,.08);ring(12,.2,.55,1.06,.17,1,600,.06,.05);
 /* crown: spikes fanning out from the parting */
 for(const[x,y,z,w]of[[300,75,-.45,.13],[215,150,-.4,.14],[150,230,-.35,.15],[400,72,-.5,.12],[480,80,-.75,.14],[560,72,-.5,.12],[660,80,-.45,.13],[745,150,-.4,.14],[810,230,-.35,.15],[360,110,-.8,.14],[600,110,-.8,.14]]){const[X,Y]=px(x,y);wisp(L,[V(X*.03,.98,.14+z*.1),V(X*.24,Math.max(1.17,Y*.86),.12+z*.4),V(X*.66,Math.max(1.17,Y*.98)+(Y<1.15?.0:.03),.10+z*.7),V(X,Y,z)],w,.36,1)}
 const f=new THREE.Mesh(FH,HM);f.renderOrder=3;f.castShadow=true;H.add(f);
 const m=new THREE.Mesh(mergeGeometries(L),SM);m.castShadow=m.receiveShadow=true;H.add(m)}
/* turn any cel-shaded, ink-outlined object into the soft look */
const MC=new Map();export function soften(root){const kill=[];root.traverse(m=>{if(!m.isMesh)return;const q=m.material;if(q.isMeshBasicMaterial&&q.side===THREE.BackSide&&m.parent?.isMesh&&m.geometry===m.parent.geometry)kill.push(m);else if(q.isMeshToonMaterial){if(!MC.has(q))MC.set(q,std({color:q.color,map:q.map,vertexColors:q.vertexColors,side:q.side,transparent:q.transparent,opacity:q.opacity,depthWrite:q.depthWrite,roughness:.72}));m.material=MC.get(q)}});kill.forEach(m=>m.parent.remove(m))}
export const LEG=2.24,TOR=2.03,WHITE='#f4f4f7';
export class Rob extends Fighter{
 constructor(p,o){super(p,{...o,w:2,h:2,a:1,hair:'none',out:'tee',collar:0,helmet:0,band:0,tails:0});o=this.o={top:'#888',pants:'#445',shoe:'#fff',skin:'#ffd2ae',...o};const A=o.ava,T=this.tilt,B=this.body,H=this.hd,k=(o.w||2)/2,W=1.5*k,D=.80*Math.sqrt(k),aw=.82*Math.sqrt(k);if(A)Object.assign(o,{top:WHITE,pants:WHITE,shoe:WHITE,skin:WHITE});
  for(const c of[...T.children])if(c!==this.head)T.remove(c);for(const l of this.legs)B.remove(l);for(const c of[...H.children])if(c!==this.h1)H.remove(c);this.h1.clear();T.position.y=LEG;this.head.position.y=TOR;H.position.y=.57;H.scale.setScalar(.8);
  const id=A?'':o.out+(o.txt||'')+o.b+(o.b2||''),pt=g=>TOP[o.out||'hoodie'](g,{b:'#fff',...o}),side=cloth(o.top,'torso'),fr=A?side:cloth(o.top,'torso',pt,id),bare=['jersey','tee','heart'].includes(o.out),sk=skin(A?'#f1f1f5':o.skin);
  const t=this.front=block(T,W,1.69,D,A?side:[side,side,side,side,fr,side],0,.34+.845,0);block(T,W*1.035,.36,D*1.03,cloth(A?WHITE:o.waist||(o.out=='dress'?o.top:'#'+new THREE.Color(o.pants).multiplyScalar(.8).getHexString()),'band'),0,.18,0);
  const pat=o.out=='stripe'?g=>TOP.stripe(g,o):o.out=='flannel'?g=>{g.globalAlpha=.5;g.fillStyle=o.b;for(let i=0;i<5;i++){g.fillRect(i*110+20,0,44,512);g.fillRect(0,i*110+30,512,44)}g.globalAlpha=1}:null;
  this.arm=[-1,1].map(s=>{const g=grp(T,s*(W/2+.02+aw/2),TOR-.30,0),sl=cloth(o.top,s<0?'armL':'armR',pat,pat?id:''),e=grp(g,0,-.70,0),sq=s<0?'armL':'armR';block(g,aw,1.0,aw,sl,0,-.20,0,.42,1);if(!bare)block(g,aw*.996,.24,aw*.996,sl,0,-.68,0,.38,.46);if(bare)block(e,aw*.97,.74,aw*.97,sk,0,-.33,0);else block(e,aw,.72,aw,sl,0,-.33,0,0,.42);const f=block(e,aw*1.03,.42,aw*1.03,o.glove?skin(o.glove):sk,0,-.90,0,0,1,.075);g.e=e;g.f=f;return g});
  this.legs=[-1,1].map(s=>{const lw=.745*k,g=grp(B,s*W*.25,LEG,0),e=grp(g,0,-.84,0),m=cloth(o.pants,A?(s<0?'legL':'legR'):(s<0?'armR':'armL'));block(g,lw,.90,D,m,0,-.45,0,.55,1);block(e,lw,1.12,D,m,0,-.54,0,0,.55);const sh=skin(o.shoe);const ft=grp(e,0,-1.12,0);block(ft,lw*1.05,.32,D*1.12,sh,0,-.12,.03,0,1,.05);block(ft,lw*1.062,.045,D*1.132,skin(A?'#dcdce2':'#f4f4fa'),0,-.19,.03,0,1,.02);g.e=e;g.ft=ft;return g});
  const hm=new THREE.Mesh(HG,sk);hm.castShadow=true;H.add(hm);this.fm=std({transparent:true,depthWrite:false,roughness:1});const f=new THREE.Mesh(FG,this.fm);f.renderOrder=2;H.add(f);
  if(A)avaHair(this.h1);else{if(HR[o.hair])HR[o.hair](this.h1,o.hc,o.hc2||'#'+new THREE.Color(o.hc).multiplyScalar(1.5).getHexString());for(const[n,...c]of o.hats||[])HAT[n](H,...c)}this.look({mouth:A?'shout':'smile'})}
 pose(q={}){super.pose(q);for(const g of this.legs)if(g.ft)g.ft.rotation.z=-g.rotation.z;return this}
 look(q={}){const o=this.o,r=(v,n)=>Math.round(v*n)/n,z={ava:o.ava?1:0,iris:o.iris,bc:o.bc||o.hc,...o.face,...q};z.lx=r(z.lx||0,6);z.ly=r(z.ly||0,6);z.open=r(z.open??1,8);z.ang=r(z.ang||0,10);z.brow=r(z.brow||0,5);z.tear=z.tear?r(z.tear%1,8)||.01:0;this.fm.map=face(z);this.fm.needsUpdate=true;return this}}
