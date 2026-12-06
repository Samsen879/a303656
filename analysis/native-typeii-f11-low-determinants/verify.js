const mod=(a,m)=>(a%m+m)%m;
function inv(a,m) {
  let x=1n,y=0n,b=m;
  while(b) {
    const q=a/b;
    [a,b]=[b,a%b];
    [x,y]=[y,x-q*y];
  }
  if(a!==1n) throw Error("nonunit");
  return mod(x,m);
}
const ck=x=>{if(!x)throw Error("check failed")};
const X=10n**11n,s=32n,t=3n**15n+5n**9n,w=(t-s)/4n;
const c=13n,C=15120n,D=1076819n,rho=D-C,p=48533n,q=50377n;
const roots=[[24739n,p,57349n],[40183n,q,50957n]].map(([e,l,r])=>{
  const V=D*e+w,K=V/c;
  ck(V%(c*11n*l)===0n && K%C===l*r%C);
  ck((1063n*e)**3n>X**2n && (1063n*e)**10n<=X**7n);
  for(const n of [4n*D*e+t,4n*c*l*r+s])
    ck(X<n && n<=2n*X && n%216n===4n &&
       (n-s)%16n===4n && (n-t)%16n===4n);
  return mod(-inv(C,l)*(rho+w*inv(e,l)),l);
});
const a=inv(q,p),b=mod(-inv(p,q),q),k=a*q-b*p;
const exponent=mod(-a*q*roots[0]+b*p*roots[1],p*q);
ck(roots.every(z=>z===1n) && k===1n && exponent===p*q-1n);
console.log([...roots,a,b,k,exponent].join(" "));
