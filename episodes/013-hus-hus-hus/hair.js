/* third-generation hair: a solid scalp shell plus thick overlapping locks that follow the head, with an anime shine band */
import {THREE,lerp,clamp} from './lib.js';import {part,rb,sp,cy} from './fighter.js';
const PI=Math.PI,rnd=i=>{const h=Math.sin(i*127.1+11.7)*43758.5453;return h-Math.floor(h)},V=(x,y,z)=>new THREE.Vector3(x,y,z);
const gm=(()=>{const t=new THREE.DataTexture(new Uint8Array([165,165,175,255,218,218,224,255,255,255,255,255]),3,1);t.minFilter=t.magFilter=THREE.NearestFilter;t.needsUpdate=true;return t})();
const HM=new THREE.MeshToonMaterial({vertexColors:true,gradientMap:gm,side:2});
/* scalp surface: v 0 = crown, 1 = where the sides start, beyond 1 = straight down */
const R0=.765,YT=.80,YS=.24;const S=(a,v,o=0)=>{let r,y;if(v<1){const t=v*PI/2;r=(R0)*Math.pow(Math.sin(t),.72);y=YS+(YT-YS)*Math.pow(Math.cos(t),.62);r+=o*Math.sin(t);y+=o*Math.cos(t)}else{r=R0+o;y=YS-(v-1)}return V(Math.sin(a)*r,y,Math.cos(a)*r)};
const shade=(c,u,edge)=>{const k=u<.12?.80:u>.8?lerp(1,.86,(u-.8)/.2):1;const q=c.clone().multiplyScalar(k);const s=Math.max(0,1-Math.abs(u-.40)/.085);if(s>0&&edge<.62){const h={};c.getHSL(h);q.lerp(new THREE.Color().setHSL(h.h,Math.min(1,h.s*1.15),Math.min(.97,h.l+.26)),.34*Math.min(1,s*1.6))};return q};
/* a lock: list of points, widest in the middle, sharp tip, always lying flat against the head */
export function strand(H,pts,w,col,th=.42,tip=1){const cur=new THREE.CatmullRomCurve3(pts),R=20,N=12,ps=[],cs=[],ix=[],c=new THREE.Color(col);let ps0=null;for(let i=0;i<=R;i++){const u=i/R,p=cur.getPointAt(u),t=cur.getTangentAt(u);let n=V(p.x,Math.max(0,p.y-.1)*1.1,p.z).normalize();n.addScaledVector(t,-n.dot(t));if(n.lengthSq()<1e-4)n.set(0,0,1);n.normalize();const s=V().crossVectors(t,n).normalize();if(ps0&&s.dot(ps0)<0){s.negate()}ps0=s.clone();const W=w*(u<.45?lerp(.62,1,Math.sin(u/.45*PI/2)):Math.pow(Math.max(0,1-(u-.45)/.55),.72*tip));for(let k=0;k<N;k++){const a=k/N*2*PI,q=p.clone().addScaledVector(s,Math.cos(a)*W).addScaledVector(n,Math.sin(a)*W*th);ps.push(q.x,q.y,q.z);const e=shade(c,u,Math.abs(Math.cos(a)));cs.push(e.r,e.g,e.b)}}
 for(let i=0;i<R;i++)for(let k=0;k<N;k++){const a=i*N+k,b=i*N+(k+1)%N;ix.push(a,a+N,b,b,a+N,b+N)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(ps,3));g.setAttribute('color',new THREE.Float32BufferAttribute(cs,3));g.setIndex(ix);g.computeVertexNormals();{const t=cur.getTangentAt(1),h=cur.getTangentAt(0),q=g.attributes.normal;for(let k=0;k<N;k++){q.setXYZ(R*N+k,t.x,t.y,t.z);q.setXYZ(k,-h.x,-h.y,-h.z)}}return part(H,g,HM,0,0,0,.026)}
/* a = angle round the head (0 front), d = drift, v0 -> v1 down the head, f = how far the tip flicks out */
const L=(H,c,a,d,v0,v1,w,f=.05,o=.05,th)=>strand(H,[0,.3,.62,.86,1].map(u=>S(a+d*u*u,lerp(v0,v1,u),o+(u>.6?f*((u-.6)/.4)**1.6:0))),w,c,th);
/* spike that leaves the head */
const K=(H,c,a,v,out,up,w,bend=0)=>{const p=S(a,v,-.12),q=S(a,v,.26),n=V(Math.sin(a+bend)*out,up,Math.cos(a+bend)*out);return strand(H,[p,q,q.clone().addScaledVector(n,.5).add(V(0,.07,0)),q.clone().add(n)],w,c,.6)};
const sweep=(H,c,a,ta,up,bk,w,x=0)=>{const p=S(a,.92,.03),q=S(a,.62,.15),m=S(lerp(a,ta,.6),.30,.22),e=S(ta,.42,.16).add(V(Math.sin(ta)*bk*.8+x,up*.9,-bk));return strand(H,[p,q,m,e],w,c,.5)};
/* closed shell: whole top, sides and back; open at the face */
const shell=(H,c,low=.42,front=.98,half=.98)=>{const A=48,B=16,ps=[],cs=[],ix=[],q=new THREE.Color(c).multiplyScalar(.84);for(let i=0;i<=A;i++){const a=-PI+i/A*2*PI,k=clamp((Math.abs(a)-half)/.16),e=lerp(front,1+low,k*k*(3-2*k));for(let j=0;j<=B;j++){const p=S(a,e*j/B,.0);ps.push(p.x,p.y,p.z);cs.push(q.r,q.g,q.b)}}for(let i=0;i<A;i++)for(let j=0;j<B;j++){const a=i*(B+1)+j;ix.push(a,a+1,a+B+1,a+1,a+B+2,a+B+1)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(ps,3));g.setAttribute('color',new THREE.Float32BufferAttribute(cs,3));g.setIndex(ix);g.computeVertexNormals();return part(H,g,HM,0,0,0,.02)};
const wrap=(H,c,o)=>{const{n=11,from=1.0,v1=1.55,w=.25,f=.1,j=.16,v0=.2,off=.05}=o;for(let i=0;i<n;i++){const u=i/(n-1),a=from+u*(2*PI-2*from);L(H,c,a,(rnd(i+n)-.5)*.16,v0+rnd(i)*.1,v1+(i%2?j:0)-rnd(i+5)*.06,w,f*(i%2?1.2:.7),off+(i%2)*.035)}};
export const STY={
 /* the monarch: swept back, layered, sharp, clear face */
 monarch:(H,c,c2)=>{shell(H,c,.5,.92);wrap(H,c,{n:11,from:1.12,v1:1.62,w:.27,f:.26,j:.22});wrap(H,c,{n:8,from:1.45,v1:1.18,w:.29,f:.34,j:.14,v0:.1,off:.13});
  /* swept back over the top: each lock starts at the hairline and its tip lifts off behind */
  for(const[a,ta,up,bk,w,k,x]of[[-1.05,-1.5,.06,.30,.25,c,.02],[1.02,1.75,.10,.36,.26,c,.22],[-.74,-.95,.30,.30,.25,c,.10],[.80,1.25,.34,.30,.27,c,.26],[-.16,-.05,.66,.22,.22,c2,.26],[-.46,-.45,.48,.34,.27,c,.16],[.16,.34,.86,.26,.29,c,.34],[.50,.80,.56,.32,.27,c,.36]])sweep(H,k,a,ta,up,bk,w,x);
  for(const[a,d,v1,w,f,k]of[[-.86,-.12,1.30,.19,.10,c],[-.52,-.20,1.12,.21,.12,c],[-.17,-.22,1.10,.20,.12,c2],[.14,.30,1.08,.21,.13,c],[.52,.22,1.16,.20,.12,c],[.88,.12,1.32,.19,.10,c]])L(H,k,a,d,.42,v1,w,f*.8,k==c2?.17:.14)},
 /* the snack carrier: overgrown messy bowl, one cowlick */
 mop:(H,c,c2)=>{shell(H,c,.42);wrap(H,c,{n:11,from:1.05,v1:1.50,w:.28,f:.09,j:.10});wrap(H,c,{n:8,from:1.35,v1:1.14,w:.30,f:.12,j:.10,v0:.1,off:.12});
  for(const[a,d,v1,w]of[[-.92,-.06,1.32,.22],[-.60,.10,1.13,.23],[-.26,-.08,1.09,.23],[.08,.12,1.14,.23],[.42,-.08,1.08,.23],[.74,.06,1.16,.22],[1.0,.04,1.34,.21]])L(H,c,a,d,.18,v1,w,.05,.09);
  strand(H,[V(0,.72,-.05),V(.02,1.02,-.05),V(.16,1.2,-.02),V(.40,1.17,.04)],.12,c2,.7);strand(H,[V(-.06,.72,-.1),V(-.12,.95,-.12),V(-.28,1.05,-.1),V(-.42,.98,-.06)],.10,c,.7)},
 /* red hunter: swept to one side */
 side:(H,c,c2)=>{shell(H,c,.46,.9);wrap(H,c,{n:11,from:1.12,v1:1.52,w:.27,f:.18,j:.14});wrap(H,c,{n:7,from:1.5,v1:1.1,w:.30,f:.24,v0:.1,off:.12});
  for(const[a,d,v0,v1,w,k]of[[-.55,-.42,.14,1.26,.23,c],[-.40,.62,.12,1.06,.26,c2],[-.34,1.0,.10,1.10,.27,c],[-.20,1.22,.10,1.28,.25,c]])L(H,k,a,d,v0,v1,w,.10,.11);for(const[a,ta,up,bk]of[[-.95,-1.6,.10,.26],[.85,1.5,.16,.26],[-.62,-1.1,.24,.24],[.5,.95,.28,.26]])sweep(H,c,a,ta,up,bk,.24)},
 /* long hair, soft fringe, high ponytail when tail = 1 */
 long:(H,c,c2,tail)=>{shell(H,c,.55);wrap(H,c,{n:12,from:1.02,v1:tail?1.45:2.15,w:.27,f:tail?.04:.12,j:.12});wrap(H,c,{n:8,from:1.5,v1:tail?1.1:1.8,w:.29,f:.06,v0:.1,off:.11});for(const s of[-1,1])L(H,c,s*.98,s*.02,.25,1.95,.17,.04,.12);
  for(const[a,d,v1,w,k]of[[-.72,-.14,1.24,.21,c],[-.40,-.10,1.10,.22,c],[-.08,-.06,1.06,.21,c2],[.24,.08,1.08,.22,c],[.56,.12,1.16,.21,c]])L(H,k,a,d,.18,v1,w,.05,.09);
  if(tail){part(H,cy(.2,.24,.2,18),'#ffd23e',0,.86,-.42,.025).rotation.x=-.7;for(let i=0;i<7;i++){const x=(i-3)*.12;strand(H,[V(x*.4,.86,-.45),V(x*1.2,1.28,-.85),V(x*2.2,.7,-1.3),V(x*2.8+(i%2?.05:-.05),-.5-(i%3)*.22,-1.2)],.24,i==4?c2:c,.7)}}},
 /* examiner: neat parting and a bun */
 bun:(H,c,c2)=>{shell(H,c,.34,.9,.92);wrap(H,c,{n:11,from:1.15,v1:1.32,w:.27,f:-.03,j:.04,off:.03});for(const[a,d,v1,w]of[[.12,-.95,1.20,.27],[.16,-.62,.99,.26],[.20,.62,1.02,.25],[.22,.86,1.22,.24]])L(H,c,a,d,.14,v1,w,.02,.08);for(const s of[-1,1])L(H,c,s*1.02,0,.8,1.75,.085,.05,.09);const b=part(H,sp(.40),HMs(c),0,1.02,-.22,.035);b.scale.set(1.1,.92,1.05);for(let i=0;i<5;i++){const a=i/5*2*PI;strand(H,[V(Math.sin(a)*.1,1.40,-.22+Math.cos(a)*.1),V(Math.sin(a+.5)*.36,1.30,-.22+Math.cos(a+.5)*.36),V(Math.sin(a+1)*.46,1.02,-.22+Math.cos(a+1)*.46),V(Math.sin(a+1.5)*.34,.80,-.22+Math.cos(a+1.5)*.34)],.15,c,.4)}part(H,cy(.30,.34,.12,20),'#ffd23e',0,.76,-.2,.02)},
 /* flat top with a clean fade */
 flat:(H,c)=>{const q='#'+new THREE.Color(c).lerp(new THREE.Color('#7a4a30'),.45).getHexString();shell(H,q,.18,.90,.90);const m=part(H,rb(1.42,.62,1.42,.3,1.0,1.0),HMs(c),0,.72,-.03,.035);for(const k of[-1,1])part(H,rb(.12,.5,.5,.05),HMs(c),k*.73,.30,.05,.02)},
 /* short wavy office hair */
 wavy:(H,c,c2)=>{shell(H,c,.3,.9);wrap(H,c,{n:12,from:1.12,v1:1.34,w:.25,f:.05,j:.05});for(const[a,d,v1,w,k]of[[-.62,-.30,1.10,.24,c],[-.34,.50,.96,.28,c],[-.26,.92,1.0,.28,c2],[-.12,1.12,1.14,.25,c]])L(H,k,a,d,.12,v1,w,.12,.15,.6)}};
const MC={};function HMs(c){return MC[c]??=new THREE.MeshToonMaterial({color:c,gradientMap:gm})}
