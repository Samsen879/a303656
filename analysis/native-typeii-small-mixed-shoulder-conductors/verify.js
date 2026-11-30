const X=10n**11n,s=32n,t=3n**15n+5n**9n,w=(t-s)/4n;
const rho=1076819n,C=15120n,c=13n,Z=5241564n,D=rho+C*Z;
const e=24739n,f=40183n,p=48533n,d=173n;
const mod=(a,b)=>(a%b+b)%b,gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=x=>{if(!x)throw Error("check failed")};
function inv(a,n){
  a=mod(a,n);
  let x=1n,y=0n,b=n;
  while(b){const q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y];}
  ck(a===1n); return mod(x,n);
}
const prime=n=>{
  for(let j=2n;j*j<=n;j++)if(n%j===0n)return false;
  return n>1n;
};
ck(e===143n*173n&&f===143n*281n&&[173n,281n].every(prime));
ck(173n**80n>X&&281n**80n>X);
for(const [u,l,r] of [[e,p,57349n],[f,48857n,55837n],[f,48239n,56731n]]){
  const A=rho*u+w;
  ck([l,r].every(prime)&&u<l&&l<r&&gcd(c*w,l*r)===1n);
  ck(A%(11n*c)===0n&&A/c%C===l*r%C);
  ck((1063n*u)**3n>X**2n&&(1063n*u)**10n<=X**7n);
  for(const n of [4n*rho*u+t,4n*c*l*r+s])
    ck(X<n&&n<=2n*X&&n%216n===4n&&
       [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n));
}
const mu=(rho*e+w)/c,m1=C*e/c,g=gcd(mu,m1),m=m1/g;
const k=(D*e+w)/(c*p*g),km=mod(mu/g*inv(p,d),d);
ck((D*e+w)%(c*p*g)===0n&&m%d===0n&&mod(k-km,d)===0n);
console.log([g,m,k,d,km].join(" "));
for(const q of [48857n,48239n]){
  const a=mod(-w*inv(c*g*p,q),q);
  const b=mod(w*e*inv(c*g*p,q),q);
  const kq=mod(w*inv(c*g*p,q)*(1n-e*inv(f,q)),q);
  ck(mod(a+b*inv(f,q)+kq,q)===0n);
  const rem=mod(k-kq,q);
  ck(rem===(q===48857n?0n:7896n));
  console.log([q,q%4n===1n?1:-1,kq,rem,a,b].join(" "));
}
