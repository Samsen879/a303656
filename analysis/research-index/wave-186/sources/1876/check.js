const assert = x => { if (!x) throw Error("check failed"); };
const X=5n**2880n, s=3n**1000n+5n**224n, t=3n**2008n+5n**296n;
const M=216n, x=3n*X/5n+5n, Y=M*4096n+17n;
const D=75, J=31, ps=[];
for (let p=7; p<=D; p+=4) {
  let prime=true;
  for (let k=2; k*k<=p; ++k) if (p%k===0) prime=false;
  if (prime) ps.push(BigInt(p));
}
const nu=ps.map(p=>(t-s)%p===0n?1n:2n);
const B=ps.reduce((z,p,i)=>z*(p-nu[i]),1n);
const R=ps.reduce((z,p)=>z*p,1n);
const end=1<<ps.length, rows=[];
const bit=(m,i)=>(m>>i)&1;
for (let m=0; m<end; ++m) {
  let d=1n;
  for (let i=0; i<ps.length; ++i) if (bit(m,i)) d*=ps[i];
  if (d<=D) rows.push([m,d]);
}
function scaled(m,f) {
  let a=B;
  for (let i=0; i<ps.length; ++i)
    if (bit(m,i)) a=a/(ps[i]-nu[i])*(nu[i]-(bit(f,i)?ps[i]:0n));
  return a;
}
const value=(f,U)=>rows.reduce((a,[m,d])=>d<=U?a+scaled(m,f):a,0n);
const gd=value(0,D), gj=value(0,J), index=ps.indexOf(19n);
const tail=f=>rows.reduce((a,[m,d])=>
  !bit(m,index)&&19n*d>BigInt(D)?a+scaled(m,f):a,0n);

let square=0n, cross=0n, hit=0n;
for (let f=0; f<end; ++f) {
  let w=1n;
  for (let i=0; i<ps.length; ++i) w*=bit(f,i)?nu[i]:ps[i]-nu[i];
  const a=value(f,D), b=value(f,J);
  square+=w*a*a;
  cross+=w*a*b;
  if (bit(f,index)) { assert(a===tail(f)); hit+=w*a*a; }
}
assert(square===R*B*gd && cross===R*B*gj);
assert(19n*hit===R*B*nu[index]*tail(0));

for (const r of [71n,179n]) {
  const lo=(x-r)/M, hi=(x+Y-r)/M;
  let hits=0, odd=0;
  for (let j=lo+1n; j<=hi; ++j) {
    const n=r+M*j;
    let f=0;
    for (let i=0; i<ps.length; ++i)
      if ((n-s)%ps[i]===0n || (n-t)%ps[i]===0n) f|=1<<i;
    if (bit(f,index)) { assert(value(f,D)===tail(f)); ++hits; }
    if ((n-s)%19n===0n && (n-s)%361n!==0n) ++odd;
  }
  console.log(String(r),String(hi-lo),hits,odd);
}
