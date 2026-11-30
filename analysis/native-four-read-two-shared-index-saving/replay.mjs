const X=10n**11n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const c=13n,L=15120n,D=905033n,Z=28667898n,d0=1061n,K=64n;
const rows=[
  [29317n,1543n,[[40189n,51893n],[55201n,55457n]]],
  [44761n,2633n,[[50461n,55721n],[54409n,57149n]]],
];
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=x=>{if(!x)throw Error("check failed")};
const prime=n=>{
  for(let p=2n;p*p<=n;p++)if(n%p===0n)return false;
  return n>1n;
};
ck(D===(18n**2n+23n**2n)*d0&&prime(d0)&&gcd(D,c*w)===1n);
ck(w%c!==0n&&new Set(rows.flatMap(([, ,a])=>a.flat())).size===8);
const fs=rows.map(([e,h,ps])=>{
  const A=(D*e+w)/c,B=L*e,g=gcd(A,B);
  ck(prime(h)&&e%h===0n&&h**80n>X&&(D*e+w)%(11n*c)===0n);
  ck((d0*e)**3n>X**2n&&(d0*e)**10n<=X**7n);
  for(const [p,r] of ps){
    ck(prime(p)&&prime(r)&&e<p&&p<r&&gcd(c*w,p*r)===1n);
    ck(A%L===p*r%L);
    for(const n of [4n*D*e+t,4n*c*p*r+s])
      ck(X<n&&n<=2n*X&&n%216n===4n&&
         [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n));
  }
  const [p,pp]=ps.map(a=>a[0]), F=(A+B*Z)/g;
  ck(F%(p*pp)===0n);
  return [A/g,B/g,F/(p*pp),p*pp];
});
for(const [p] of rows[0][2])for(const [q] of rows[1][2])
  ck(2n*K*(Z-100n)>p*q&&K*(Z+100n)<=p*q);
const [a,b,u,P]=fs[0],[aa,bb,v,Q]=fs[1],delta=bb*a-b*aa;
ck(gcd(u,b)===1n&&gcd(v,bb)===1n);
ck(bb*P*u-b*Q*v===delta&&delta%gcd(u,v)===0n);
console.log([u,v,gcd(u,v),delta].join(" "));
