function pow(a,n,m) {
  let r=1n;
  for(;n;n>>=1n,a=a*a%m) if(n&1n) r=r*a%m;
  return r;
}
function ord(a,p) {
  let v=1n;
  for(let k=1n;k<p;k++) {
    v=v*a%p;
    if(v===1n) return k;
  }
  throw Error("order");
}
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }

const p=55903n;
for(let d=2n;d*d<=p;d++) if(p%d===0n) throw Error("prime");
let n=123n;
while(n%216n!==71n) n+=1331n;
while(n%p!==2n) n+=216n*1331n;

for(const j of [0n,6655n]) {
  const tags=new Set();
  for(let u=0n;u<11n;u++) {
    const i=1815n*u;
    const h=n-pow(9n,i,1331n)-pow(25n,j,1331n);
    if(h%121n!==0n||h%1331n===0n) throw Error("valuation");
    tags.add((pow(9n,i,p)+pow(25n,j,p))%p);
  }
  console.log(String(j%7n),tags.size,Number(tags.has(n%p)));
}

const D=368n*98n*16n;
const N=135n*98n*16n+30n*368n*16n+5n*368n*98n;
if(N>=D) throw Error("budget");
const g=gcd(N,D);
console.log(String(n),String(ord(9n,p)),String(ord(25n,p)));
console.log(String(pow(3n,p-1n,p*p)),String(pow(5n,p-1n,p*p)));
console.log(String(N/g),String(D/g));
