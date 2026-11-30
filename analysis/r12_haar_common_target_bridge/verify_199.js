function ck(x) { if (!x) throw Error("certificate failed"); }
function pow(a,n,p) {
  let z=1n;
  for (a%=p; n; n>>=1n,a=a*a%p) if (n&1n) z=z*a%p;
  return z;
}
function factors(n) {
  const f=[];
  for (let q=2n;q*q<=n;q++) if (n%q===0n) {
    let w=1n;
    while (n%q===0n) { n/=q; w*=q; }
    f.push([q,w]);
  }
  if (n>1n) f.push([n,n]);
  return f;
}
function ord(a,p) {
  let d=p-1n;
  for (const [q] of factors(d))
    while (d%q===0n && pow(a,d/q,p)===1n) d/=q;
  return d;
}
const read=(u,v,p)=>(pow(3n,2n*u,p)+pow(5n,5n+18n*v,p))%p;
const seed=[7n,19n,31n,11n,71n];
const rows=[
  [23n,11n,11n,121n],[43n,21n,7n,49n],[67n,11n,11n,121n],
  [79n,39n,13n,169n],[127n,63n,7n,127n],[131n,65n,65n,169n],
  [151n,25n,25n,151n],[199n,99n,11n,199n],[211n,105n,35n,211n]
];
const active=[];
for (let p=7n;p<=211n;p+=4n) {
  if (seed.includes(p) || factors(p)[0][0]!==p) continue;
  const a=ord(9n,p), b=ord(pow(5n,18n,p),p);
  let y=p;
  for (const [q,w] of [...factors(a),...factors(b)])
    if (q*w>y) y=q*w;
  if (y<=211n) active.push([p,a,b,y]);
}
ck(String(active)===String(rows));
const pc=x=>x.toString(2).replace(/0/g,"").length;
function masks(q,primes) {
  const out=primes.map(()=>new Map());
  for (let i=0n;i<q;i++) for (let j=0n;j<q;j++) {
    const bit=1n<<(q*i+j);
    primes.forEach((p,k)=>{
      const h=out[k], t=read(315n*i,5n*j,p);
      h.set(t,(h.get(t)||0n)|bit);
    });
  }
  return out;
}
function unions(a,b) {
  const out=new Set();
  for (const x of a.values()) for (const y of b.values()) out.add(x|y);
  return out;
}
const max=(values,c=0n)=>Math.max(...[...values].map(x=>pc(x|c)));
const [a,b,c]=masks(11n,[23n,67n,199n]), old=unions(a,b);
ck(max(old)===21 && c.size===99 && max(c.values())===2);
const tally=[0,0,0];
for (let t=0n;t<199n;t++) tally[23-max(old,c.get(t)||0n)]++;
ck(String(tally)==="16,68,115");
ck(pc(a.get(0n)|b.get(0n)|c.get(141n))===23);
const [d]=masks(5n,[151n]), [e,f]=masks(13n,[79n,131n]);
ck(max(d.values())===1 && pc(d.get(106n))===1);
ck(max(unions(e,f))===8 && pc(e.get(77n)|f.get(81n))===8);
const v=Array.from({length:7},(_,i)=>5n*BigInt(i));
ck(v.every(j=>[...seed,43n].every(p=>read(0n,j,p)!==3n)));
for (const p of [127n,211n]) ck(new Set(v.map(j=>read(0n,j,p))).size===7);
ck(read(0n,0n,127n)===78n && read(0n,5n,211n)===200n);
const p=[43n,23n,67n,127n,151n,79n,131n,199n,211n];
const t=[3n,0n,0n,78n,106n,77n,81n,141n,200n];
const n=289895688687557431767764171n;
ck(n%216n===11n && seed.every(q=>n%q===3n));
ck(p.every((q,k)=>n%q===t[k]));
const den=7*25*169*121;
console.log(tally.join(" "),`${6*24*161*98}/${den}`,`${5*24*161*98}/${den}`);
