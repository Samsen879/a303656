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

const qs=new Set();
for(let d=3;d<=15;d+=2)
  for(const q of factors(Number(9n**BigInt(d)-1n)))
    if(q>=7 && q%4===3) qs.add(q);

const caps=[];
for(const q of [...qs].sort((a,b)=>a-b)) {
  const a=ord(9,q), b=ord(25,q);
  if(Math.max(a,b)>15) continue;
  const M=Array(q).fill(0);
  for(let i=0;i<a;i++) for(let j=0;j<b;j++)
    M[Number((P(9,i,q)+P(25,j,q))%BigInt(q))]++;
  const h=Math.max(...M);
  const [u,v]=q===7?[2,9]:q===11?[3,25]:q===31?[1,15]:[5,81];
  if(h*v>u*a*b) throw Error("capacity");
  caps.push([q,h,a*b]);
}
console.log(JSON.stringify(caps));
console.log(JSON.stringify([7,43,431,947].map(p=>[p,ord(9,p),ord(25,p)])));

const s=(k,p)=>Number((P(9,231*k,p)+25n)%BigInt(p));
const a=s(0,431), b=s(1,947), killed=[];
for(let k=0;k<43;k++) {
  if(s(k,7)===2 || s(k,43)===2) throw Error("old gate");
  if(s(k,431)===a || s(k,947)===b) killed.push(k);
}
console.log(a,b,JSON.stringify(killed),43-killed.length);
