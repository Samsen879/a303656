function check(ok) { if (!ok) throw Error("certificate"); }
function gcd(a,b) { while (b) [a,b]=[b,a%b]; return a; }
function lcm(a,b) { return a/gcd(a,b)*b; }
function pow(a,n,p) {
  let z=1n;
  for (a%=p;n;n>>=1n,a=a*a%p) if (n&1n) z=z*a%p;
  return z;
}
function prime(p) {
  for (let j=2n;j*j<=p;j++) if (p%j===0n) return false;
  return p>=2n;
}
function ord(a,p) {
  let z=1n;
  for (let j=1n;j<p;j++) {
    z=z*a%p;
    if (z===1n) return j;
  }
  throw Error("order");
}
const P=[7n,19n,31n,11n,71n];
const rows=[[43n,30n],[127n,55n],[211n,124n],[271n,145n],[379n,26n],
            [631n,134n],[883n,243n],[4159n,130n],[34651n,4022n]];
const Q=rows.map(r=>r[0]), all=[...P,...Q];
check(all.every(prime));
const O=new Map(all.map(p=>[p,[ord(9n,p),ord(pow(5n,18n,p),p)]]));
function period(S) {
  return S.reduce(([a,b],p)=>[lcm(a,O.get(p)[0]),lcm(b,O.get(p)[1])],
                  [1n,1n]);
}
function cost(S,B,E) {
  const [a,b]=period([...E,...S.filter(p=>!B.includes(p))]);
  let u=0n,v=1n;
  for(const p of B) {
    const [x,y]=O.get(p);
    const h=x/gcd(x,a),k=y/gcd(y,b),d=h>k?h:k;
    u=u*d+v; v*=d;
    const g=gcd(u,v); u/=g; v/=g;
  }
  return [u,v];
}
const fmt=([a,b])=>a+"/"+b;
const tail=[4159n,34651n];
const lower=Q.filter(p=>![271n,...tail].includes(p));
const core=[...lower,34651n], E=[...P,271n,4159n];
check(period(E).map(String).join()==="10395,15");
let S=Q, path=[];
for(const B of [tail,[271n],lower]) {
  const z=cost(S,B,P);
  check(z[0]<z[1]); path.push(fmt(z));
  S=S.filter(p=>!B.includes(p));
}
check(S.length===0 && path.join()==="2/11,1/3,6/7");
check(fmt(cost(Q,Q,P))==="101/77");
for(let h=1;h<2**core.length;h++) {
  const B=core.filter((_,j)=>h>>j&1);
  check(fmt(cost(core,B,E))===(B.length===7?"1/1":B.length+"/1"));
}
for(const p of core) {
  const B=core.filter(q=>q!==p);
  check(fmt(cost(B,B,E))==="6/7");
}
console.log("shell",path.join(),"whole",fmt(cost(Q,Q,P)),
            "protected core",core.length);

function tag(c,d,u,v,p) {
  return (pow(3n,c+2n*u,p)+pow(5n,d+18n*v,p))%p;
}
function live(c,d) {
  let n=0;
  for(let u=0n;u<315n;u++) for(let v=0n;v<5n;v++)
    n+=Number(P.every(p=>tag(c,d,u,v,p)!==3n));
  return n;
}
let best=[];
for(let c=0n;c<2n;c++) for(let d=0n;d<18n;d++) {
  const r=11n-5n**d,z=(r-3n**c)%8n;
  if(![1,2,2,0,1,2,0,0][Number((z+8n)%8n)] ||
     !(r%3n||[9n,18n].includes((r%27n+27n)%27n))) continue;
  const n=live(c,d);
  if(!best.length||n>best[2]) best=[c,d,n];
}
const [c,d,n]=best;
check(c===0n&&d===5n&&n===1341);
const T=new Map([...P.map(p=>[p,3n]),...rows]);
const crt=2943050544746726201417394851908979n;
check(crt%216n===11n&&[...T].every(([p,y])=>crt%p===y));
const good=(u,v,L)=>L.every(p=>tag(c,d,u,v,p)!==T.get(p));
const fiber=Array.from({length:7},(_,i)=>10n+15n*BigInt(i));
check(fiber.every(v=>good(0n,v,E)));
check(fiber.every(v=>!good(0n,v,core)));
check(good(945n,65n,all));
console.log("extinct fiber",fiber.map(String).join(),"live address 945,65");
