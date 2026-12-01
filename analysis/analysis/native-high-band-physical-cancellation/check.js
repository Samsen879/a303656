const X=5n**2880n, s=3n**1000n+5n**224n, t=3n**2008n+5n**296n;
const M=1512n, p=11n, q=19n, C=p*p*q*q, d=31n, a=7n;
const x=3n*X/5n+5n, Y=M*8192n+17n;
const gcd=(a,b)=>b ? gcd(b,a%b) : a;
const hit=n=>(n-s)%p===0n && (n-s)%(p*p)!==0n &&
             (n-t)%q===0n && (n-t)%(q*q)!==0n;

for (const r of [287n,1043n]) {
  const lo=(x-r)/M, hi=(x+Y-r)/M, T=hi-lo, K=16n;
  let b=(K*T+d-1n)/d;
  while ((a*b)%d!==1n || gcd(b,C)!==1n) ++b;
  const c=(a*b-1n)/d;
  if (a*b-c*d!==1n || b*d<K*T || gcd(c,b)!==1n)
    throw Error("fraction lift");

  let count=0n, byFloors=0n;
  for (let j=lo+1n;j<=hi;++j) if (hit(r+M*j)) ++count;
  for (let j=0n;j<C;++j)
    if (hit(r+M*j)) byFloors+=(hi-j)/C-(lo-j)/C;
  if (count!==byFloors || gcd(b,C*d)!==1n)
    throw Error("physical gate or period");
  console.log(...[r%216n,T,b,c,count].map(String));
}
