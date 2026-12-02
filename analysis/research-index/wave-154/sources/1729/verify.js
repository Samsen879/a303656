function pow(a,n,m) {
  let r=1n;
  for(;n;n>>=1n,a=a*a%m) if(n&1n) r=r*a%m;
  return r;
}
function ord(a,p) {
  let x=1n;
  for(let k=1n;k<p;k++) {
    x=x*a%p;
    if(x===1n) return k;
  }
  throw Error("ord");
}
const p=14407n, H=49n;
for(let d=2n;d*d<=p;d++) if(p%d===0n) throw Error("prime");
const left=new Set(), right=new Set();
for(let u=0n;u<H;u++) {
  left.add(pow(9n,147n*u,p));
  right.add(pow(25n,147n*u,p));
  if(pow(9n,147n*u,343n)!==1n||pow(25n,147n*u,343n)!==1n)
    throw Error("old gate");
}
const R=new Map();
for(const x of left) for(const y of right) {
  const s=(x+y)%p;
  R.set(s,(R.get(s)??0)+1);
}
const [root,top]=[...R].reduce((a,b)=>a[1]>=b[1]?a:b);
let n=51n;
while(n%216n!==71n) n+=343n;
while(n%p!==root) n+=216n*343n;

const v=[8885n,65n,273n,1n,1n];
const d=[9016n,4802n,8n*7n**7n,6n*7n**18n,6n*7n**57n];
const Q=d.reduce((a,b)=>a*b,1n);
const N=v.reduce((a,b,i)=>a+b*(Q/d[i]),0n);
if(10000n*N>=9991n*Q || p**3n<=27n*H**4n)
  throw Error("budget or regime");
console.log([n,root,BigInt(top),ord(9n,p),ord(25n,p),
             pow(3n,p-1n,p*p),pow(5n,p-1n,p*p)].map(String).join(" "));
console.log(left.size,right.size,R.size,Number(H**2n)-top,
            String(1000000n*N/Q));
