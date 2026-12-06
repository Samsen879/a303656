function P(a,n,m) {
  a=BigInt(a); m=BigInt(m);
  let r=1n;
  for(n=BigInt(n);n;n>>=1n,a=a*a%m) if(n&1n) r=r*a%m;
  return r;
}
function factors(n) {
  const out=[];
  for(let d=2;d*d<=n;d+=d===2?1:2) if(n%d===0) {
    out.push(d);
    while(n%d===0) n/=d;
  }
  if(n>1) out.push(n);
  return out;
}
function ord(a,p) {
  let r=p-1;
  for(const d of factors(r))
    while(r%d===0 && P(a,r/d,p)===1n) r/=d;
  return r;
}

const limit=10_000_000, bad=new Uint8Array(limit+1);
for(let p=2;p*p<=limit;p++) if(!bad[p])
  for(let n=p*p;n<=limit;n+=p) bad[n]=1;
let count=0;
const W3=[], W5=[];
for(let p=7;p<=limit;p+=4) if(!bad[p]) {
  count++;
  const q=BigInt(p), e=q-1n, m=q*q;
  const a=P(3,e,m), b=P(5,e,m);
  if(a===1n) W3.push([p,String(b)]);
  if(b===1n) W5.push([p,String(a)]);
  if(a===1n && b===1n) throw Error("simultaneous candidate");
}
console.log(count,JSON.stringify(W3),JSON.stringify(W5));

const qs=new Set();
for(let d=3;d<=15;d+=2)
  for(const q of factors(Number(9n**BigInt(d)-1n)))
    if(q>=7 && q%4===3) qs.add(q);
const caps=[];
for(const q of [...qs].sort((a,b)=>a-b)) {
  const a=ord(9,q), b=ord(25,q);
  if(Math.max(a,b)>15) continue;
  const bins=new Map();
  for(let i=0;i<a;i++) for(let j=0;j<b;j++) {
    const s=Number((P(9,i,q)+P(25,j,q))%BigInt(q));
    bins.set(s,(bins.get(s)??0)+1);
  }
  const u=Math.max(...bins.values()), d=a*b;
  const cap=q===7?[2,9]:q===11?[3,25]:q===31?[1,15]:[5,81];
  if(u*cap[1]>d*cap[0]) throw Error("capacity");
  caps.push([q,a,b,u]);
}
console.log(JSON.stringify(caps));

console.log([ord(9,131),ord(25,131)],[ord(9,43),ord(25,43)]);
let cut=0;
const before=new Set(), after=new Set();
for(let i=0;i<21;i++) for(let j=0;j<21;j++) {
  const s=Number((P(9,i,43)+P(25,j,43))%43n);
  before.add(s);
  const h=2n-P(9,i,49)-P(25,j,49);
  if(h%7n===0n && h%49n!==0n) cut++;
  else after.add(s);
}
console.log(21*21,cut,before.size,after.size);
