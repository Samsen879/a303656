const X=10n**11n,s=32n,t=3n**15n+5n**9n,w=(t-s)/4n;
const c=13n,D=1076819n,C=15120n,Z=5241564n,m=1013n;
const Dp=D+C*Z,gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=b=>{if(!b)throw Error("check failed")};
const prime=p=>{
  for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;
  return p>1n;
};
const rows=[[24739n,48533n,57349n,173n],[40183n,48857n,55837n,281n]];
ck(new Set(rows.flatMap(([,p,r])=>[p,r])).size===4);
for(const [e,p,r,u] of rows){
  const A=D*e+w,V=Dp*e+w;
  ck(e===13n*11n*u&&[p,r,u,11n].every(prime)&&e<p&&p<r);
  ck(gcd(c*w,p*r)===1n&&A%(11n*c)===0n&&A/c%C===p*r%C);
  ck(V%(c*p)===0n&&p%4n===1n);
  ck((D*e)**3n>X**2n*m**3n&&(D*e)**10n<=X**7n*m**10n);
  for(const n of [4n*D*e+t,4n*c*p*r+s])
    ck(X<n&&n<=2n*X&&n%216n===4n&&
       [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n));
  console.log([e,u,V/(c*p)].join(" "));
}
const M=rows[0][1]*rows[1][1];
ck(256n*Z<=M&&512n*Z>M&&gcd(rows[0][0],rows[1][0])===143n);
ck(11n**80n>X&&gcd(11n,c)===1n);
console.log(Dp.toString(),"11","log(11)^2","log(173)*log(281)");
