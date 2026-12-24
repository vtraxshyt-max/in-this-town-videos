import {Rob,soften} from './ava.js';
import {town,cannon} from './town.js';
import {ninplaces,pagoda,gate,mask,hbd,hood,gleam,katana,sword,kunai,star,flop,shoe,melon,car,school,desk,mega,corn,ndog} from './nin.js';
import {STY} from './hair.js';import {Blok,HR,TOP,HAT} from './blok.js';
import {THREE,box,cyl,ball,grp,tex,plane,mat,glow,clamp,lerp,ss,pop} from './lib.js';
import {Fighter,CAST,PO,mixP,cow,part,rb,toon,lock,sp,cy} from './fighter.js';import {places} from './places.js';import {sets,fxkit,voxel,sign,rnd} from './sets.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||1080),H=W*16/9,PI=Math.PI;
const TM=await (await fetch('timing.json')).json();
for(const[n,u]of[['Fred','fredoka/files/fredoka-latin-700-normal'],['Mont','montserrat/files/montserrat-latin-900-normal']]){const f=new FontFace(n,`url(node_modules/@fontsource/${u}.woff2)`);await f.load();document.fonts.add(f)}
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g2=cv.getContext('2d');const lo=document.createElement('canvas');lo.width=W/6|0;lo.height=H/6|0;const gl=lo.getContext('2d');
const cam=new THREE.PerspectiveCamera(60,9/16,.3,5000);let shake=0,now=0;const S=places(sets(new THREE.Scene())),X=fxkit(S,cam);const PF={};
const C=(p,t,f=55,reach=40,roll=0)=>{cam.position.set(p[0]+Math.sin(now*83)*shake,p[1]+Math.sin(now*97+1)*shake,p[2]);cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.fov=f;cam.lookAt(...t);cam.updateMatrixWorld();const o=S.sunOff,k=Math.max(1,reach/90);S.sun.target.position.set(...t);S.sun.position.set(t[0]+o[0]*k,t[1]+o[1]*k,t[2]+o[2]*k);S.reach(reach)};
const mix=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
const CH=TM.ch.map(c=>({s:c.w.map(w=>w[0]).join(' '),w:c.w})),WD=TM.ch.flatMap(c=>c.w);
const find=(s,n)=>{const h=CH.filter(c=>c.s.startsWith(s));if(n==null&&h.length!=1)throw Error(h.length+' lines: '+s);return h[n||0]};const at=(s,n)=>find(s,n).w[0][1],wat=(s,k,n)=>find(s,n).w.at(k)[1];
