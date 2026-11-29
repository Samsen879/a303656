#!/usr/bin/env node
"use strict";
const assert=require("node:assert/strict");
const R=new Set(Array.from({length:16},(_,a)=>Array.from({length:16},(_,b)=>(a*a+b*b)%16)).flat());
const minima=Array(8).fill(Infinity);
let tests=0;
for(let phase=0;phase<16;phase++){
  const J=Array.from({length:10},(_,i)=>i).filter(i=>R.has((i+phase)%16));
  for(let mask=1;mask<2**J.length;mask++){
    const A=J.filter((_,i)=>(mask>>i)&1);
    const T=new Set(A.flatMap(a=>[1,2,3,4].map(t=>a+t)));
    minima[A.length]=Math.min(minima[A.length],T.size);
    assert(5*T.size>=9*A.length);
    tests++;
  }
}
assert.equal(tests,896);
assert.deepEqual(minima.slice(1),[4,5,6,8,9,12,13]);
const B=728124478262287756416n;
const rows=new Map([[-6,"-3","242708159420762585470"],[-5,"-1171","621797163332440441"],[-4,"-7","104017782608898250916"],[-3,"-3","242708159420762585471"],[-2,"-131","5558202124139601194"],[-1,"-728124478262287756415","1"],[0,"26676449496","4060975320"],[1,"-311","2341236264508963847"],[2,"16430749037","21404554757"],[3,"-3","242708159420762585473"],[4,"26937879176","1573258962"],[5,"-127","5733263608364470523"],[6,"-3","242708159420762585474"],[7,"-823","884719900683217201"],[8,"24921571982","10346000590"],[9,"-43","16933127401448552475"],[10,"4397797299","26622994895"],[11,"-728124478262287756427","1"],[12,"-3","242708159420762585476"],[13,"-79","9216765547623895651"],[14,"-11","66193134387480705130"],[15,"-3","242708159420762585477"],[16,"22537286796","14838975104"],[17,"-7","104017782608898250919"],[18,"9390616653","25297051155"],[19,"-728124478262287756435","1"],[20,"15851409260","21837062594"],[21,"-3","242708159420762585479"],[22,"-364062239131143878219","2"],[23,"-907","802783327742323877"],[24,"-3","242708159420762585480"],[25,"-11","66193134387480705131"],[26,"6233560081","26253898891"]].map(([j,a,b])=>[j,[BigInt(a),BigInt(b)]]));
assert.equal(rows.size,33);
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function classify(H){
  const good=new Set();
  for(let j=-6;j<=H-1;j++){
    const n=B+BigInt(j),[a,b]=rows.get(j);
    if(a>=0n){assert.equal(a*a+b*b,n);good.add(j);}
    else{assert.equal((-a)*b,n);assert.equal((-a)%4n,3n);assert.equal(gcd(-a,b),1n);}
  }
  const inner=[...good].filter(j=>j>=0&&j<=H-7), S=[2,4,6,8];
  const internalTargets=new Set(inner.flatMap(j=>S.map(s=>j+s)));
  const U=[];
  for(let j=2;j<=H+1;j++)if(S.some(s=>good.has(j-s)))U.push(j);
  return [H,inner.length,U.length,internalTargets.size];
}
const output=[13,17,27].map(classify);
assert.deepEqual(output.map(x=>x.slice(0,3)),[[13,3,7],[17,5,9],[27,8,14]]);
assert.equal(output[0][3],6);
console.log(output);
