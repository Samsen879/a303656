function check(ok) { if (!ok) throw Error("certificate mismatch"); }
function gcd(a,b) { while (b) [a,b]=[b,a%b]; return a; }
function mod(a,p) { return (a%p+p)%p; }
function pow(a,n,p) {
  let z=1n;
  for (a%=p;n;n>>=1n,a=a*a%p) if (n&1n) z=z*a%p;
  return z;
}
function prime(p) {
  for (let j=2n;j*j<=p;j++) if (p%j===0n) return false;
  return p>=2n;
}
function order(a,p) {
  let z=1n;
  for (let j=1n;j<p;j++) {
    z=z*a%p;
    if (z===1n) return j;
  }
  throw Error("order");
}
const P=[7n,19n,31n,11n,71n];
const factors=[7n,11n,19n,31n,43n,61n,71n,109n,127n,181n,
  211n,271n,379n,421n,541n,631n,883n,4159n,34651n];
check(factors.every(prime));
const small=56n*factors.slice(0,-2).reduce((a,b)=>a*b,1n);
for (const [A,G] of [[945n,small],[10395n,small*4159n*34651n]]) {
  check(gcd(9n**A-1n,5n**1890n-1n)===G);
  console.log(factors.filter(p=>G%p===0n&&p%4n===3n&&!P.includes(p))
    .map(p=>[p,order(9n,p),order(pow(5n,18n,p),p)].map(Number)));
}

function tag(c,d,u,v,p) {
  return (pow(3n,c+2n*u,p)+pow(5n,d+18n*v,p))%p;
}
function live(c,d) {
  const S=[];
  for(let u=0n;u<315n;u++) for(let v=0n;v<5n;v++)
    if(P.every(p=>tag(c,d,u,v,p)!==3n)) S.push([u,v]);
  return S;
}
let winner=[];
for(let c=0n;c<2n;c++) for(let d=0n;d<18n;d++) {
  const r=11n-5n**d;
  if (![1,2,2,0,1,2,0,0][Number(mod(r-3n**c,8n))] ||
      !(r%3n || [9n,18n].includes(mod(r,27n)))) continue;
  const S=live(c,d);
  if (!winner.length || S.length>winner[2].length) winner=[c,d,S];
}
const [c,d,S]=winner;
check(c===0n&&d===5n&&S.length===1341);
check(S[0][0]===0n&&S[0][1]===0n);
const rows=[[43n,30n],[127n,55n],[211n,124n],[271n,145n],
  [379n,26n],[631n,134n],[883n,243n],[4159n,130n],[34651n,4022n]];
const V=Array.from({length:21},(_,j)=>5n*BigInt(j));
const good=(u,v,rs)=>rs.every(([p,t])=>tag(c,d,u,v,p)!==t);
const before=V.filter(v=>good(0n,v,rows.slice(0,7)));
check(before.length===2&&before[0]===65n&&before[1]===100n);
check(V.every(v=>!good(0n,v,rows)));
let alive=0;
for(let u=0n;u<10395n;u+=945n)
  for(const v of V) alive+=Number(good(u,v,rows));
check(alive===20);

let t=11n,m=216n;
for(const [p,y] of [...P.map(p=>[p,3n]),...rows]) {
  t+=m*mod((y-t)*pow(m,p-2n,p),p);
  m*=p;
}
check(t===2943050544746726201417394851908979n);
check(m===6609612640711998702361189224488184n);
console.log("fixed u:",before.map(String),"-> 0");
console.log("retaining u lifts:",alive);
console.log("CRT:",String(t),String(m));
