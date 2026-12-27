import { Tree } from './lib/tree.js';
import fs from 'fs';
const V=[ // [názov, predloha, seed, výška m, listov, veľkosť listu, úprava]
 ['t1','Ash Medium',36330,5.4,6,6.0],['t2','Ash Medium',1207,4.9,6,6.0],['t3','Oak Medium',5521,5.2,5,5.8],['t4','Oak Medium',911,4.6,5,5.8],
 ['l1','Ash Medium',77,5.2,5,7.5],['l2','Oak Medium',88,5.0,4,7.5],['b1','Bush 1',11,1.0,4,3.4],['b2','Bush 1',57,1.0,4,3.4]];
const out={};
for(const [n,p,sd,H,lc,ls] of V){
 const t=new Tree();t.loadPreset(p);const o=t.options;o.seed=sd;const lo=n[0]==='l',b=n[0]==='b';
 if(!b){o.branch.children={0:lo?5:7,1:lo?3:4,2:lo?2:3};o.branch.sections={0:lo?4:7,1:lo?2:4,2:lo?2:3,3:1};o.branch.segments={0:lo?5:9,1:lo?3:5,2:3,3:3};}
 else{o.branch.children={0:4,1:3,2:2};o.branch.sections={0:3,1:3,2:3,3:2};o.branch.segments={0:4,1:3,2:3,3:3}}
 if(!b){o.branch.start[1]=.42;o.branch.length[0]*=1.12}o.leaves.count=lc;o.leaves.size=ls;t.generate();
 const g=k=>{const m=t[k].geometry;return{p:Array.from(m.attributes.position.array),n:Array.from(m.attributes.normal.array),u:Array.from(m.attributes.uv.array),i:Array.from(m.index.array)}};
 const B=g('branchesMesh'),L=g('leavesMesh');let h=0;for(let i=1;i<L.p.length;i+=3)h=Math.max(h,L.p[i]);let r=0;for(let i=0;i<L.p.length;i+=3)r=Math.max(r,Math.hypot(L.p[i],L.p[i+2]));
 console.log(n,'vetvy tri',B.i.length/3,'listy tri',L.i.length/3,'h',h.toFixed(1),'r',(r*H/h).toFixed(2));out[n]={B,L,s:H/h};
}
fs.writeFileSync('trees.json',JSON.stringify(out,(k,v)=>typeof v==='number'?+v.toFixed(4):v));
