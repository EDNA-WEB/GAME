// zlúčenie vrcholov, 3 úrovne detailu so spoločnými vrcholmi, zápis pre hru
import fs from 'fs';import zlib from 'zlib';
import {MeshoptSimplifier as S} from '/tmp/au/mo/node_modules/meshoptimizer/index.js';
await S.ready;
const OUT=[],H={};let off=0;
const put=(a)=>{const b=Buffer.from(a.buffer,a.byteOffset,a.byteLength),p=(4-b.length%4)%4;OUT.push(b,Buffer.alloc(p));const o=off;off+=b.length+p;return [o,a.length]};
const META=JSON.parse(fs.readFileSync('/tmp/au/meta.json'));
const JOB=[];for(const k of ['suv','hat','kom'])for(const [n,T] of [['body',[32000,11500,2800]],['glass',[2600,1100,360]],['wheel',[3400,1400,280]]])JOB.push([k+'_'+n,T,n=='body'?META[k].pl:[]]);
for(const [n,T,PL] of JOB){
  let f=fs.readFileSync(`/tmp/au/${n}.f32`);f=new Float32Array(f.buffer,f.byteOffset,f.length/4);
  if(PL.length){const e=[];for(const [x,z,d,tl] of PL){const w=.26,h=.056,c=[[-1,-1],[1,-1],[1,1],[-1,-1],[1,1],[-1,1]];for(const [a,b] of c)e.push(x+d*0-b*h*tl*d,a*w*d,z+b*h,d,0,tl,(a+1)/2,(b+1)/2,.7,.7,.7,.35,0,.5,1)}const g=new Float32Array(f.length+e.length);g.set(f);g.set(e,f.length);f=g}
  const N=f.length/15,m=new Map(),ix=new Uint32Array(N),V=[];
  for(let i=0;i<N;i++){const a=f.subarray(i*15,i*15+15);const k=[a[0]*2e4|0,a[1]*2e4|0,a[2]*2e4|0,Math.round(a[3]*40),Math.round(a[4]*40),Math.round(a[5]*40),...(a[13]>.9?[a[6]*1024|0,a[7]*1024|0]:[]),Math.round(a[8]*30),Math.round(a[11]*20),Math.round(a[12]*9),Math.round(a[13]*20)].join();let j=m.get(k);if(j===undefined){j=V.length;m.set(k,j);V.push(a)}ix[i]=j}
  let nv=V.length;const P=new Float32Array(nv*3),A=new Float32Array(nv*7);V.forEach((a,i)=>{P.set(a.subarray(0,3),i*3);A.set([a[3],a[4],a[5],a[8],a[9],a[10],a[13]],i*7)});
  const L=[];
  for(const [l,t] of T.entries()){let r=ix,e=0;if(t*3<ix.length){[r,e]=S.simplifyWithAttributes(ix,P,3,A,7,[l<2?.45:.2,l<2?.45:.2,l<2?.45:.2,.3,.3,.3,.4],null,t*3,1,l==2?['Permissive','Prune']:l?['Prune','Permissive']:['Prune'])}
    console.log(n,l,r.length/3,'err',e.toFixed(4));L.push(r)}
  {const mp=new Int32Array(nv).fill(-1),K=[];for(const r of L)for(let i=0;i<r.length;i++){const v=r[i];if(mp[v]<0){mp[v]=K.length;K.push(V[v])}}for(let k=0;k<L.length;k++)L[k]=Uint32Array.from(L[k],v=>mp[v]);V.length=0;V.push(...K);nv=K.length}
  const q=(k,s,C)=>{const o=new C(nv*k.length);V.forEach((a,i)=>k.forEach((c,j)=>o[i*k.length+j]=Math.max(C==Uint8Array||C==Uint16Array?0:-1e9,Math.round(a[c]*s))));return o};
  const C=nv<65536?Uint16Array:Uint32Array;
  const uv=new Float32Array(nv*2);V.forEach((a,i)=>{uv[i*2]=a[6];uv[i*2+1]=a[7]});
  const col=new Uint8Array(nv*3);V.forEach((a,i)=>{for(let j=0;j<3;j++)col[i*3+j]=Math.round(Math.sqrt(Math.min(1,a[8+j]))*255)});
  H[n]={p:put(q([0,1,2],10000,Int16Array)),n:put(q([3,4,5],127,Int8Array)),uv:put(uv),c:put(col),m:put(q([11,12,13,14],255,Uint8Array)),i:L.map(l=>put(new C(l))),b:C==Uint16Array?2:4};console.log(n,'v',nv)}
META.kom.lr=[-2.17,.62,.84];for(const k in META)delete META[k].pl;H.meta=META;
const h=Buffer.from(JSON.stringify(H));const pad=Buffer.alloc((4-h.length%4)%4,32),hl=Buffer.alloc(4);hl.writeUInt32LE(h.length+pad.length);
const z=zlib.gzipSync(Buffer.concat([hl,h,pad,...OUT]),{level:9});fs.writeFileSync('/home/claude/repo/game/a/autok.json',JSON.stringify([z.toString('base64')]));console.log('SIZE',fs.statSync('/home/claude/repo/game/a/autok.json').size)
