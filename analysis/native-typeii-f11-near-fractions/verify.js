const X=10n**11n, s=32n, t=3n**15n+5n**9n, c=13n;
const w=(t-s)/4n, m=22n**2n+23n**2n, D=m*1063n, W=15120n;
const p=48533n, q=50377n;
const rows=[[24739n,p,57349n],[40183n,q,50957n]];
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=b=>{if(!b)throw Error("check failed")};
const prime=n=>{
  for(let k=2n;k*k<=n;k++)if(n%k===0n)return false;
  return n>1n;
};
ck(new Set(rows.flatMap(([,l,r])=>[l,r])).size===4);
ck(rows.every(([,l,r])=>prime(l)&&prime(r)));
let numerator=0n;
for(const z of [-1n,0n,1n]){
  const d=D+W*z;
  ck(gcd(d,c*w)===1n);
  const a=rows.map(([e,l,r])=>{
    const V=d*e+w;
    ck(V%(11n*c)===0n && V/c%W===l*r%W);
    ck((d*e)**3n>X**2n*m**3n && (d*e)**10n<=X**7n*m**10n);
    for(const n of [4n*d*e+t,4n*c*l*r+s])
      ck(X<n&&n<=2n*X&&n%216n===4n&&
         [s,t].every(v=>(n-v)%16n===4n&&gcd(n-v,35n)===1n));
    ck((V%l===0n)===(z===0n));
    return (V%l===0n?l:0n)-1n;
  });
  numerator+=a[0]*a[1];
}
const a=12607n,b=13086n;
ck(0n<a&&a<p&&0n<b&&b<q&&a*q-b*p===1n);
console.log(`${numerator}/${p*q}`, `${a}/${p}`, `${b}/${q}`);
