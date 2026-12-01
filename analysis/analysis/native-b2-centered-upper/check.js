const assert = x => { if (!x) throw Error("check failed"); };
const p = 7n, depth = 5n, P = p**depth;
const X = 5n**2880n, s = 3n**1000n + 5n**224n;
const x = 3n*X/5n+5n, Y = 216n*8192n+17n;
const mod = (a,m) => (a%m+m)%m;

function valuation(a,k) {
  if (a === 0n) return k;
  let j = 0n;
  while (j<k && a%p===0n) { a/=p; ++j; }
  return j;
}

for (const [c,j] of [[1904n,0n],[1912n,1n],[1936n,2n]]) {
  const t = 3n**c+5n**296n, h = t-s;
  assert(valuation(h,depth)===j);
  let ee=0n, ze=0n, zz=0n;
  const even = k => k<depth && k%2n===0n;
  for (let a=0n; a<P; ++a) {
    const u=valuation(a,depth), v=valuation(mod(a-h,P),depth);
    ee+=BigInt(even(u)&&even(v));
    ze+=BigInt(u===0n&&even(v));
    zz+=BigInt(u===0n&&v===0n);
  }
  const den=(p+1n)*p**(j+1n), num=p*(p**(j+1n)-1n);
  assert(P*num-ee*den>=0n && P*num-ee*den<=2n*den);
  assert(zz*p===P*(p-2n+BigInt(j>0n)));
  const gap=(zz-ze)*p*(p+1n)+P*BigInt(j===0n);
  assert(gap>=0n && gap<=p*(p+1n));

  const counts=[];
  for (const r of [71n,179n]) {
    const a=(x-r)/216n, b=(x+Y-r)/216n;
    const ok=k=>valuation(r+216n*k-s,3n)===2n &&
                valuation(r+216n*k-t,3n)===2n;
    let direct=0n, floors=0n;
    for (let k=a+1n;k<=b;++k) direct+=BigInt(ok(k));
    const m=p**3n;
    for (let k=0n;k<m;++k)
      if (ok(k)) floors+=(b-k)/m-(a-k)/m;
    assert(direct===floors);
    counts.push(direct);
  }
  console.log([j,ee,ze,zz,...counts].map(String).join(" "));
}
