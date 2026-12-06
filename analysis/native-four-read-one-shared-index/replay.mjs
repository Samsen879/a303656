const X=10n**12n,s=32n,T=3n**11n+5n**9n,w=(T-s)/4n;
const c=17n,W=15120n,L=11n*W,D=3239039n,d0=1831n,Z=1368756023n,K=8n;
const rows=[
 [88951n,88951n,[[100193n,170249n],[125821n,172717n]]],
 [109147n,109147n,[[118681n,198109n]]],
 [129343n,613n,[[132331n,158611n]]],
];
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=x=>{if(!x)throw Error("check failed")};
const prime=n=>{
  for(let p=2n;p*p<=n;p++)if(n%p===0n)return false;
  return n>1n;
};
ck(prime(c)&&prime(d0)&&D===(20n**2n+37n**2n)*d0);
ck(w%c!==0n&&gcd(D,c*w)===1n);
ck(new Set(rows.flatMap(([, ,r])=>r.flat())).size===8);
const fs=rows.map(([e,h,ps])=>{
  const A=(D*e+w)/c,B=L*e,g=gcd(A,B);
  ck(prime(h)&&e%h===0n&&h**80n>X&&(D*e+w)%(11n*c)===0n);
  ck((d0*e)**3n>X**2n&&(d0*e)**10n<=X**7n);
  for(const [p,r] of ps){
    ck(prime(p)&&prime(r)&&e<p&&p<r&&p**12n>X**5n&&gcd(c*w,p*r)===1n);
    ck(A%W===p*r%W&&8n*c*p*r>2n*X-s);
    for(const n of [4n*D*e+T,4n*c*p*r+s])
      ck(X<n&&n<=2n*X&&n%216n===4n&&
         [s,T].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n));
  }
  const prod=ps.reduce((a,[p])=>a*p,1n),F=(A+B*Z)/g;
  ck(F%prod===0n);
  return [A/g,B/g,F/prod,prod,F];
});
for(const [p] of rows[0][2])for(const row of rows.slice(1)){
  const q=row[2][0][0];
  ck(2n*K*(Z-100n)>p*q&&K*(Z+100n)<=p*q);
}
const [,,u,P]=fs[0],[a2,b2,v,q,F2]=fs[1],[a3,b3,z,qq,F3]=fs[2];
const delta=b3*a2-b2*a3;
ck(b3*q*v-b2*qq*z===delta&&gcd(v,z)===1n);
ck(P*q*qq%4n===3n&&F2%qq!==0n&&F3%q!==0n);
console.log([u,v,z,delta,gcd(v,z),F2%qq,F3%q].join(" "));
