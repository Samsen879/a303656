const X=10n**11n,s=32n,t=3n**15n+5n**9n,w=(t-s)/4n;
const c=13n,C=15120n,m=1013n,D=1076819n;
const mod=(a,n)=>(a%n+n)%n,gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=b=>{if(!b)throw Error("check failed")};
function inv(a,n){
  let x=1n,y=0n,b=n;
  while(b){const q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y];}
  ck(a===1n);
  return mod(x,n);
}
const prime=p=>{
  for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;
  return p>1n;
};
for(const rows of [
  [[24739n,48533n,57349n],[40183n,50377n,50957n]],
  [[40183n,48533n,63073n],[24739n,48539n,49003n]],
]){
  const p=rows[0][1],q=rows[1][1],M=p*q,k=128n;
  ck(new Set(rows.flatMap(([,l,r])=>[l,r])).size===4);
  const z=rows.map(([e,l,r])=>{
    ck(prime(l)&&prime(r)&&e<l&&l<r&&gcd(c*w,l*r)===1n);
    for(const j of [-1n,0n,1n]){
      const d=D+C*j,V=d*e+w;
      ck(gcd(d,c*w)===1n&&V%(11n*c)===0n&&V/c%C===l*r%C);
      ck((d*e)**3n>X**2n*m**3n&&(d*e)**10n<=X**7n*m**10n);
      for(const n of [4n*d*e+t,4n*c*l*r+s])
        ck(X<n&&n<=2n*X&&n%216n===4n&&
           [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n));
    }
    return mod(-inv(C,l)*(D+w*inv(e,l)),l);
  });
  const Z=z[0]+p*mod((z[1]-z[0])*inv(p,q),q);
  const a=mod(k*inv(q,p),p),b=mod(-k*inv(p,q),q);
  ck(mod(a*q-b*p,M)===k);
  const exponent=mod(-a*q*z[0]+b*p*z[1],M);
  ck(exponent===mod(-k*Z,M));
  console.log([...z,Z,M,exponent].join(" "));
}
