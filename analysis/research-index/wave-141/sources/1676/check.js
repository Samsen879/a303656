function pow(a,n,m) {
  let r=1;
  for (;n;n>>=1,a=a*a%m) if (n&1) r=r*a%m;
  return r;
}
function ord(a,p) {
  for(let n=1;;n++) if(pow(a,n,p)===1) return n;
}
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }
function lcm(a,b) { return a/gcd(a,b)*b; }
function prime(n) {
  for(let d=2;d*d<=n;d++) if(n%d===0) return false;
  return n>=2;
}
function frac(a,b) {
  const g=gcd(a,b);
  return `${a/g}/${b/g}`;
}
for(let q=7;q<151;q+=4)
  if(prime(q) && [9,25].some(A=>ord(A,q)%25===0))
    throw Error("earlier reader of 25");

for(const p of [31,151]) {
  const I=lcm(15,ord(9,p)), J=lcm(15,ord(25,p));
  for(const [x7,x11] of [[3,2],[1,5]]) {
    const M=Array(p).fill(0n);
    for(let i=0;i<I;i++) for(let j=0;j<J;j++) {
      let w=1n;
      for(const [q,x] of [[7,x7],[11,x11]])
        w*=BigInt((pow(9,i,q)+pow(25,j,q)-x)%q===0 ? 1 : q+1);
      M[(pow(9,i,p)+pow(25,j,p))%p]+=w;
    }
    const N=M.reduce((a,b)=>a+b);
    const hi=M.reduce((a,b)=>a>b?a:b);
    const sq=M.reduce((a,b)=>a+b*b,0n);
    if(p===151 && 5n*hi>N) throw Error("fresh-digit bound");
    console.log(p,x7,x11,String(N),frac(hi,N),frac(sq,N*N));
  }
}
