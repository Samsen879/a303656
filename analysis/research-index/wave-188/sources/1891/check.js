const gcd=(a,b)=>b ? gcd(b,a%b) : (a<0n ? -a : a);
function rat(a,b) { const g=gcd(a,b); return [a/g,b/g]; }
const mul=([a,b],[c,d])=>rat(a*c,b*d);
const sub=([a,b],[c,d])=>rat(a*d-b*c,b*d);
const lt=([a,b],[c,d])=>a*d<c*b;

function productUpper(skip) {
  const N=10000n;
  let v=[1n,1n];
  for (let p=7n;p<=N;p+=4n) {
    if (p===skip) continue;
    let prime=true;
    for (let d=2n;d*d<=p;++d)
      if (p%d===0n) { prime=false; break; }
    if (prime) v=mul(v,[p*(p-1n),(p+1n)*(p-2n)]);
  }
  const x=N-1n, den=2n*x*x;
  return mul(v,[den,den-x-4n]);
}

function atanPart(q,n) {
  let s=[0n,1n];
  for (let j=0n;j<n;++j) {
    const term=[j%2n ? -1n : 1n,(2n*j+1n)*q**(2n*j+1n)];
    s=rat(s[0]*term[1]+term[0]*s[1],s[1]*term[1]);
  }
  return s;
}
const piLower=sub(mul([16n,1n],atanPart(5n,12n)),
                  mul([4n,1n],atanPart(239n,13n)));
if (!lt([314159n,100000n], piLower)) throw Error("pi");

const halfPi=[314159n,200000n], inverseSurvival=[100000000n,99977311n];
const cases=[
  [0n,[1089n,1000n],[442n,1000n],[4815n,10000n]],
  [7n,[10371n,10000n],[514n,1000n],[5334n,10000n]]
];
for (const [skip,r,goal,primitiveGoal] of cases) {
  const u=productUpper(skip);
  const excess=sub(mul(halfPi,[r[1],r[0]]),inverseSurvival);
  const primitive=sub(halfPi,mul(r,inverseSurvival));
  if (!lt(u,r)||!lt(goal,excess)||!lt(primitiveGoal,primitive))
    throw Error("certificate failed");
  console.log(String(u[0]*10n**9n/u[1]),
              String(excess[0]*10n**6n/excess[1]),
              String(primitive[0]*10n**6n/primitive[1]));
}
