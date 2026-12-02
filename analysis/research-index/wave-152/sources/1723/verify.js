function pow(a,n,m) {
  let v=1n;
  for(;n;n>>=1n,a=a*a%m) if(n&1n) v=v*a%m;
  return v;
}
function ord(a,p) {
  let v=1n;
  for(let k=1n;k<p;k++) {
    v=v*a%p;
    if(v===1n) return k;
  }
  throw Error("order");
}
const p=72031n;
for(let d=2n;d*d<=p;d++)
  if(p%d===0n) throw Error("composite");

let n=51n;
while(n%216n!==71n) n+=343n;
while(n%p!==2n) n+=216n*343n;

const seen=new Set();
let passed=0;
for(let u=0n;u<49n;u++) {
  const i=735n*u;
  const h=n-pow(9n,i,343n)-1n;
  if(h%49n!==0n||h%343n===0n) throw Error("own gate");
  const s=(pow(9n,i,p)+1n)%p;
  seen.add(s);
  if(s!==n%p) passed++;
}
console.log(String(n),String(ord(9n,p)),String(ord(25n,p)));
console.log(String(pow(3n,p-1n,p*p)),String(pow(5n,p-1n,p*p)));
console.log(seen.size,passed);
