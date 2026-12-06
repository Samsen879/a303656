function ck(ok) { if (!ok) throw Error("certificate"); }
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }
const lcm=(a,b)=>a/gcd(a,b)*b;
function pow(a,n,p) {
  let z=1n;
  for(a%=p;n;n>>=1n,a=a*a%p) if(n&1n) z=z*a%p;
  return z;
}
function ord(a,p) {
  let z=1n;
  for(let j=1n;j<p;j++) {
    z=z*a%p;
    if(z===1n) return j;
  }
  throw Error("order");
}
const P=[7n,19n,31n,11n,71n], C=[163n,19531n,379n];
for(const p of [...P,...C]) {
  ck(p%4n===3n);
  for(let d=2n;d*d<=p;d++) ck(p%d!==0n);
}
const O=C.map(p=>[ord(9n,p),ord(pow(5n,18n,p),p)]);
ck(O.map(t=>t.join()).join(";")==="81,3;3255,7;189,7");
ck(19531n===(5n**7n-1n)/4n);
const U=lcm(315n,O[1][0]),V=lcm(5n,O[0][1]);
ck(U===9765n&&V===15n);

const read=(u,v,p)=>(pow(3n,2n*u,p)+pow(5n,5n+18n*v,p))%p;
const ban=[read(2n,0n,C[0]),read(2n,0n,C[1]),284n];
ck(ban.join()==="109,3206,284");
let head=0,live=0;
const M=new Map(),is=new Set(),js=new Set();
for(let i=0;i<9;i++) for(let j=0;j<7;j++) {
  const u=2n+U*BigInt(i),v=V*BigInt(j);
  ck(P.every(p=>read(u,v,p)!==3n));
  const pass=C.slice(0,2).every((p,k)=>read(u,v,p)!==ban[k]);
  ck(pass===(i!==0&&j!==0));
  if(pass) head++;
  const ok=pass&&read(u,v,C[2])!==ban[2];
  if(ok) { live++; is.add(i); js.add(j); }
  M.set(i+","+j,Number(ok));
}
ck(head===48&&live===42&&is.size===8&&js.size===6);
ck([M.get("1,3"),M.get("1,4"),M.get("2,3"),M.get("2,4")].join()
   ==="1,0,0,1");
const t=551432776909153835n;
ck(t%216n===11n&&P.every(p=>t%p===3n)&&C.every((p,j)=>t%p===ban[j]));
ck([...P,...C].reduce((a,p)=>a*p,216n)===839207611548355896n);
console.log("before, after, u-support, v-support",head,live,is.size,js.size);
console.log("minor",M.get("1,3"),M.get("1,4"),M.get("2,3"),M.get("2,4"));
