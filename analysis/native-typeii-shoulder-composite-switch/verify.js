const X=10n**11n,s=32n,t=3n**15n+5n**9n,w=(t-s)/4n;
const rho=1076819n,C=15120n,c=13n,Z=5241564n,D=rho+C*Z;
const e=24739n,f=40183n,p=48533n,q=48857n;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(a,b)=>(a%b+b)%b;
const ck=x=>{if(!x)throw Error("check failed")};
const prime=n=>{
  for(let d=2n;d*d<=n;d++)if(n%d===0n)return false;
  return n>1n;
};
ck(e===143n*173n&&f===143n*281n&&[173n,281n].every(prime));
ck(173n**80n>X&&281n**80n>X);
for(const [u,l,r] of [[e,p,57349n],[f,q,55837n]]){
  const A=rho*u+w;
  ck([l,r].every(prime)&&u<l&&l<r&&gcd(c*w,l*r)===1n);
  ck(A%(11n*c)===0n&&A/c%C===l*r%C&&(D*u+w)%(c*l)===0n);
  ck((1063n*u)**3n>X**2n&&(1063n*u)**10n<=X**7n);
  for(const n of [4n*rho*u+t,4n*c*l*r+s])
    ck(X<n&&n<=2n*X&&n%216n===4n&&
       [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n));
}
const mu=(rho*e+w)/c,m=C*e/c,g=gcd(mu,m),k=(D*e+w)/(c*p);
for(const a of [k,k+g*q]){
  const d=p*a-mu;
  ck(512n*d>p*q*m&&256n*d<=p*q*m);
  const l=mod(d,m),r=mod(c*p*a*f+w*(e-f),q);
  ck(r===0n&&l===(a===k?0n:14280431n));
  console.log([a,m,g,m*q/g,l,r].join(" "));
}
