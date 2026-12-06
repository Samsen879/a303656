const X=5n**2880n, s=3n**1000n+5n**224n, t=3n**2008n+5n**296n;
const M=1512n, p=11n, q=19n, B=230;
const x=3n*X/5n+5n, Y=M*8192n+17n;
const mod=(a,m)=>(a%m+m)%m;
const roots=l=>new Set([String(mod(s,l)),String(mod(t,l))]);
const P=roots(p), Q=roots(q), np=BigInt(P.size), nq=BigInt(Q.size);
const nu=l=>BigInt(roots(l).size);

const primes=[];
for (let l=7;l<=B;l+=4) {
  let prime=M%BigInt(l)!==0n;
  for (let d=2;d*d<=l;++d) if (l%d===0) prime=false;
  if (prime) primes.push(BigInt(l));
}
const scale=primes.reduce((z,l)=>z*(l-nu(l)),1n);
const rows=[[1n,[]]];
for (const l of primes)
  for (const [d,a] of rows.slice())
    if (d*l<=B) rows.push([d*l,[...a,l]]);
let G=0n;
for (const [,a] of rows) {
  let w=scale;
  for (const l of a) w=w/(l-nu(l))*nu(l);
  G+=w;
}

const allowed=[];
for (let i=0n;i<p && allowed.length<2;++i)
  if (!P.has(String(i))) allowed.push(i);
const [a,b]=allowed, period=p*p*q;
const h1=n=>(BigInt(mod(n,p)===a)-BigInt(mod(n,p)===b)) *
            (Q.has(String(mod(n,q))) ? 0n : q);
const h2=n=>BigInt(mod(n,p*p)===a)-BigInt(mod(n,p*p)===a+p);
const avoid=n=>!P.has(String(mod(n,p)))&&!Q.has(String(mod(n,q)));

for (const r of [287n,1043n]) {
  const lo=(x-r)/M, hi=(x+Y-r)/M;
  let g1=0n,g2=0n,cross=0n,a1=0n,a2=0n,count=0n,byFloors=0n;
  for (let j=0n;j<period;++j) {
    const n=r+M*j, u=h1(n), v=h2(n);
    g1+=u*u; g2+=v*v; cross+=u*v;
    if (avoid(n)) { a1+=u*u; a2+=v*v; ++count; }
    byFloors+=(u*u+v*v)*((hi-j)/period-(lo-j)/period);
  }
  let raw=0n;
  for (let j=lo+1n;j<=hi;++j) {
    const n=r+M*j;
    raw+=h1(n)**2n+h2(n)**2n;
  }
  if (cross!==0n || raw!==byFloors ||
      period*a1*(p-np)*(q-nq)!==count*g1*p*q ||
      period*a2*(p-np)!==count*g2*p ||
      G*(p-np)*(q-nq)<scale*p*q)
    throw Error("restriction or endpoint identity");

  console.log(...[r%216n,g1,g2,count,raw,
    raw*period-(hi-lo)*(g1+g2)].map(String));
}
