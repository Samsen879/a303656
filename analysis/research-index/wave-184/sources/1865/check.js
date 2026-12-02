const check = x => { if (!x) throw Error("check failed"); };
function power(a, k, m) {
  let v = 1;
  for (let i = 0; i < k; ++i) v = v * a % m;
  return v;
}
function order(a, m) {
  let v = a, k = 1;
  while (v !== 1) { v = v * a % m; ++k; }
  return k;
}
function histogram(m, d) {
  const A = order(power(3,8,m),m), B = order(power(5,216,m),m);
  const w = Array(m).fill(0);
  for (let i = 0; i < A; ++i)
    for (let j = 0; j < B; ++j)
      ++w[(power(3,8*i,m) + power(5,d+216*j,m)) % m];
  return w;
}
for (const [m,u,v] of [[7,1,3],[19,1,9],[133,1,9],[11,13,125]]) {
  const a = histogram(m,8), b = histogram(m,80);
  const hits = a.reduce((s,x,i) => s+x*b[i],0);
  const total = a.reduce((s,x)=>s+x,0)*b.reduce((s,x)=>s+x,0);
  check(v*hits === u*total);
  console.log(m, hits, total);
}

function isqrt(v) {
  let a = 1n << BigInt(Math.ceil(v.toString(2).length/2));
  for (;;) {
    const b = (a+v/a)/2n;
    if (b >= a) return a;
    a = b;
  }
}
const mod = (a,m) => (a%m+m)%m;
const gcd = (a,b) => b ? gcd(b,a%b) : a;
const X=5n**2880n, s=3n**1000n+5n**224n, t=3n**2008n+5n**296n;
const x=3n*X/5n+5n, Y=X/100n+19n;
check(s<t && (t-s)%7n===0n);
for (const [r,y] of [[71n,54n],[179n,0n]]) {
  for (const f of [1n,7n]) {
    const inv = f===1n ? 1n : 31n;
    let a = isqrt((x-t)/(f*f))+1n;
    a += mod(inv-a,216n);
    const b = mod(inv*y,216n) || 216n;
    const n = t+f*f*(a*a+b*b);
    check(gcd(a,b)===1n && x<n && n<=x+Y && n%216n===r);
    check(((n-t)%49n===0n)===(f===7n));
    check(((n-s)%7n===0n)===(f===7n));
    console.log(String(r),String(f),"passed");
  }
}
