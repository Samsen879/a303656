#!/usr/bin/env node
"use strict";

function checkComplement(limit=5000000){
const f=new Int32Array(limit+1);for(let d=2;d*d<=limit;d++)if(!f[d])for(let n=d*d;n<=limit;n+=d)if(!f[n])f[n]=d;
function fs(n){const z=[];while(n>1){const p=f[n]||n;let e=0;do{n/=p;e++}while(n%p===0);z.push([p,e]);}return z;}
function pow(g,e,m){let t=1;for(;e;e>>>=1,g=g*g%m)if(e&1)t=t*g%m;return t;}
function bigPow(g,e,m){let b=BigInt(g)%m,t=1n;for(;e;e>>>=1,b=b*b%m)if(e&1)t=t*b%m;return t;}
const B=5n**18n;
function ord(g,p,F){let n=p-1;for(const [q] of F)while(n%q===0&&pow(g,n/q,p)===1)n/=q;return n;}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
const rows=[];
for(let p=5;p<=limit;p+=2)if(!f[p]){
 const b0=pow(5,18,p);
 if(p%4===1){const m=BigInt(p)**2n;if(bigPow(9,p-1,m)!==1n || (p!==5&&bigPow(B,p-1,m)!==1n))continue;}
 const F=fs(p-1),a=ord(9,p,F),b=p===5?1:ord(b0,p,F),A=fs(a),D=fs(b);
 const L=Math.max(A.at(-1)?.[0]||1,D.at(-1)?.[0]||1);
 if(p>=L*L)rows.push([p,a,b,A,D,b0]);
}
function peel(rows){
 const rounds=[];
 while(true){const T=[new Map(),new Map()];
  rows.forEach((r,i)=>{for(let j=0;j<2;j++)for(const [q,e] of r[3+j]){const v=T[j].get(q);if(!v||v[0]<e)T[j].set(q,[e,[i]]);else if(v[0]===e)v[1].push(i);}});
  const kill=new Uint8Array(rows.length);
  for(const M of T)for(const [q,[_,I]] of M)if(I.length<q)for(const i of I)kill[i]=1;
  const next=rows.filter((_,i)=>!kill[i]);if(next.length===rows.length)return [rows,rounds];rounds.push(rows.length-next.length);rows=next;
 }
}
const S=1_000_000_000;
function ceil(n,d){return Math.floor((n+d-1)/d);}
function phaseSavings(R){
 const sav=Array(36).fill(0);let computed=0, tight=0;
 for(const [p,a,b,_A,_D,h] of R)if(p<=6000){
  tight++;
  if(a===1||b===1)continue;
  if(p%4!==3)throw Error("unhandled small split core");
  const A=Array.from({length:a},(_,i)=>pow(9,i,p)),D=Array.from({length:b},(_,i)=>pow(h,i,p));
  const cache=new Map(), l=a/gcd(a,b)*b, low=ceil(S,Math.max(a,b));
  for(let c=0;c<2;c++)for(let d=0;d<18;d++){
   const s=pow(5,d,p)*pow(3,c*(p-2),p)%p,k=pow(s,l,p);
   if(!cache.has(k)){
    // Scan every residue independently via membership of the scaled second cycle.
    const H=new Uint8Array(p);for(const y of D)H[s*y%p]=1;
    let max=0;for(let n=0;n<p;n++){let h=0;for(const x of A){let q=n-x;if(q<0)q+=p;h+=H[q];}if(h>max)max=h;}
    cache.set(k,ceil(S*max,a*b));computed++;
   }
   sav[c*18+d]+=low-cache.get(k);
  }
 }
 return {sav,computed,tight};
}
return [12250,12251,12343,1e6,limit].map(Y=>{
  const selected=rows.filter(r=>r[0]<=Y),[R,rounds]=peel(selected);
  const coarse=R.reduce((s,r)=>s+ceil(S,Math.max(r[1],r[2])),0);
  return {Y,selected:selected.length,split:selected.filter(r=>r[0]%4===1).length,core:R.length,rounds,coarse,...(Y===limit?phaseSavings(R):{})};
});
}

const result=checkComplement();
const final=result.at(-1);
const assert=require("node:assert/strict");
assert.deepEqual(result.map(x=>[x.Y,x.selected,x.split,x.core,x.coarse]),[[12250,244,0,0,0],[12251,245,0,51,492108312],[12343,247,0,51,492108312],[1000000,12204,0,5075,993321915],[5000000,53474,0,23793,1081137075]]);
assert.deepEqual(final.rounds,[21914,6809,646,312]);
assert.deepEqual(final.sav,[313498958,302941657,344493950,284579923,337555498,280911400,318630403,284359429,318631734,212243557,341036522,306794432,340852625,302920841,315150710,262357701,322454294,280932216,83979532,289668341,274293347,245772720,270070803,264373717,185638520,271158716,248358528,166874209,269934200,293632141,207860742,286344736,248495131,223550498,251424575,267697322]);
assert.equal(final.coarse-Math.min(...final.sav),997157543);
assert.equal(final.sav.indexOf(Math.min(...final.sav)),18);
assert.equal(final.tight,136);
assert.equal(final.computed,370);
console.log(JSON.stringify(result,null,2));
