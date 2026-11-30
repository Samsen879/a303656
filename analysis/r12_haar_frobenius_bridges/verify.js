function ck(ok) { if (!ok) throw Error("certificate"); }
function pow(a,n,p) {
  let z=1n;
  for(a%=p;n;n>>=1n,a=a*a%p) if(n&1n) z=z*a%p;
  return z;
}
function prime(p) {
  for(let j=2n;j*j<=p;j++) if(p%j===0n) return false;
  return p>=2n;
}
function val(n,q) {
  let e=0;
  while(n%q===0n) { n/=q; e++; }
  return e;
}
function order(a,p) {
  let m=p-1n, d=m, factors=[];
  for(let q=2n;q*q<=m;q++) if(m%q===0n) {
    factors.push(q);
    while(m%q===0n) m/=q;
  }
  if(m>1n) factors.push(m);
  for(const q of factors)
    while(d%q===0n && pow(a,d/q,p)===1n) d/=q;
  return d;
}
const bridges=[2647n,2278207n,5834431n];
const out=bridges.map((p,i)=>{
  ck(prime(p)&&p%4n===3n);
  ck(val(p-1n,3n)===i+3&&val(p-1n,7n)===i+2);
  ck(pow(9n,(p-1n)/3n,p)!==1n&&pow(5n,(p-1n)/7n,p)!==1n);
  const a=order(9n,p), b=order(pow(5n,18n,p),p);
  ck(val(a,3n)===i+3&&val(b,7n)===i+2);
  return [p,a,b].map(String).join(" ");
});
ck(out.join(";")==="2647 1323 147;2278207 1139103 126567;5834431 2917215 324135");

const seed=[7n,19n,31n,11n,71n], p=bridges[0], target=479n;
const read=(u,v,q)=>(pow(3n,2n*u,q)+pow(5n,5n+18n*v,q))%q;
ck(order(pow(9n,2205n,p),p)===3n);
ck(order(pow(5n,18n*15n,p),p)===49n);
const hits=[];
for(let i=0n;i<3n;i++) for(let j=0n;j<49n;j++) {
  const u=2205n*i,v=15n*j;
  ck(seed.every(q=>read(u,v,q)!==3n));
  if(read(u,v,p)===target) hits.push(i+","+j);
}
ck(hits.join()==="0,0");
const t=278084640683n;
ck(t%216n===11n&&seed.every(q=>t%q===3n)&&t%p===target);
console.log(out.join("\n"));
console.log("bridge hits",hits.join(";"));
