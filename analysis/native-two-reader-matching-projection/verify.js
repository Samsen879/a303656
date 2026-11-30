function ck(ok) { if (!ok) throw Error("certificate"); }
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
const t=2943050544746726201417394851908979n;
const T=new Map([...P.map(p=>[p,3n]),...rows]);
ck(t%216n===11n && [...T].every(([p,y])=>t%p===y));
for(const p of T.keys())
  for(let j=2n;j*j<=p;j++) ck(p%j!==0n);

const p=34651n,q=4159n;
const O=r=>[order(9n,r),order(pow(5n,18n,r),r)].map(Number);
ck(O(p).join()==="693,35" && O(q).join()==="2079,3");
ck(O(271n).join()==="15,3");
const small=rows.map(r=>r[0]).filter(r=>![271n,p,q].includes(r));
ck(small.every(r=>{
  const [a,b]=O(r);
  return 945%a===0 && 35%b===0;
}));

// Frozen winning phase (0,5).
const read=(u,v,r)=>(pow(3n,2n*u,r)+pow(5n,5n+18n*v,r))%r;
const good=(u,v,S)=>S.every(r=>read(u,v,r)!==T.get(r));
ck(good(0n,0n,P));
const cols=Array.from({length:11},(_,i)=>945n*BigInt(i));
const sets=cols.map(u=>new Set(Array.from({length:7},(_,j)=>
  read(u,10n+15n*BigInt(j),p))));
ck(sets.every(S=>S.size===7));
let bad=0;
for(let i=0;i<11;i++) for(let j=0;j<i;j++)
  bad+=Number([...sets[i]].some(y=>sets[j].has(y)));
ck(bad===0);

const D=Array.from({length:7},(_,j)=>5n*BigInt(j))
  .filter(v=>good(0n,v,small));
const L=[0n,5n,10n].filter(v=>good(0n,v,[271n]));
ck(D.map(String).join()==="30" && L.map(String).join()==="5,10");

const before=[...T.keys()].filter(r=>r!==p);
const H=new Map(), pin=[];
let n=0;
for(const u of cols) for(let v=0n;v<105n;v+=5n) {
  const predicted=D.includes(v%35n) && L.includes(v%15n) &&
                  good(u,v,[q]);
  ck(good(u,v,before)===predicted);
  if(!predicted) continue;
  const y=read(u,v,p);
  H.set(y,(H.get(y)||0)+1);
  n++;
  if(v===100n && read(u,v,q)===906n) pin.push([u,y]);
}
ck(n===21 && H.size===11 && Math.max(...H.values())===2);
ck(pin.length===1 && pin[0][0]===0n && pin[0][1]===4022n);
console.log("disjoint pairs",55-bad);
console.log("live, reads, max multiplicity",n,H.size,Math.max(...H.values()));
console.log("protected exact query",pin.length,pin.filter(([,y])=>y!==T.get(p)).length);
