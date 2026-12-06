const X=5n**2880n, s=3n**1000n+5n**224n, t=3n**2008n+5n**296n;
const M=1512n, D=140, p=11n, q=19n;
const x=3n*X/5n+5n, Y=M*8192n+17n;
const primes=[];
for (let a=7;a<=D;a+=4) {
  let ok=M%BigInt(a)!==0n;
  for (let b=2;b*b<=a;b++) if (a%b===0) ok=false;
  if (ok) primes.push(BigInt(a));
}
const nu=a=>(t-s)%a===0n ? 1n : 2n;
const V=primes.reduce((z,a)=>z*(a-nu(a)),1n);
const rows=[[1n,[]]];
for (const a of primes)
  for (const [d,ps] of rows.slice())
    if (d*a<=D) rows.push([d*a,[...ps,a]]);

function poly(n) {
  let sum=0n;
  for (const [,ps] of rows) {
    let w=V;
    for (const a of ps) {
      const hit=n!==null && ((n-s)%a===0n || (n-t)%a===0n);
      w=w/(a-nu(a))*(nu(a)-(hit?a:0n));
    }
    sum+=w;
  }
  return sum;
}

const G=poly(null), R=p*p*q*q;
const H=n=>(n-s)%p===0n && (n-s)%(p*p)!==0n &&
           (n-t)%q===0n && (n-t)%(q*q)!==0n;

for (const r of [287n,1043n]) {
  const lo=(x-r)/M, hi=(x+Y-r)/M;
  let count=0n, physical=0n, byFloors=0n, joint=0n;
  for (let j=lo+1n;j<=hi;j++) if (H(r+M*j)) {
    ++count;
    physical+=poly(r+M*j);
  }
  for (let j=0n;j<R;j++) if (H(r+M*j)) {
    ++joint;
    byFloors+=(hi-j)/R-(lo-j)/R;
  }
  if (count!==byFloors || joint!==(p-1n)*(q-1n))
    throw Error("endpoint or valuation check");
  console.log(...[
    r%216n,count,joint,physical*10n**6n/G,
    -joint*V*(hi-lo)*10n**6n/(R*G)
  ].map(String));
}
