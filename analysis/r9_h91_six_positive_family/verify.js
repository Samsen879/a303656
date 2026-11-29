#!/usr/bin/env node
"use strict";
const assert=require("node:assert/strict");
const W=57835539838939579847397420872545596n;
const L=2667480879278358809874206740893979257463072487388413043311423106913312757799096n;
const factors=[["2",3],["3",2],["7",3],["11",2],["19",2],["23",2],["31",2],["43",2],["47",2],["59",2],["67",2],["71",2],["79",2],["83",2],["103",2],["107",2],["127",2],["131",2],["139",2],["151",2],["163",2],["167",2],["179",2]].map(([p,e])=>[BigInt(p),BigInt(e)]);
assert.equal(factors.reduce((v,[p,e])=>v*p**e,1n),L);
for(const [p] of factors)for(let j=2n;j*j<=p;j++)assert.notEqual(p%j,0n);
function val(n,p){assert.notEqual(n,0n);let e=0n;while(n%p===0n){n/=p;e++;}return e;}
const coords=[[0,[0,-6,20],[0,12,10]],[5,[2,-4,20],[1,8,10]],[17,[4,0,20],[1,0,10]],[18,[3,0,20],[3,0,10]],[26,[5,0,20],[-1,0,10]],[29,[2,0,20],[5,0,10]]];
for(const [a,x,y] of coords){
  const c=Array(5).fill(0);
  for(let i=0;i<3;i++)for(let j=0;j<3;j++)c[i+j]+=x[i]*x[j]+y[i]*y[j];
  assert.deepEqual(c,[a,0,180,0,500]);
}
const F=z=>500n*z**4n+180n*z*z;
const T=F(W), lift=[(2000n*W**3n+360n*W)*L,(3000n*W*W+180n)*L**2n,2000n*W*L**3n,500n*L**4n];
assert(W>0n&&2n*W<L&&T>100n);
assert([T,...lift].every(x=>x%28224n===0n));
assert.equal(val(T+16n,587n),1n);
function certify(c,S){return S.map(s=>{
  const n=c*T+BigInt(s), e=val(n,2n);
  if(n/2n**e%4n===3n&&lift.every(r=>r*c%2n**(e+2n)===0n))return [s,"2unit",Number(e)];
  for(const [p] of factors)if(p%4n===3n){
    const e=val(n,p);
    if(e%2n===1n&&lift.every(r=>r*c%p**(e+1n)===0n))return [s,p.toString(),Number(e)];
  }
  throw Error("uncertified shift "+s);
});}
const even=certify(1n,[24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44]);
const odd=certify(2n,Array.from({length:31},(_,i)=>4*i-31));
assert.deepEqual(even,[[24,"2unit",3],[27,"2unit",0],[28,"2unit",2],[30,"2unit",1],[31,"2unit",0],[32,"2unit",5],[34,"59",1],[36,"103",1],[37,"31",1],[38,"2unit",1],[39,"2unit",0],[40,"67",1],[41,"19",1],[42,"3",1],[43,"2unit",0],[44,"2unit",2]]);
assert.deepEqual(odd,[[-31,"103",1],[-27,"3",3],[-23,"23",1],[-19,"31",1],[-15,"3",1],[-11,"11",1],[-7,"7",1],[-3,"3",1],[1,"163",1],[5,"179",1],[9,"59",1],[13,"67",1],[17,"167",1],[21,"3",1],[25,"19",1],[29,"127",1],[33,"3",1],[37,"47",1],[41,"131",1],[45,"83",1],[49,"7",3],[53,"79",1],[57,"3",1],[61,"107",1],[65,"71",1],[69,"3",1],[73,"43",1],[77,"7",1],[81,"3",5],[85,"151",1],[89,"139",1]]);
console.log("6 polynomial square identities; 47 permanent true negatives; complete H91 UNKNOWN");
