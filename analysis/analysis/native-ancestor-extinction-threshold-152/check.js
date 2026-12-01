function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }
function pow(a,n,m) {
  let r=1n;
  for(a=BigInt(a),n=BigInt(n),m=BigInt(m);n;n>>=1n,a=a*a%m)
    if(n&1n) r=r*a%m;
  return r;
}
function factors(n) {
  const s=[];
  for(let d=2;d*d<=n;d+=d===2?1:2) if(n%d===0) {
    s.push(d);
    while(n%d===0) n/=d;
  }
  if(n>1) s.push(n);
  return s;
}
function ord(a,p) {
  let r=p-1;
  for(const d of factors(r))
    while(r%d===0 && pow(a,r/d,p)===1n) r/=d;
  return r;
}

const R=1001, K=1003n, scale=10n**9n;
let product=1n;
for(let e=1;e<=R;e+=2) product*=25n**BigInt(e)-1n;

const primes=new Set();
let maxResidual=0n;
for(let d=1;d<=R;d+=2) {
  let g=gcd(9n**BigInt(d)-1n,product);
  for(let t=2n;t<=10000n && t*t<=g;t+=t===2n?1n:2n) if(g%t===0n) {
    primes.add(Number(t));
    while(g%t===0n) g/=t;
  }
  if(g>maxResidual) maxResidual=g;
  if(g>2000000000n) throw Error("unfactored residual");
  for(const q of factors(Number(g))) primes.add(q);
}

let excess=0n, checked=0, above=0;
const simultaneous=[];
for(const q of primes) if(q>=7 && q%4===3) {
  const a=ord(9,q), b=ord(25,q);
  if(Math.max(a,b)>R) continue;
  checked++;
  const q2=BigInt(q)**2n;
  if(pow(3,q-1,q2)===1n && pow(5,q-1,q2)===1n)
    simultaneous.push(q);

  const L=Array.from({length:a},(_,i)=>Number(pow(9,i,q)));
  const W=Array.from({length:b},(_,j)=>Number(pow(25,j,q)));
  const bins=new Map();
  let h=0;
  for(const x of L) for(const y of W) {
    const s=(x+y)%q, c=(bins.get(s)??0)+1;
    bins.set(s,c);
    h=Math.max(h,c);
  }
  const d=BigInt(a*b), e=K*BigInt(h)-d;
  if(e>0n) {
    above++;
    excess+=(scale*e+d-1n)/d;
  }
}
const m=Number((K*scale-excess-1n)/scale);
let small=0;
for(let p=7;p<=m;p+=4) {
  const f=factors(p);
  if(f.length===1 && f[0]===p) small++;
}
console.log(primes.size,String(maxResidual),checked,above,String(excess));
console.log(m,small,m-small,JSON.stringify(simultaneous));
