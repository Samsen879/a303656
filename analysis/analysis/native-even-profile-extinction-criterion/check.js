function pow(a,n,m) {
  let r=1;
  for (;n;n>>=1,a=a*a%m) if (n&1) r=r*a%m;
  return r;
}
function order(a,m) {
  for(let j=1;;j++) if(pow(a,j,m)===1) return j;
}
function fraction(a,b) {
  let x=a,y=b;
  while(y) [x,y]=[y,x%y];
  return `${a/x}/${b/x}`;
}
const I=order(9,361), J=order(25,361);
console.log(I,J);
for(const y of [0,1,3,6]) {
  const C=Array(361).fill(0n);
  for(let i=0;i<I;i++) for(let j=0;j<J;j++) {
    const w=(pow(9,i,7)+pow(25,j,7)-y)%7===0 ? 1n : 8n;
    C[(pow(9,i,361)+pow(25,j,361))%361]+=w;
  }
  const M=Array(19).fill(0n);
  C.forEach((w,a)=>M[a%19]+=w);
  const N=M.reduce((a,b)=>a+b);
  if(C.some((w,a)=>19n*w!==M[a%19])) throw Error("nonuniform lift");
  const S=M.reduce((a,b)=>a+b*b,0n);
  console.log(y,String(N),
    fraction(342n**2n*(18n*S-N*N),341n**2n*18n**2n*N*N));
}
for(const p of [7,11,19,23])
  console.log(p,pow(9,p-1,p*p),pow(25,p-1,p*p));
