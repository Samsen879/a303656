const X=10n**11n,s=32n,t=3n**15n+5n**9n,w=(t-s)/4n;
const rho=1076819n,C=15120n,c=13n,Z=5241564n,D=rho+C*Z;
const e=24739n,f=40183n,q=48857n,d=35n,r=q+d;
const mod=(a,b)=>(a%b+b)%b,gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=b=>{if(!b)throw Error("check failed")};
function inv(a,n){
  a=mod(a,n);
  let x=1n,y=0n,b=n;
  while(b){const h=a/b;[a,b]=[b,a%b];[x,y]=[y,x-h*y];}
  ck(a===1n); return mod(x,n);
}
const prime=p=>{
  for(let j=2n;j*j<=p;j++)if(p%j===0n)return false;
  return p>1n;
};
ck(e===143n*173n&&f===143n*281n&&[173n,281n].every(prime));
ck(173n**80n>X&&281n**80n>X&&d**20n>X&&d**25n<=X**4n);
for(const [u,p,v] of [[e,48533n,57349n],[e,48539n,49003n],[f,q,55837n]]){
  const A=rho*u+w;
  ck([p,v].every(prime)&&u<p&&p<v&&gcd(c*w,p*v)===1n);
  ck(A%(11n*c)===0n&&A/c%C===p*v%C);
  ck((1063n*u)**3n>X**2n&&(1063n*u)**10n<=X**7n);
  for(const n of [4n*rho*u+t,4n*c*p*v+s])
    ck(X<n&&n<=2n*X&&n%216n===4n&&
       [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n));
}
const mu=(rho*e+w)/c,m1=C*e/c,g=gcd(mu,m1),m=m1/g;
const alpha=mod(r*inv(q,d),d),beta=mod(r*inv(d,q),q);
ck(m%d===0n&&alpha===1n&&beta===1n&&(D*f+w)%q===0n);
const addresses=[];
for(const p of [48533n,48539n]){
  const h=inv(c*g*p,q),lambda=mod(beta*w*e*h,q);
  const km=mod(mu/g*inv(p,d),d);
  const kq=mod(w*h*(1n-e*inv(f,q)),q);
  ck(mod(-beta*kq+beta*w*h-lambda*inv(f,q),q)===0n);
  addresses.push(lambda);
  console.log([p,p%4n===1n?1:-1,m/d,r,km,kq,lambda,(D*e+w)%p].join(" "));
}
ck(new Set(addresses).size===2);
