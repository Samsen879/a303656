function check(ok) { if (!ok) throw Error("certificate"); }
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }
const lcm=(a,b)=>a/gcd(a,b)*b;
function pow(a,n,p) {
  let z=1n;
  for(a%=p;n;n>>=1n,a=a*a%p) if(n&1n) z=z*a%p;
  return z;
}
function order(a,p) {
  let z=1n;
  for(let j=1n;j<p;j++) {
    z=z*a%p;
    if(z===1n) return j;
  }
  throw Error("order");
}
const P=[7n,19n,31n,11n,71n];
const rows=[[43n,30n],[127n,55n],[211n,124n],[271n,145n],[379n,26n],
            [631n,134n],[883n,243n],[4159n,130n],[34651n,4022n]];
const Q=rows.map(r=>r[0]), all=[...P,...Q];
const E=[...P,271n,4159n], K=Q.filter(p=>!E.includes(p));
const O=new Map(all.map(p=>{
  for(let j=2n;j*j<=p;j++) check(p%j!==0n);
  return [p,[order(9n,p),order(pow(5n,18n,p),p)]];
}));
function period(S) {
  return S.reduce(([a,b],p)=>[lcm(a,O.get(p)[0]),lcm(b,O.get(p)[1])],
                  [1n,1n]);
}
check(period(E).map(String).join()==="10395,15");
check(period(all).map(String).join()==="10395,105");
check(K.every(p=>O.get(p)[1]/gcd(O.get(p)[1],15n)===7n));

function tag(c,d,u,v,p) {
  return (pow(3n,c+2n*u,p)+pow(5n,d+18n*v,p))%p;
}
let best=[];
for(let c=0n;c<2n;c++) for(let d=0n;d<18n;d++) {
  const r=11n-5n**d,z=(r-3n**c)%8n;
  if(![1,2,2,0,1,2,0,0][Number((z+8n)%8n)] ||
     !(r%3n||[9n,18n].includes((r%27n+27n)%27n))) continue;
  let n=0;
  for(let u=0n;u<315n;u++) for(let v=0n;v<5n;v++)
    n+=Number(P.every(p=>tag(c,d,u,v,p)!==3n));
  if(!best.length||n>best[2]) best=[c,d,n];
}
const [c,d,n]=best;
check(c===0n&&d===5n&&n===1341);
const read=(u,v,p)=>tag(c,d,u,v,p);
const T=new Map([...P.map(p=>[p,3n]),...rows]);
const crt=2943050544746726201417394851908979n;
check(crt%216n===11n&&[...T].every(([p,y])=>crt%p===y));
const good=(u,v,S)=>S.every(p=>read(u,v,p)!==T.get(p));
const lift=r=>Array.from({length:7},(_,j)=>r+15n*BigInt(j));
const C=lift(10n);
for(const u of [0n,945n]) check(C.every(v=>good(u,v,E)));

const hits=K.map(p=>C.findIndex(v=>read(0n,v,p)===T.get(p)));
check([...hits].sort().join()==="0,1,2,3,4,5,6");
check(C.filter(v=>good(945n,v,all)).map(String).join()==="100");

const F=(u,r)=>lift(r).map(v=>read(u,v,34651n));
const A=F(0n,10n),B=F(945n,10n);
check(new Set(A).size===7&&new Set(B).size===7);
check(A.every(y=>!B.includes(y)));
for(const u of [0n,945n]) {
  const base=[0n,5n,10n];
  check(base.every(v=>good(u,v,P)));
  check([271n,4159n].every(p=>new Set(base.map(v=>read(u,v,p))).size===3));
  check(base.every(v=>F(u,v).every(y=>F(u,10n).includes(y))));
}
console.log("first fibre hittings",hits.join());
console.log("second fibre survivor","945,100");
console.log("34651 intersection",A.filter(y=>B.includes(y)).length);
