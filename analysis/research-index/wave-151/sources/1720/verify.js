function fac(n) {
  const f=[];
  for(let d=2;d*d<=n;d++) if(n%d===0) {
    let u=1;
    while(n%d===0) {n/=d;u*=d;}
    f.push([d,u]);
  }
  if(n>1) f.push([n,n]);
  return f;
}
function ord(a,p) {
  let x=1;
  for(let i=1;;i++) {
    x=x*a%p;
    if(x===1) return i;
  }
}
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }

const rows=[7,11,43,947], seed=new Set([947]);
const M=new Map(rows.map(q=>{
  const a=ord(9,q), b=ord(25,q);
  return [q,a/gcd(a,b)*b];
}));
const all=[...new Set(rows.concat(
  [...M.values()].flatMap(m=>fac(m).map(([p])=>p))
))].sort((a,b)=>b-a);
const F=new Map(), product=()=>[...F.values()].reduce((a,b)=>a*b,1);
let peak=1;

for(const q of all) {
  if(M.has(q)&&!seed.has(q)&&!F.has(q)) throw Error("missing ancestor");
  for(const [p,u] of fac(M.get(q)??1))
    F.set(p,Math.max(F.get(p)??1,u));
  const joint=product();
  peak=Math.max(peak,joint);
  F.delete(q);
  console.log(q,M.get(q)??1,joint,product());
}
const C=new Set([3,11]), edges=[];
for(const q of rows) {
  const a=fac(M.get(q)).map(([p])=>p).filter(p=>!C.has(p));
  if(a.length>1) throw Error("uncovered conflict");
  if(q!==947&&!C.has(q)&&a.length) edges.push([q,a[0]]);
}
console.log(peak**2,JSON.stringify(edges),43**2*7**2);
