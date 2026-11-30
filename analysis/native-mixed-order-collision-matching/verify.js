function ck(v) { if (!v) throw Error("certificate"); }
function pow(a,n,p) {
  let z=1n;
  for(a%=p;n;n>>=1n,a=a*a%p) if(n&1n) z=z*a%p;
  return z;
}
function order(a,p) {
  let z=1n;
  for(let j=1;j<Number(p);j++) {
    z=z*a%p;
    if(z===1n) return j;
  }
  throw Error("order");
}
const P=[7n,19n,31n,11n,71n], Q=[4159n,43n,34651n], g=463n;
const seed=566731091n, crt=1058064684177807323867n;
const T=[1056n,30n,11925n], ban=106n;
ck(seed%216n===11n && P.every(p=>seed%p===3n));
ck(crt%216n===11n && P.every(p=>crt%p===3n));
ck(Q.every((p,i)=>crt%p===T[i]) && crt%g===ban);
for(const p of [...P,...Q,g])
  for(let j=2n;j*j<=p;j++) ck(p%j!==0n);
const orders=[...Q,g].map(p=>[
  order(pow(9n,945n,p),p),order(pow(5n,18n*165n,p),p)]);
ck(JSON.stringify(orders)==="[[11,1],[1,7],[11,7],[11,7]]");

const read=(u,v,p)=>(pow(3n,2n*u,p)+pow(5n,5n+18n*v,p))%p;
const grid=[];
for(let i=0;i<11;i++) for(let j=0;j<7;j++) {
  const u=8n+945n*BigInt(i),v=165n*BigInt(j);
  ck(P.every(p=>read(u,v,p)!==3n));
  grid.push({i,j,L:Q.map(p=>read(u,v,p)),b:read(u,v,g)});
}
const at=(i,j)=>grid.find(e=>e.i===i&&e.j===j);
const E=grid.filter(e=>e.b!==ban);
const mask=e=>e.L.reduce((m,z,i)=>m|(z===T[i]?1<<i:0),0);
const corners=[at(3,0),at(6,1),at(3,1)];
ck(corners.every(e=>E.includes(e)));
ck(corners.map(mask).join()==="5,6,3" && !E.some(e=>mask(e)===7));

const M=[1,0,2,3,4,5,6].map((i,j)=>at(i,j));
ck(M.every(e=>E.includes(e)) && new Set(M.map(e=>e.i)).size===7);
ck(new Set(M.map(e=>e.L[2])).size===7 && new Set(M.map(e=>e.b)).size===7);
const stats=[E.length,new Set(E.map(e=>e.L[2])).size,
             new Set(E.map(e=>e.L.join())).size];
ck(stats.join()==="75,74,75");
console.log("pair masks",corners.map(mask).join());
console.log("live, mixed, joint",stats.join());
console.log("matching columns",M.map(e=>e.i).join());
