const X=5n**2880n, s=3n**1000n+5n**224n;
const x=3n*X/5n+5n, Y=X/100n+19n;
const mod=(a,m)=>(a%m+m)%m;
const gcd=(a,b)=>b?gcd(b,a%b):a;

function pow(a,n,m) {
  let r=1n;
  for (;n;n>>=1n,a=a*a%m) if (n&1n) r=r*a%m;
  return r;
}
function inverse(a,m) {
  for (let b=1n;b<m;b++) if (a*b%m===1n) return b;
  throw Error("inverse");
}
function isqrt(a) {
  let r=1n<<BigInt(Math.ceil(a.toString(2).length/2));
  for (;;) {
    const z=(r+a/r)/2n;
    if (z>=r) return r;
    r=z;
  }
}
for (let k=1n;k<=3n;k++) {
  const W=7n**(2n*k), Q=49n*W, S=s%Q, order=3n*Q/7n;
  const indices=[];
  for (const d of [224n,296n]) {
    const target=mod(S-pow(5n,d,Q),Q), step=pow(3n,8n,Q);
    let v=1n, found=[];
    for (let i=0n;i<order;i++,v=v*step%Q)
      if (v===target) found.push(i);
    if (found.length!==1) throw Error("lift");
    indices.push(String(found[0]));
  }
  for (const [r,y] of [[71n,54n],[179n,0n]]) {
    const inv=inverse(7n**k,216n);
    const a0=inv+216n*mod((1n-inv)*inverse(216n,49n),49n);
    let a=isqrt((x-s)/W)+1n;
    a+=mod(a0-a,216n*49n);
    const b=y ? 49n*y*inverse(7n**(k+2n),4n) : 216n*49n;
    const even=s+W*(a*a+b*b), odd=even+6n*W*216n*inverse(216n,49n);
    if (gcd(a,b)!==1n || !(x<even&&even<odd&&odd<=x+Y) ||
        even%216n!==r || odd%216n!==r ||
        mod(even-S,Q)!==W || mod(odd-S,Q)!==7n*W)
      throw Error("true Boolean witness");
  }
  console.log(String(k),String(S),...indices);
}
