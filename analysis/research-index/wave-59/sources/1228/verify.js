function ck(ok) { if (!ok) throw Error("arithmetic"); }
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }
const lcm=(a,b)=>a/gcd(a,b)*b;
function prime(p) {
  for(let d=2n;d*d<=p;d++) if(p%d===0n) return false;
  return p>1n;
}
function order(p) {
  let z=1n;
  for(let k=1n;k<p;k++) {
    z=z*9n%p;
    if(z===1n) return k;
  }
  throw Error("order");
}
function band(P) {
  const out=[];
  for(let p=P+1n;p<=2n*P;p++)
    if(p%4n===3n && prime(p)) out.push([p,order(p)]);
  return out;
}
const A=band(1000n),B=band(2000n);
const D=[...A,...B].reduce((a,[p,r])=>lcm(a,p*r),1n);
function weights(S) {
  const W=new Map();
  for(const [p,r] of S) for(let d=1n;d<=r;d++)
    if(r%d===0n) W.set(d,(W.get(d)||0n)+D/(p*r));
  return W;
}
function phi(n) {
  let k=0n;
  for(let j=1n;j<=n;j++) k+=BigInt(gcd(n,j)===1n);
  return k;
}
function energy(S,T) {
  const W=weights(S),V=weights(T);
  let a=0n,b=0n;
  for(const [d,x] of W) if(V.has(d)) a+=phi(d)*x*V.get(d);
  for(const [p,r] of S) for(const [q,t] of T)
    b+=gcd(r,t)*(D/(p*r))*(D/(q*t));
  ck(a===b);
  return a;
}
const X=energy(A,A),Y=energy(A,B),Z=energy(B,B);
ck(Y*Y<=X*Z && 1000n*X<=72n*D*D && 2000n*Z<=72n*D*D);
console.log(A.length,B.length);
console.log([X,Y,Z].map(x=>String(x*10n**12n/(D*D))).join(" "));
