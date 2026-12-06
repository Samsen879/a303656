const X=10n**11n,s=32n,t=3n**15n+5n**9n,w=(t-s)/4n;
const D=1076819n,C=15120n,c=13n,m=1013n,p=48533n;
const e1=24739n,e2=40183n;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=x=>{if(!x)throw Error("check failed")};
const prime=n=>{
  for(let d=2n;d*d<=n;d++)if(n%d===0n)return false;
  return n>1n;
};
ck(e1===143n*173n&&e2===143n*281n&&[173n,281n].every(prime));
ck(173n**80n>X&&281n**80n>X);
for(const [e,l,r] of [
  [e1,p,57349n],[e2,48857n,55837n],[e2,48239n,56731n],
]){
  const A=D*e+w;
  ck([l,r].every(prime)&&e<l&&l<r&&gcd(c*w,l*r)===1n);
  ck(A%(11n*c)===0n&&A/c%C===l*r%C);
  ck((D*e)**3n>X**2n*m**3n&&(D*e)**10n<=X**7n*m**10n);
  for(const n of [4n*D*e+t,4n*c*l*r+s])
    ck(X<n&&n<=2n*X&&n%216n===4n&&
       [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n));
}
ck((D*e1+w)%p===0n);
for(const [q,r,expected] of [[48857n,55837n,1],[48239n,56731n,0]]){
  ck(new Set([p,57349n,q,r]).size===4);
  const rem=[107n,108n,109n].map(b=>{
    const d=D+C*p*b;
    ck((d*e1+w)%p===0n);
    return (d*e2+w)%q;
  });
  ck(rem.filter(a=>a===0n).length===expected);
  console.log(q.toString(),q%4n===1n?1:-1,rem.join(" "));
}
