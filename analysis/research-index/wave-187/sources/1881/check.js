const D=1000, M=216, s=3**8+5**8, t=3**16+5**8;
function factors(n) {
  const a=[];
  for (let p=2;p*p<=n;++p)
    while (n%p===0) { a.push(p); n/=p; }
  if (n>1) a.push(n);
  return a;
}
const rows=[];
for (let d=1;d<=D;++d) {
  const f=factors(d);
  if (f.every(p=>p%4===3 && M%p) && f.length===new Set(f).size)
    rows.push([d,f]);
}
const primes=rows.filter(([d,f])=>f.length===1).map(([d])=>d);
const nu=p=>BigInt(1+Number((t-s)%p!==0));
const B=primes.reduce((w,p)=>w*(BigInt(p)-nu(p)),1n);
function scaled(u,v) {
  let z=B;
  for (const p of u) z=z/(BigInt(p)-nu(p))*BigInt(p);
  for (const p of v) z=z/(BigInt(p)-nu(p))*nu(p);
  return z;
}
const x=50000000, Y=200000;
for (const [r,n] of [[71,50040359],[71,50162183],[179,50059475]]) {
  if (!(x<n && n<=x+Y && n%M===r)) throw Error("endpoint");
  const a=factors(n-s).filter(p=>p%4===3);
  const b=factors(n-t).filter(p=>p%4===3);
  if (a.length!==2 || b.length!==2 || a[0]===a[1] || b[0]===b[1])
    throw Error("Boolean check");
  let num=0n, den=0n;
  for (const [d,f] of rows) {
    den+=scaled([],f);
    if (!f.every(p=>a.includes(p)||b.includes(p))) continue;
    const w=rows.reduce((z,[e,g])=>
      e*d<=D && !g.some(p=>f.includes(p)) ? z+scaled(f,g) : z,0n);
    num+=f.length%2 ? -w : w;
  }
  console.log(r,n,a,b,String(num*10n**6n/den));
}
