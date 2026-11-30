const X=10n**11n,s=32n,t=3n**15n+5n**9n,c=13n,f=11n,W=15120n;
const w=(t-s)/4n,M=c*f*W;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=b=>{if(!b)throw Error("check failed")};
const prime=p=>{
  for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;
  return p>1n;
};
for(const [x,y,d,e,l,r] of [
  [22n,23n,1063n,24739n,48533n,57349n],
  [25n,26n,1093n,23881n,41543n,78007n],
]){
  const D=(x*x+y*y)*d,V=D*e+w,K=V/c;
  ck(gcd(D,c*w)===1n && V%(c*f*l)===0n);
  ck([c,d,l,r].every(prime) && e<l && l<r && gcd(c*w,l*r)===1n);
  ck(K%W===l*r%W && 8n*c*l*r>2n*X-s);
  ck((d*e)**3n>X**2n && (d*e)**10n<=X**7n);
  for(const n of [4n*D*e+t,4n*c*l*r+s])
    ck(X<n && n<=2n*X && n%216n===4n &&
       [s,t].every(a=>(n-a)%16n===4n && gcd(n-a,35n)===1n));
  const step=M/gcd(e,M);
  ck(e*step%M===0n && gcd(e*step,l)===1n);
  ck((V+e*step)%l!==0n && (V+e*step*l)%(M*l)===V%(M*l));
  console.log([D,K,K%W,step,l%4n===1n?1:-1].join(" "));
}
