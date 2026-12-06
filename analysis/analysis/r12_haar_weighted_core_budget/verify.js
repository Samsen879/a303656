function ck(v) { if(!v) throw Error("certificate"); }
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }
const lcm=(a,b)=>a/gcd(a,b)*b;
function pow(a,n,p) {
  let z=1n;
  for(a%=p;n;n>>=1n,a=a*a%p) if(n&1n) z=z*a%p;
  return z;
}
function prime(p) {
  for(let d=2n;d*d<=p;d++) if(p%d===0n) return false;
  return p>=2n;
}
function ord(a,p) {
  let z=1n;
  for(let j=1n;j<p;j++) {
    z=z*a%p;
    if(z===1n) return j;
  }
  throw Error("order");
}
function layers(n) {
  const out=[];
  for(let q=2n;q<=n;q++) if(n%q===0n) {
    let w=1n;
    while(n%q===0n) { n/=q; w*=q; out.push([q,w]); }
  }
  return out;
}
const P=[7n,19n,31n,11n,71n], seedOrders=[315n,5n];
const panel=[];
for(let p=7n;p<=631n;p+=4n) if(prime(p)&&!P.includes(p)) {
  const a=ord(9n,p), b=ord(pow(5n,18n,p),p);
  const F=[layers(a),layers(b)];
  let cut=p;
  for(const [q,w] of F.flat()) if(q*w>cut) cut=q*w;
  if(cut<=631n) panel.push({p,a,b,F,cut});
}
const bit=i=>1n<<BigInt(i);
function groups(S) {
  const edges=new Map();
  for(const [i,r] of S.entries()) for(let k=0;k<2;k++)
    for(const [q,w] of r.F[k]) if(seedOrders[k]%w!==0n) {
      const key=k+":"+q+":"+w;
      edges.set(key,(edges.get(key)||0n)|bit(i));
    }
  return [...new Set(edges.values())];
}
function best(S) {
  const d=S.reduce((D,r)=>lcm(lcm(D,r.a),r.b),1n);
  let candidates=new Set([0n]), m=null, block=0n;
  for(const I of groups(S))
    for(const B of [...candidates]) candidates.add(I|B);
  for(const B of candidates) if(B) {
    let [U,V]=seedOrders;
    for(const [i,r] of S.entries()) if(!(B&bit(i))) {
      U=lcm(U,r.a); V=lcm(V,r.b);
    }
    let x=0n;
    for(const [i,r] of S.entries()) if(B&bit(i)) {
      const a=r.a/gcd(r.a,U), b=r.b/gcd(r.b,V);
      x+=d/(a>b?a:b);
    }
    if(m===null||x<m) { m=x; block=B; }
  }
  return [m,d,block];
}
function half(S) {
  let a=1n,b=1n;
  while(S.length) {
    const [m,d,B]=best(S);
    if(m===null||2n*m>d) return {S,a,b,m,d};
    a*=d-m; b*=d;
    S=S.filter((_,i)=>!(B&bit(i)));
  }
  return {S,a,b};
}
const events=[...new Set(panel.map(r=>r.cut))]
  .filter(Y=>Y>96n).sort((a,b)=>Number(a-b));
ck(events.length===23 && events.at(-1)===631n);
for(const Y of [96n,...events.slice(0,-1)])
  ck(half(panel.filter(r=>r.cut<=Y)).S.length===0);
const {S:K,a,b,m,d}=half(panel);
ck(panel.length===28 && K.map(r=>r.p).join()==="43,127,211,631");
ck(7n*m===4n*d);
const f=gcd(3n*a,7n*b);
ck(3n*a/f===1572864n && 7n*b/f===96673577n);
ck((82n*1572864n)**10n*631n**9n>(315n*96673577n)**10n);

let G=new Map(groups(panel).map((x,i,A)=>[i,new Set(A.map(
  (y,j)=>j!==i&&(x&y)?j:-1).filter(j=>j>=0))]));
ck(G.size===13);
let width=0;
while(G.size) {
  const score=N=>{
    let z=0;
    for(const x of N) for(const y of N)
      if(x!==y&&!G.get(x).has(y)) z++;
    return z;
  };
  const [i,N]=[...G].sort((a,b)=>score(a[1])-score(b[1])||
    a[1].size-b[1].size||a[0]-b[0])[0];
  width=Math.max(width,N.size);
  for(const x of N) {
    G.get(x).delete(i);
    for(const y of N) if(x!==y) G.get(x).add(y);
  }
  G.delete(i);
}
ck(width===2);

const seed=566731091n;
ck(seed%216n===11n && P.every(p=>seed%p===3n));
const v=Array.from({length:7},(_,j)=>5n*BigInt(j));
const read=(y,p)=>(1n+pow(5n,5n+18n*y,p))%p;
ck(v.every(y=>P.every(p=>read(y,p)!==3n)));
const targets=K.map((r,j)=>read(v[j],r.p));
const stay=v.filter(y=>K.every((r,j)=>read(y,r.p)!==targets[j]));
ck(targets.join()==="30,55,124,22" && stay.join()==="20,25,30");
console.log("first 631, core",K.map(r=>r.p).join(), "width",width);
console.log("relative floor 1572864/96673577, live",stay.join());
