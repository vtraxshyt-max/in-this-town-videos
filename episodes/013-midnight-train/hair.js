/* sculpted hair: every style is one or two solid shells whose strands flow from the crown and end in shaped tips */
import {THREE} from './lib.js';import {part} from './fighter.js';
const PI=Math.PI,rnd=i=>{const h=Math.sin(i*91.7+4.3)*43758.5453;return h-Math.floor(h)},sm=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
const gm=(()=>{const t=new THREE.DataTexture(new Uint8Array([150,148,165,255,215,213,224,255,255,255,255,255]),3,1);t.minFilter=t.magFilter=THREE.NearestFilter;t.needsUpdate=true;return t})();
const wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
/* o: n strands, e(a) hairline height at angle a (0 = face), tip length of the points, R radius, top height, g groove depth, part angle, sw sweep, fl flare at the ends, pt sharpness */
export function shell(H,c,o){o={n:12,e:()=>0,tip:.3,R:.8,top:1.02,g:.09,part:.5,sw:.35,fl:0,pt:1,sd:1,puff:.05,z:-.03,shine:1,...o};
 const S=o.n*12,V=26,P=[],C=[],I=[],base=new THREE.Color(c),dark=o.dk?new THREE.Color(o.dk):base.clone().multiplyScalar(.5),lite=base.clone().lerp(new THREE.Color('#ffffff'),o.hi??.4),t=new THREE.Color();
 for(let i=0;i<=S;i++){const a0=(i%S)/S*2*PI-PI,wa=a0+.16*Math.sin(a0*3+o.sd)+.07*Math.sin(a0*7+o.sd*2),p=((wa+PI)/(2*PI))*o.n,k=((Math.floor(p)%o.n)+o.n)%o.n,f=p-Math.floor(p),x=Math.abs(2*f-1),lb=Math.pow(1-x*x,.55),tp=Math.pow(1-Math.pow(x,1.25),o.pt),d=wrap(a0-o.part),sw=o.sw*(o.split?Math.tanh(d*2.2)*Math.exp(-d*d/2.2):Math.exp(-d*d/1.6)),ln=o.tip*(.62+.75*rnd(k+o.sd*13)),lift=(rnd(k+o.sd*31)-.35)*(o.m??.05);
  for(let j=0;j<=V;j++){const v=j/V,yc=o.yc??.60,a=a0+sw*Math.pow(v,1.3),E=Math.min(yc-.06,o.e(wrap(a0+sw)))-ln*tp;let r,y,w=0;if(v<.5){const h=v/.5*PI/2;r=o.R*Math.pow(Math.sin(h),.72);y=yc+(o.top-yc)*Math.pow(Math.cos(h),.8)}else{w=(v-.5)/.5;r=o.R;y=yc+(E-yc)*w}
   const gr=o.g*(lb-1)*sm(.06,.5,v),m=1+(gr+lift*sm(.1,.6,v)+o.puff*Math.sin(Math.PI*Math.min(1,v*1.25)))/o.R;r=r*m+o.fl*w*w-(o.tuck??.05)*sm(.7,1,w);
   P.push(Math.sin(a)*r,y+gr*.7*(1-w)*sm(.02,.3,v),Math.cos(a)*r+o.z);
   t.copy(dark).lerp(base,sm(.25,.72,lb+.7*(1-sm(.04,.34,v))));const hb=Math.exp(-Math.pow((v-.40-.035*rnd(k+3))/.045,2))*sm(.45,.95,lb)*o.shine;t.lerp(lite,hb*.7);t.lerp(dark,.16*sm(.6,1,w));C.push(t.r,t.g,t.b)}}
 for(let i=0;i<S;i++)for(let j=0;j<V;j++){const a=i*(V+1)+j,b=a+V+1;I.push(a,a+1,b,b,a+1,b+1)}
 const G=new THREE.BufferGeometry();G.setAttribute('position',new THREE.Float32BufferAttribute(P,3));G.setAttribute('color',new THREE.Float32BufferAttribute(C,3));G.setIndex(I);G.computeVertexNormals();
 /* weld the seam normals */const N=G.attributes.normal;for(let j=0;j<=V;j++){const b=S*(V+1)+j,v=new THREE.Vector3(N.getX(j)+N.getX(b),N.getY(j)+N.getY(b),N.getZ(j)+N.getZ(b)).normalize();N.setXYZ(j,v.x,v.y,v.z);N.setXYZ(b,v.x,v.y,v.z)}for(let i=0;i<=S;i++)N.setXYZ(i*(V+1),0,1,0);
 const m=part(H,G,c,0,0,0,.022);m.material=new THREE.MeshToonMaterial({vertexColors:true,gradientMap:gm,side:THREE.DoubleSide});return m}
/* hairline: front height, side height, back height */
export const line=(f,s,b,w=.95)=>a=>{const x=Math.abs(a);return x<w?f+(s-f)*sm(w*.62,w,x):s+(b-s)*sm(w,2.1,x)};
/* thick swept spikes that grow out of the crown, sunk into the shell so there are no gaps */
const tuft=(H,c,n,sd)=>{for(let i=0;i<n;i++){const a=(i+.5)/n*2*PI+rnd(i+sd)*.3,L=.85+.35*rnd(i+sd*3),g=new THREE.ConeGeometry(.27,L,8,6);const p=g.attributes.position;for(let k=0;k<p.count;k++){const u=(p.getY(k)+L/2)/L;p.setZ(k,p.getZ(k)*.62+u*u*.26)}g.computeVertexNormals();const q=part(H,g,c,Math.sin(a)*.46,1.10,Math.cos(a)*.46-.05,.022);q.rotation.order='YXZ';q.rotation.set(.75+.3*rnd(i+sd*7),a+.35,0);q.material=new THREE.MeshToonMaterial({color:c,gradientMap:gm})}};
export const HAIR2={
 /* messy boy hair: under layer, then a big swept top layer */
shag:(H,c)=>{shell(H,c,{n:15,e:line(.62,-.12,-.42,1.12),tip:.24,R:.79,top:.88,g:.09,sw:0,sd:4,shine:0});shell(H,c,{n:14,e:line(.46,.24,.02,1.08),tip:.46,R:.88,top:1.12,part:.1,sw:.3,sd:2,pt:.75,puff:.08,g:.15,fl:.15,tuck:0,m:.14});tuft(H,c,7,2)},
 /* long hair with a center part */
 long:(H,c,c2)=>{const dk=c2;shell(H,c,{n:15,dk,e:a=>Math.abs(a)<1.05?.64:line(.5,-1.0,-1.75,1.1)(a),tip:.5,R:.79,top:.88,g:.13,sw:0,sd:4,fl:.26,tuck:0,shine:0,m:.1});shell(H,c,{n:13,dk,e:line(.54,-.05,-.3,1.06),tip:.40,R:.87,top:1.12,part:.1,sw:.36,sd:2,pt:.7,puff:.07,g:.17,fl:.13,tuck:0,m:.16});tuft(H,c,7,3)},
 /* chunky swoop: few, wide strands */
 bacon:(H,c)=>{shell(H,c,{n:14,e:line(.64,-.06,-.36,1.12),tip:.22,R:.79,top:.88,g:.09,sw:0,sd:5,shine:0});shell(H,c,{n:12,e:line(.50,.26,.06,1.1),tip:.44,R:.89,top:1.18,part:-.1,sw:-.42,sd:9,pt:.62,puff:.10,g:.18,fl:.2,tuck:0,m:.2});tuft(H,c,8,5)},
 bun:(H,c)=>{shell(H,c,{n:16,e:line(.46,-.1,-.45,1.0),tip:.22,R:.84,top:1.06,part:0,sw:.4,split:1,sd:6,g:.09});const m=shell(H,c,{n:9,e:()=>-.1,tip:.25,R:.4,top:.62,g:.05,sw:.2,sd:2,shine:.6});m.position.set(0,1.12,-.25);m.scale.setScalar(.8)}};
