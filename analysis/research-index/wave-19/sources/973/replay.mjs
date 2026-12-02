const X=10n**11n,s=32n,t=3n**15n+5n**9n,w=(t-s)/4n;
const rho=1076819n,C=15120n,c=13n,e=24739n,f=40183n,p=48533n;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(a,b)=>(a%b+b)%b;
const floor=(a,b)=>a/b-(a%b<0n?1n:0n);
const ck=x=>{if(!x)throw Error("check failed")};
function inv(a,n){
  a=mod(a,n);
  let x=1n,y=0n,b=n;
  while(b){const q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y];}
  ck(a===1n); return mod(x,n);
}
function mob(n){
  let s=1n;
  for(let p=2n;p*p<=n;p++)if(n%p===0n){
    n/=p;
    if(n%p===0n)return 0n;
    s=-s;
  }
  return n===1n?s:-s;
}
const prime=n=>{
  for(let d=2n;d*d<=n;d++)if(n%d===0n)return false;
  return n>1n;
};
ck(e===143n*173n&&f===143n*281n&&[173n,281n].every(prime));
ck(173n**80n>X&&281n**80n>X);
const mu=(rho*e+w)/c,m0=C*e/c,g=gcd(mu,m0),m=m0/g;
const a=mu/g,km=mod(a*inv(p,m),m);
for(const [q,comp] of [[48857n,55837n],[41131n,60719n]]){
  ck(new Set([p,57349n,q,comp]).size===4);
  for(const [u,l,r] of [[e,p,57349n],[f,q,comp]]){
    const A=rho*u+w;
    ck(prime(l)&&prime(r)&&u<l&&l<r&&gcd(c*w,l*r)===1n);
    ck(A%(11n*c)===0n&&A/c%C===l*r%C);
    ck((1063n*u)**3n>X**2n&&(1063n*u)**10n<=X**7n);
    for(const n of [4n*rho*u+t,4n*c*l*r+s])
      ck(X<n&&n<=2n*X&&n%216n===4n&&
         [s,t].every(v=>(n-v)%16n===4n&&gcd(n-v,35n)===1n));
  }
  const M=p*q,kq=mod(w*inv(c*g*p,q)*(1n-e*inv(f,q)),q);
  const lo=(512n*a+m*M)/(512n*p),hi=(256n*a+m*M)/(256n*p);
  const count=(x,h)=>floor(hi-x,h)-floor(lo-x,h);
  const root=h=>mod(km,h)+h*mod((kq-km)*inv(h,q),q);
  const Nh=h=>count(km,h), Nhq=h=>count(root(h),h*q);
  let total=0n, fullOnly=0n;
  for(let b=1n;b<170n;b++)if(m%b===0n){
    const h=m/b, value=h*(q*Nhq(h)-Nh(h));
    for(let t=1n;t<=b;t++)if(b%t===0n){
      total+=mob(t)*value;
      if(t===b)fullOnly+=mob(t)*value;
    }
  }
  ck(total===m*(q*Nhq(m)-Nh(m)));
  const h=q===48857n?m:m/35n;
  const k=root(h)+(floor(lo-root(h),h*q)+1n)*h*q;
  ck(k>lo&&k<=hi&&mod(k-kq,q)===0n);
  ck(gcd(k-km,m)===h&&Nhq(m)===(q===48857n?1n:0n));
  console.log([q,k,mod(k-km,m),Nhq(m),Nh(m),fullOnly,total,m*q].join(" "));
}
