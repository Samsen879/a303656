const X=10n**11n,s=32n,t=3n**15n+5n**9n,w=(t-s)/4n;
const c=13n,C=15120n,D=1076819n,m=1013n;
const mod=(a,n)=>(a%n+n)%n,gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=x=>{if(!x)throw Error("check failed")};
function inv(a,n){
  let x=1n,y=0n,b=n;
  while(b){const q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y];}
  ck(a===1n); return mod(x,n);
}
const prime=p=>{
  for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;
  return p>1n;
};
for(const rows of [
  [[24739n,48533n,57349n],[40183n,50377n,50957n]],
  [[24739n,48533n,57349n],[40183n,48751n,57899n]],
]){
  ck(new Set(rows.flatMap(([,p,r])=>[p,r])).size===4);
  const [p,q]=rows.map(a=>a[1]),M=p*q;
  const z=rows.map(([e,l,r])=>{
    ck(prime(l)&&prime(r)&&e<l&&l<r&&gcd(c*w,l*r)===1n);
    for(const j of [-1n,0n,1n]){
      const d=D+C*j,A=d*e+w;
      ck(gcd(d,c*w)===1n&&A%(11n*c)===0n&&A/c%C===l*r%C);
      ck((d*e)**3n>X**2n*m**3n&&(d*e)**10n<=X**7n*m**10n);
      for(const n of [4n*d*e+t,4n*c*l*r+s])
        ck(X<n&&n<=2n*X&&n%216n===4n&&
           [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n));
    }
    return mod(-inv(C,l)*(D+w*inv(e,l)),l);
  });
  const Z=z[0]+p*mod((z[1]-z[0])*inv(p,q),q);
  const lift=D+C*Z;
  ck(rows.every(([e,l])=>(lift*e+w)%l===0n));
  ck(Z===0n || (Z>1n&&128n*Z<=M&&256n*Z>M));
  console.log([...z,Z,M].join(" "));
}
