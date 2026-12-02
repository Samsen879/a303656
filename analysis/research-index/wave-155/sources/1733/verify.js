function pow(a,n,m) {
  let r=1n;
  for(;n;n>>=1n,a=a*a%m) if(n&1n) r=r*a%m;
  return r;
}
function fac(n) {
  const z=[];
  for(let d=2n;d*d<=n;d++) if(n%d===0n) {
    z.push(d);
    while(n%d===0n) n/=d;
  }
  if(n>1n) z.push(n);
  return z;
}
function ord(a,p) {
  let r=p-1n;
  for(const d of fac(r))
    while(r%d===0n&&pow(a,r/d,p)===1n) r/=d;
  return r;
}
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }
const lcm=(a,b)=>a/gcd(a,b)*b;
function prime(p) {
  const f=fac(p);
  return f.length===1&&f[0]===p;
}
function crt(pairs) {
  let x=0n,M=1n;
  for(const [a,m] of pairs) {
    let [r,s,u,v]=[M,m,1n,0n];
    while(s) {
      const k=r/s;
      [r,s]=[s,r-k*s]; [u,v]=[v,u-k*v];
    }
    if(r!==1n) throw Error("CRT");
    x+=M*((((a-x)*u)%m+m)%m);
    M*=m;
  }
  return x;
}

const p=130439n;
if(!prime(p)) throw Error("prime");
const n=crt([[71n,216n],[123n,1331n],[2n,p]]);
for(const i0 of [0n,6655n]) {
  const L=new Set(),R=new Set();
  for(let k=0n;k<11n;k++) {
    const i=i0+29645n*k,j=29645n*k;
    if(pow(9n,i,1331n)!==1n||pow(25n,j,1331n)!==1n)
      throw Error("own gate");
    L.add(pow(9n,i,p)); R.add(pow(25n,j,p));
  }
  let hits=0;
  for(const x of L) for(const y of R) hits+=Number((x+y)%p===2n);
  console.log(String(i0%49n),L.size,R.size,hits);
}
console.log([n,ord(9n,p),ord(25n,p),pow(3n,p-1n,p*p),
             pow(5n,p-1n,p*p)].map(String).join(" "));

const pp=[18523n,30871n,85751n,154351n,1500283n,4167451n,12502351n];
let L=3n;
for(const q of pp) {
  if(!prime(q)||q%4n!==3n||fac(q-1n).some(d=>d>7n))
    throw Error("reader");
  if(pow(3n,q-1n,q*q)===1n&&pow(5n,q-1n,q*q)===1n)
    throw Error("unexpected simultaneous candidate");
  const r=ord(9n,q);
  if(r%343n!==0n||r%2401n===0n) throw Error("rank");
  let c=r;
  while(c%7n===0n) c/=7n;
  L=lcm(L,c);
}
const stride=49n*L*pp.reduce((a,b)=>a*b,1n);
const targets=pp.map((q,k)=>[
  (pow(9n,stride*BigInt(k),q*q)+1n+q)%(q*q),q*q
]);
const z=crt([[71n,216n],[51n,343n],...targets]);
const cuts=[];
for(let k=0n;k<7n;k++) {
  const i=stride*k;
  if((z-pow(9n,i,343n)-1n)%343n!==49n) throw Error("own 7");
  cuts.push(pp.flatMap((q,j)=>{
    const h=z-pow(9n,i,q*q)-1n;
    return h%q===0n&&h%(q*q)!==0n?[j]:[];
  }));
}
console.log(String(L),JSON.stringify(cuts));

const d=[9016n,4802n,8n*7n**7n,6n*7n**18n,
         6n*7n**57n,4n*63n**2n,6n*7n**29n];
const a=[8885n,65n,273n,1n,1n,13n,1n];
const D=d.reduce((s,v)=>s*v,1n);
const N=a.reduce((s,v,i)=>s+v*(D/d[i]),0n);
if(10000n*N>=9999n*D) throw Error("budget");
console.log(String(1000000n*N/D));
