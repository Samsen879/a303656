#!/usr/bin/env node
"use strict";
const assert=require("node:assert/strict");
let f=0,g=0;
for(let x=0;x<243;x+=3){
  assert.equal((x**3-9*x)%81,0);
  f+=Number((x**3+54)%243===0);g+=Number((9*x+54)%243===0);
}
assert.deepEqual([f,g],[0,9]);
assert.equal((1**3+2)/3,(1+2)/3);
const rows=[];
for(const [p,d] of [[3,-1],[3,1],[5,-1],[5,2]]){
  const m=p**5;let all=0,first=0;
  for(let b=0;b<m;b+=p){
    const B=b**3-p*p*b;
    for(let a=0;a<m;a+=p){
      const A=a*a;
      if((A+B)%m!==0)continue;
      assert.equal(a%(p*p),0);
      first++;
      const keep=(3*A+2*B+p**4*d)%m===0;
      assert.equal(keep,((a/(p*p))**2+d)%p===0);
      all+=Number(keep);
    }
  }
  rows.push([p,d,all,first]);
}
assert.deepEqual(rows,[[3,-1,486,729],[3,1,0,729],[5,-1,3750,9375],[5,2,0,9375]]);
for(const p of [3,5,7]){
  let good=0,bad=0;
  for(let x=0;x<p**6;x+=p*p){good+=Number((x*x)%p**6===0);bad+=Number((x*x+p**5)%p**6===0);}
  assert.deepEqual([good,bad],[p**3,0]);
}
console.log("All derivative, right-side, and next-layer separation controls passed.");
