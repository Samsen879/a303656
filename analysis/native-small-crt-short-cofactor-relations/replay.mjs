const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const D=3169363n,c=17n,W=15120n,L=11n*W,Z=25569788n,K=512n,d0=1523n;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(a,b)=>(a%b+b)%b;
const ck=x=>{if(!x)throw Error("check failed")};
const prime=n=>{
  for(let p=2n;p*p<=n;p++)if(n%p===0n)return false;
  return n>1n;
};
const chi=x=>mod(x,4n)===1n?1n:-1n;

for(const [p,r] of [[116593n,141121n],[135623n,154871n]]){
  const rows=[
    [88391n,157n,114089n,143501n],[108587n,108587n,p,r],
    [128783n,1447n,140557n,151681n],[148979n,7841n,156521n,183761n]
  ];
  ck(D===(20n**2n+41n**2n)*d0&&gcd(D,c*w)===1n&&w%c!==0n);
  ck(new Set(rows.flatMap(([, ,p,r])=>[p,r])).size===8);
  const a=rows.map(([e,h,p,r])=>{
    const A=(D*e+w)/c,B=L*e,g=gcd(A,B),F=(A+B*Z)/g;
    ck(prime(h)&&e%h===0n&&h**80n>X);
    ck(prime(p)&&prime(r)&&e<p&&p<r&&gcd(c*w,p*r)===1n);
    ck((D*e+w)%(11n*c)===0n&&A%W===p*r%W);
    ck((A+B*Z)%4n===1n&&F%p===0n);
    ck((d0*e)**3n>X**2n&&(d0*e)**10n<=X**7n);
    for(const n of [4n*D*e+t,4n*c*p*r+s])
      ck(X<n&&n<=2n*X&&n%216n===4n&&
        [s,t].every(z=>(n-z)%16n===4n&&gcd(n-z,35n)===1n));
    return [g,F,F/p];
  });
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)
    ck(gcd(a[i][1],a[j][1])===1n);
  for(const [,,p] of rows.slice(0,2))for(const [,,q] of rows.slice(2))
    ck(2n*K*(Z-100n)>p*q&&K*(Z+100n)<=p*q);
  const d=a[0][2]*a[3][2]-a[1][2]*a[2][2];
  const sign=rows.reduce((x,[,,p])=>x*chi(p),1n);
  ck(d%2n===0n&&sign===a.reduce((x,[g])=>x*chi(g),1n)
                         *(d%4n===0n?1n:-1n));
  console.log([p,r,a[1][2],mod(d,4n),sign].join(" "));
}
